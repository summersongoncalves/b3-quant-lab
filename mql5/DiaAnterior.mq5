//+------------------------------------------------------------------+
//| DiaAnterior.mq5 - abertura, máxima, mínima e fechamento de ontem  |
//|                                                                  |
//| Calcula os níveis com os candles do próprio gráfico e desenha    |
//| cada um durante todo o pregão seguinte. Funciona em qualquer     |
//| tempo gráfico menor que o diário. Não envia ordens.              |
//| O fechamento é o último negócio do dia, não o preço de ajuste.   |
//+------------------------------------------------------------------+
#property copyright "b3-quant-lab"
#property version   "1.00"
#property indicator_chart_window
#property indicator_buffers 16
#property indicator_plots   8

// cada nível usa duas linhas que se alternam por dia, para um dia não emendar no outro
#property indicator_label1  "Abertura ant."
#property indicator_type1   DRAW_LINE
#property indicator_label2  "Máxima ant."
#property indicator_type2   DRAW_LINE
#property indicator_label3  "Mínima ant."
#property indicator_type3   DRAW_LINE
#property indicator_label4  "Fechamento ant."
#property indicator_type4   DRAW_LINE
#property indicator_label5  "Abertura ant. "
#property indicator_type5   DRAW_LINE
#property indicator_label6  "Máxima ant. "
#property indicator_type6   DRAW_LINE
#property indicator_label7  "Mínima ant. "
#property indicator_type7   DRAW_LINE
#property indicator_label8  "Fechamento ant. "
#property indicator_type8   DRAW_LINE

input bool            InpAbertura    = true;            // Mostrar abertura
input bool            InpMaxima      = true;            // Mostrar máxima
input bool            InpMinima      = true;            // Mostrar mínima
input bool            InpFechamento  = true;            // Mostrar fechamento
input color           InpCorAbertura = clrDeepSkyBlue;  // Cor da abertura
input color           InpCorMaxima   = clrLimeGreen;    // Cor da máxima
input color           InpCorMinima   = clrTomato;       // Cor da mínima
input color           InpCorFecha    = clrGold;         // Cor do fechamento
input ENUM_LINE_STYLE InpEstilo      = STYLE_DASH;      // Estilo da linha
input int             InpLargura     = 1;               // Largura (acima de 1 a linha fica contínua)
input bool            InpSoHoje      = false;           // Mostrar só no dia mais recente
input bool            InpRotulos     = true;            // Mostrar nome e preço

double A1[],X1[],N1[],F1[],A2[],X2[],N2[],F2[];   // linhas dos dias pares e ímpares
double DiaA[],DiaX[],DiaN[];                      // dia em andamento
double AntA[],AntX[],AntN[],AntF[];               // dia anterior
double NumDia[];                                  // 0 = primeiro dia do histórico

#define PREFIXO "DiaAnterior_"

//+------------------------------------------------------------------+
int OnInit()
  {
   if(PeriodSeconds(_Period)>=86400)
     {
      Alert("DiaAnterior: use um tempo gráfico menor que o diário.");
      return(INIT_FAILED);
     }
   SetIndexBuffer(0,A1,INDICATOR_DATA);
   SetIndexBuffer(1,X1,INDICATOR_DATA);
   SetIndexBuffer(2,N1,INDICATOR_DATA);
   SetIndexBuffer(3,F1,INDICATOR_DATA);
   SetIndexBuffer(4,A2,INDICATOR_DATA);
   SetIndexBuffer(5,X2,INDICATOR_DATA);
   SetIndexBuffer(6,N2,INDICATOR_DATA);
   SetIndexBuffer(7,F2,INDICATOR_DATA);
   SetIndexBuffer(8,DiaA,INDICATOR_CALCULATIONS);
   SetIndexBuffer(9,DiaX,INDICATOR_CALCULATIONS);
   SetIndexBuffer(10,DiaN,INDICATOR_CALCULATIONS);
   SetIndexBuffer(11,AntA,INDICATOR_CALCULATIONS);
   SetIndexBuffer(12,AntX,INDICATOR_CALCULATIONS);
   SetIndexBuffer(13,AntN,INDICATOR_CALCULATIONS);
   SetIndexBuffer(14,AntF,INDICATOR_CALCULATIONS);
   SetIndexBuffer(15,NumDia,INDICATOR_CALCULATIONS);

   color cores[4];
   cores[0]=InpCorAbertura;
   cores[1]=InpCorMaxima;
   cores[2]=InpCorMinima;
   cores[3]=InpCorFecha;
   for(int p=0; p<8; p++)
     {
      PlotIndexSetDouble(p,PLOT_EMPTY_VALUE,EMPTY_VALUE);
      PlotIndexSetInteger(p,PLOT_LINE_COLOR,cores[p%4]);
      PlotIndexSetInteger(p,PLOT_LINE_STYLE,InpEstilo);
      PlotIndexSetInteger(p,PLOT_LINE_WIDTH,MathMax(1,InpLargura));
     }
   IndicatorSetInteger(INDICATOR_DIGITS,_Digits);
   IndicatorSetString(INDICATOR_SHORTNAME,"DiaAnterior");
   return(INIT_SUCCEEDED);
  }

//+------------------------------------------------------------------+
void OnDeinit(const int reason)
  {
   ObjectsDeleteAll(0,PREFIXO);
  }

//+------------------------------------------------------------------+
void Rotulo(const string nome,const bool mostrar,const datetime quando,const double preco,const color cor)
  {
   string id=PREFIXO+nome;
   if(!mostrar)
      return;
   if(ObjectFind(0,id)<0)
     {
      ObjectCreate(0,id,OBJ_TEXT,0,quando,preco);
      ObjectSetInteger(0,id,OBJPROP_ANCHOR,ANCHOR_RIGHT_LOWER);
      ObjectSetInteger(0,id,OBJPROP_FONTSIZE,8);
      ObjectSetInteger(0,id,OBJPROP_COLOR,cor);
      ObjectSetInteger(0,id,OBJPROP_SELECTABLE,false);
      ObjectSetInteger(0,id,OBJPROP_HIDDEN,true);
     }
   ObjectMove(0,id,0,quando,preco);
   ObjectSetString(0,id,OBJPROP_TEXT,nome+" ant. "+DoubleToString(preco,_Digits));
  }

//+------------------------------------------------------------------+
void Rotulos(const datetime quando,const int i)
  {
   if(!InpRotulos || NumDia[i]<2)
      return;
   Rotulo("Abertura",InpAbertura,quando,AntA[i],InpCorAbertura);
   Rotulo("Máxima",InpMaxima,quando,AntX[i],InpCorMaxima);
   Rotulo("Mínima",InpMinima,quando,AntN[i],InpCorMinima);
   Rotulo("Fechamento",InpFechamento,quando,AntF[i],InpCorFecha);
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
   ArraySetAsSeries(open,false);
   ArraySetAsSeries(high,false);
   ArraySetAsSeries(low,false);
   ArraySetAsSeries(close,false);

   int inicio=(prev_calculated>0) ? prev_calculated-1 : 0;
   // no modo "só hoje", um dia novo exige apagar o desenho do anterior
   if(InpSoHoje && inicio>0 && time[rates_total-1]/86400!=time[inicio-1]/86400)
      inicio=0;
   long hoje=(long)time[rates_total-1]/86400;

   for(int i=inicio; i<rates_total && !IsStopped(); i++)
     {
      A1[i]=EMPTY_VALUE;
      X1[i]=EMPTY_VALUE;
      N1[i]=EMPTY_VALUE;
      F1[i]=EMPTY_VALUE;
      A2[i]=EMPTY_VALUE;
      X2[i]=EMPTY_VALUE;
      N2[i]=EMPTY_VALUE;
      F2[i]=EMPTY_VALUE;

      if(i==0 || time[i]/86400!=time[i-1]/86400)   // primeiro candle do pregão
        {
         NumDia[i]=(i==0) ? 0 : NumDia[i-1]+1;
         AntA[i]=(i==0) ? 0 : DiaA[i-1];
         AntX[i]=(i==0) ? 0 : DiaX[i-1];
         AntN[i]=(i==0) ? 0 : DiaN[i-1];
         AntF[i]=(i==0) ? 0 : close[i-1];
         DiaA[i]=open[i];
         DiaX[i]=high[i];
         DiaN[i]=low[i];
        }
      else
        {
         NumDia[i]=NumDia[i-1];
         AntA[i]=AntA[i-1];
         AntX[i]=AntX[i-1];
         AntN[i]=AntN[i-1];
         AntF[i]=AntF[i-1];
         DiaA[i]=DiaA[i-1];
         DiaX[i]=MathMax(DiaX[i-1],high[i]);
         DiaN[i]=MathMin(DiaN[i-1],low[i]);
        }

      // o primeiro dia do histórico pode estar cortado, então não serve de referência
      if(NumDia[i]<2 || (InpSoHoje && (long)time[i]/86400!=hoje))
         continue;
      if((int)NumDia[i]%2==0)
        {
         if(InpAbertura)   A1[i]=AntA[i];
         if(InpMaxima)     X1[i]=AntX[i];
         if(InpMinima)     N1[i]=AntN[i];
         if(InpFechamento) F1[i]=AntF[i];
        }
      else
        {
         if(InpAbertura)   A2[i]=AntA[i];
         if(InpMaxima)     X2[i]=AntX[i];
         if(InpMinima)     N2[i]=AntN[i];
         if(InpFechamento) F2[i]=AntF[i];
        }
     }

   Rotulos(time[rates_total-1],rates_total-1);
   return(rates_total);
  }
//+------------------------------------------------------------------+
