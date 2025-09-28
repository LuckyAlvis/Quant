import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import tight_layout
from mpl_finance import candlestick2_ochl
import mplfinance as mpf

from unittest import TestCase


class TestPandasKLine(TestCase):
    # 读取股票数据 画出k线图
    def testKLineChart(self):
        file_name = "AAPL_prices.csv"
        df = pd.read_csv(file_name)
        fig = plt.figure()
        axes = fig.add_subplot(111)
        candlestick2_ochl(ax=axes, opens=df["Open"].values, closes=df["Close"].values, highs=df["High"].values,
                          lows=df["Low"].values, width=0.2, colorup="r", colordown="g")
        plt.xticks(range(len(df.index.values)), df.index.values, rotation=30)
        axes.grid(True)
        plt.title("K-line")
        fig.show()

    def testKLineByVolume(self):
        file_name = "AAPL_prices.csv"
        df = pd.read_csv(file_name)
        # Date,Close,High,Low,Open,Volume
        df.columns = ["date", "Open", "High", "Low", "Close", "Volume"]
        df["date"] = pd.to_datetime(df["date"])
        df.set_index("date", inplace=True)
        my_color = mpf.make_marketcolors(
            up='red',
            down='green',
            wick='i',
            volume={'up': 'red', 'down': 'green'},
            ohlc='i'
        )
        my_style = mpf.make_mpf_style(
            marketcolors=my_color,
            gridaxis='both',
            gridstyle='-.',
            rc={'font.family': 'STSong'}
        )
        mpf.plot(
            df,
            type='candle',
            title='K-line',
            ylabel='price',
            style=my_style,
            show_nontrading=True,
            volume=True,
            ylabel_lower='volume',
            datetime_format='%Y-%m-%d',
            xrotation=45,
            linecolor='#00ff00',
            tight_layout=False
        )


    def testLearn(self):
        help(mpf.plot)  # 查看函数帮助