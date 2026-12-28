//+------------------------------------------------------------------+
//| AjusteAnterior.mq5 - preço de ajuste ESTIMADO do dia anterior     |
//|                                                                  |
//| O MetaTrader da corretora não envia o ajuste oficial. A conta    |
//| segue o Manual de Apreçamento de Futuros da B3: média dos        |
//| negócios ponderada pelo volume, dentro de uma janela de horário. |
//|   IND/WIN: 17:00-17:15 no horário de verão dos EUA, senão        |
//|            18:00-18:15 (Anexo de Parâmetros Mensais, tabela 8)   |
//|   DOL/WDO: 15:50-16:00                                           |
//| Diferenças para o oficial: a B3 usa os negócios do contrato      |
//| cheio; aqui entram os candles de 1 minuto do ativo do gráfico.   |
//| Perto do vencimento a B3 usa outras contas. Não envia ordens.    |
//+------------------------------------------------------------------+
#property copyright "b3-quant-lab"
#property version   "1.00"
#property indicator_chart_window
#property indicator_buffers 5
#property indicator_plots   2

// duas linhas que se alternam por dia, para um dia não emendar no outro
#property indicator_label1  "Ajuste ant. (estimado)"
#property indicator_type1   DRAW_LINE
#property indicator_label2  "Ajuste ant. (estimado) "
#property indicator_type2   DRAW_LINE

enum ENUM_JANELA
  {
   JANELA_AUTO,  // Automática (segue o horário de verão dos EUA)
   JANELA_17,    // Índice sempre 17:00-17:15
   JANELA_18     // Índice sempre 18:00-18:15
  };

input ENUM_JANELA     InpJanela  = JANELA_AUTO;   // Janela do ajuste do índice
input int             InpDias    = 60;            // Quantos dias desenhar
input color           InpCor     = clrViolet;     // Cor da linha
input ENUM_LINE_STYLE InpEstilo  = STYLE_SOLID;   // Estilo da linha
input int             InpLargura = 2;             // Largura
input bool            InpRotulo  = true;          // Mostrar nome e preço

double LinhaA[],LinhaB[];
double BufAjuste[],BufNum[],BufDia[];   // nível do dia, contador de pregões, dia do candle

bool Dolar=false;
bool Pendente=false;      // faltou histórico de 1 minuto: o relógio tenta de novo
int  Tentativas=0;
int  Total=0;
datetime UltimoCandle=0;

#define ROTULO "AjusteAnterior_rotulo"

//+------------------------------------------------------------------+
int OnInit()
  {
   string raiz=StringSubstr(_Symbol,0,3);
   Dolar=(raiz=="WDO" || raiz=="DOL");
   if(!Dolar && raiz!="WIN" && raiz!="IND")
     {
      Alert("AjusteAnterior: feito só para WIN, IND, WDO e DOL.");
      return(INIT_FAILED);
     }
   if(PeriodSeconds(_Period)>=86400)
     {
      Alert("AjusteAnterior: use um tempo gráfico menor que o diário.");
      return(INIT_FAILED);
     }
   SetIndexBuffer(0,LinhaA,INDICATOR_DATA);
   SetIndexBuffer(1,LinhaB,INDICATOR_DATA);
   SetIndexBuffer(2,BufAjuste,INDICATOR_CALCULATIONS);
   SetIndexBuffer(3,BufNum,INDICATOR_CALCULATIONS);
   SetIndexBuffer(4,BufDia,INDICATOR_CALCULATIONS);
   for(int p=0; p<2; p++)
     {
      PlotIndexSetDouble(p,PLOT_EMPTY_VALUE,EMPTY_VALUE);
      PlotIndexSetInteger(p,PLOT_LINE_COLOR,InpCor);
      PlotIndexSetInteger(p,PLOT_LINE_STYLE,InpEstilo);
      PlotIndexSetInteger(p,PLOT_LINE_WIDTH,MathMax(1,InpLargura));
     }
   IndicatorSetInteger(INDICATOR_DIGITS,_Digits);
   IndicatorSetString(INDICATOR_SHORTNAME,"AjusteAnterior");
   EventSetTimer(2);
   return(INIT_SUCCEEDED);
  }

//+------------------------------------------------------------------+
void OnDeinit(const int reason)
  {
   EventKillTimer();
   ObjectDelete(0,ROTULO);
  }

//+------------------------------------------------------------------+
void MostraRotulo()
  {
   if(!InpRotulo || Total<1 || BufAjuste[Total-1]<=0)
      return;
   double preco=BufAjuste[Total-1];
   if(ObjectFind(0,ROTULO)<0)
     {
      ObjectCreate(0,ROTULO,OBJ_TEXT,0,UltimoCandle,preco);
      ObjectSetInteger(0,ROTULO,OBJPROP_ANCHOR,ANCHOR_RIGHT_LOWER);
      ObjectSetInteger(0,ROTULO,OBJPROP_FONTSIZE,8);
      ObjectSetInteger(0,ROTULO,OBJPROP_COLOR,InpCor);
      ObjectSetInteger(0,ROTULO,OBJPROP_SELECTABLE,false);
      ObjectSetInteger(0,ROTULO,OBJPROP_HIDDEN,true);
     }
   ObjectMove(0,ROTULO,0,UltimoCandle,preco);
   ObjectSetString(0,ROTULO,OBJPROP_TEXT,"Ajuste ant. (est.) "+DoubleToString(preco,_Digits));
  }

//+------------------------------------------------------------------+
//| Segundo domingo de março até o primeiro domingo de novembro      |
//+------------------------------------------------------------------+
bool VeraoEUA(const datetime dia)
  {
   MqlDateTime d;
   TimeToStruct(dia,d);
   if(d.mon<3 || d.mon>11)
      return(false);
   if(d.mon>3 && d.mon<11)
      return(true);
   int semanaDia1=((d.day_of_week-(d.day-1))%7+7)%7;
   int domingo=1+(7-semanaDia1)%7;
   return(d.mon==3 ? d.day>=domingo+7 : d.day<domingo);
  }

//+------------------------------------------------------------------+
//| Média ponderada pelo volume na janela; 0 se não houver dados     |
//+------------------------------------------------------------------+
double AjusteDoDia(const long numeroDia)
  {
   datetime dia=(datetime)(numeroDia*86400);
   int inicio=15*60+50, minutos=10;
   if(!Dolar)
     {
      bool cedo=(InpJanela==JANELA_17) || (InpJanela==JANELA_AUTO && VeraoEUA(dia));
      inicio=(cedo ? 17 : 18)*60;
      minutos=15;
     }
   MqlRates r[];
   int n=CopyRates(_Symbol,PERIOD_M1,dia+inicio*60,dia+(inicio+minutos-1)*60,r);
   double pv=0,v=0;
   for(int k=0; k<n; k++)
     {
      pv+=(r[k].high+r[k].low+r[k].close)/3.0*(double)r[k].real_volume;
      v+=(double)r[k].real_volume;
     }
   return(v>0 ? pv/v : 0);
  }

//+------------------------------------------------------------------+
void Preenche(const int inicio)
  {
   if(Total<1)
      return;
   if(inicio==0)
      Pendente=false;
   double hoje=BufDia[Total-1];
   for(int i=inicio; i<Total && !IsStopped(); i++)
     {
      LinhaA[i]=EMPTY_VALUE;
      LinhaB[i]=EMPTY_VALUE;
      if(i==0)
        {
         BufNum[i]=0;
         BufAjuste[i]=0;
        }
      else if(BufDia[i]!=BufDia[i-1])   // primeiro candle do pregão
        {
         BufNum[i]=BufNum[i-1]+1;
         BufAjuste[i]=0;
         if(hoje-BufDia[i]<=InpDias)
           {
            BufAjuste[i]=AjusteDoDia((long)BufDia[i-1]);
            if(BufAjuste[i]<=0)
               Pendente=true;
           }
        }
      else
        {
         BufNum[i]=BufNum[i-1];
         BufAjuste[i]=BufAjuste[i-1];
        }
      if(BufAjuste[i]>0)
        {
         if((int)BufNum[i]%2==0)
            LinhaA[i]=BufAjuste[i];
         else
            LinhaB[i]=BufAjuste[i];
        }
     }
   MostraRotulo();
  }

//+------------------------------------------------------------------+
int OnCalculate(const int rates_total,
                const int prev_calculated,
                const datetime &time[],
                const double &open[],
                const double &high[],
                const double &low[],
                const double &close[],
                const long &tick_volume[],
                const long &volume[],
                const int &spread[])
  {
   if(rates_total<2)
      return(0);
   ArraySetAsSeries(time,false);
   int inicio=(prev_calculated>0) ? prev_calculated-1 : 0;
   for(int i=inicio; i<rates_total; i++)
      BufDia[i]=(double)((long)time[i]/86400);
   Total=rates_total;
   UltimoCandle=time[rates_total-1];
   if(inicio==0)
      Tentativas=0;
   Preenche(inicio);
   return(rates_total);
  }

//+------------------------------------------------------------------+
//| O histórico de 1 minuto pode demorar a chegar: tenta até 15 vezes |
//+------------------------------------------------------------------+
void OnTimer()
  {
   if(!Pendente || Tentativas>=15)
      return;
   Tentativas++;
   Preenche(0);
   ChartRedraw();
  }
//+------------------------------------------------------------------+
