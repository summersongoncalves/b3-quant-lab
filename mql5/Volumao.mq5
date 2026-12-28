//+------------------------------------------------------------------+
//| Volumao.mq5 - candles coloridos pelo volume + VWAP do volumão     |
//|                                                                  |
//| Cor = volume do candle / média de volume de N candles x 100      |
//| (o candle atual entra na média). Mesma conta do estudo S3/S4.    |
//| Volumão = laranja ou vermelho. A VWAP nasce no último volumão do |
//| dia, com preço típico (máxima + mínima + fechamento) / 3.        |
//| Indicador só de leitura: não envia ordens.                       |
//+------------------------------------------------------------------+
#property copyright "b3-quant-lab"
#property version   "1.00"
#property indicator_chart_window
#property indicator_buffers 11
#property indicator_plots   4

#property indicator_label1  "Abertura;Máxima;Mínima;Fechamento"
#property indicator_type1   DRAW_COLOR_CANDLES
#property indicator_color1  clrDodgerBlue,clrSilver,clrYellow,clrDarkOrange,clrRed

#property indicator_label2  "VWAP do volumão"
#property indicator_type2   DRAW_LINE
#property indicator_color2  clrMagenta
#property indicator_width2  2

#property indicator_label3  "VWAP do volumão "
#property indicator_type3   DRAW_LINE
#property indicator_color3  clrMagenta
#property indicator_width3  2

#property indicator_label4  "Volume (% da média)"
#property indicator_type4   DRAW_NONE

enum ENUM_DESENHO
  {
   DESENHO_CANDLES,  // Candles cheios
   DESENHO_BARRAS    // Barras (mostram abertura e fechamento)
  };

input int          InpMedia      = 60;               // Candles da média de volume
input double       InpVermelha   = 350;              // Vermelha a partir de (%)
input double       InpLaranja    = 250;              // Laranja a partir de (%)
input double       InpAmarela    = 150;              // Amarela a partir de (%)
input double       InpBranca     = 50;               // Branca a partir de (%); abaixo é azul
input ENUM_DESENHO InpDesenho    = DESENHO_CANDLES;  // Desenho
input bool         InpMostraVwap = true;             // Mostrar a VWAP do volumão
input bool         InpAlerta     = false;            // Alertar quando um volumão fechar

double BufO[],BufH[],BufL[],BufC[],BufCor[];
double BufVwapA[],BufVwapB[];      // alternam a cada volumão, para uma linha não emendar na outra
double BufPct[];
double BufPV[],BufV[],BufLado[];   // acumulados da VWAP e qual das duas linhas está em uso

//+------------------------------------------------------------------+
int OnInit()
  {
   if(InpMedia<1 || !(InpVermelha>InpLaranja && InpLaranja>InpAmarela && InpAmarela>InpBranca))
     {
      Print("Volumao: os cortes precisam estar em ordem: vermelha > laranja > amarela > branca.");
      return(INIT_PARAMETERS_INCORRECT);
     }
   SetIndexBuffer(0,BufO,INDICATOR_DATA);
   SetIndexBuffer(1,BufH,INDICATOR_DATA);
   SetIndexBuffer(2,BufL,INDICATOR_DATA);
   SetIndexBuffer(3,BufC,INDICATOR_DATA);
   SetIndexBuffer(4,BufCor,INDICATOR_COLOR_INDEX);
   SetIndexBuffer(5,BufVwapA,INDICATOR_DATA);
   SetIndexBuffer(6,BufVwapB,INDICATOR_DATA);
   SetIndexBuffer(7,BufPct,INDICATOR_DATA);
   SetIndexBuffer(8,BufPV,INDICATOR_CALCULATIONS);
   SetIndexBuffer(9,BufV,INDICATOR_CALCULATIONS);
   SetIndexBuffer(10,BufLado,INDICATOR_CALCULATIONS);
   for(int p=0; p<4; p++)
      PlotIndexSetDouble(p,PLOT_EMPTY_VALUE,EMPTY_VALUE);
   PlotIndexSetInteger(0,PLOT_DRAW_TYPE,InpDesenho==DESENHO_BARRAS ? DRAW_COLOR_BARS : DRAW_COLOR_CANDLES);
   IndicatorSetInteger(INDICATOR_DIGITS,_Digits);
   IndicatorSetString(INDICATOR_SHORTNAME,"Volumao("+(string)InpMedia+")");
   ChartSetInteger(0,CHART_FOREGROUND,false);  // senão os candles do gráfico cobrem as cores
   return(INIT_SUCCEEDED);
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
   if(rates_total<InpMedia)
      return(0);
   ArraySetAsSeries(time,false);
   ArraySetAsSeries(open,false);
   ArraySetAsSeries(high,false);
   ArraySetAsSeries(low,false);
   ArraySetAsSeries(close,false);
   ArraySetAsSeries(volume,false);

   // recalcula o último candle, que ainda está se formando
   int inicio=(prev_calculated>0) ? prev_calculated-1 : 0;
   for(int i=inicio; i<rates_total && !IsStopped(); i++)
     {
      BufO[i]=open[i];
      BufH[i]=high[i];
      BufL[i]=low[i];
      BufC[i]=close[i];
      BufCor[i]=1;
      BufPct[i]=EMPTY_VALUE;
      BufVwapA[i]=EMPTY_VALUE;
      BufVwapB[i]=EMPTY_VALUE;

      double pct=0;
      if(i>=InpMedia-1)
        {
         double soma=0;
         for(int k=i-InpMedia+1; k<=i; k++)
            soma+=(double)volume[k];
         if(soma>0)
           {
            pct=(double)volume[i]*InpMedia/soma*100.0;
            BufPct[i]=pct;
            BufCor[i]=(pct>=InpVermelha) ? 4 : (pct>=InpLaranja) ? 3 : (pct>=InpAmarela) ? 2 : (pct>=InpBranca) ? 1 : 0;
           }
        }

      bool   novoDia=(i==0) || (time[i]/86400!=time[i-1]/86400);
      double tipico=(high[i]+low[i]+close[i])/3.0;
      double lado=(i>0) ? BufLado[i-1] : 0;
      if(pct>=InpLaranja)                      // volumão: a linha recomeça aqui
        {
         BufPV[i]=tipico*(double)volume[i];
         BufV[i]=(double)volume[i];
         lado=1-lado;
        }
      else if(novoDia || BufV[i-1]<=0)         // ainda não houve volumão hoje
        {
         BufPV[i]=0;
         BufV[i]=0;
        }
      else
        {
         BufPV[i]=BufPV[i-1]+tipico*(double)volume[i];
         BufV[i]=BufV[i-1]+(double)volume[i];
        }
      BufLado[i]=lado;
      if(InpMostraVwap && BufV[i]>0)
        {
         if(lado>0.5)
            BufVwapA[i]=BufPV[i]/BufV[i];
         else
            BufVwapB[i]=BufPV[i]/BufV[i];
        }
     }

   // avisa só quando nasce um candle novo e o anterior fechou como volumão
   if(InpAlerta && prev_calculated>0 && rates_total==prev_calculated+1)
     {
      int f=rates_total-2;
      if(BufCor[f]>=3)
         Alert(_Symbol," ",EnumToString(_Period)," ",TimeToString(time[f],TIME_MINUTES),": volumão ",
               BufCor[f]>3.5 ? "vermelho" : "laranja"," (",DoubleToString(BufPct[f],0),"% da média)");
     }

   static bool avisado=false;
   if(!avisado && volume[rates_total-1]==0 && BufPct[rates_total-1]==EMPTY_VALUE)
     {
      Print("Volumao: ",_Symbol," não tem volume real (contratos). As cores não serão calculadas.");
      avisado=true;
     }
   return(rates_total);
  }
//+------------------------------------------------------------------+
