import pandas as pd
import matplotlib.pyplot as plt

from unittest import TestCase


class TestPandasKLine(TestCase):
    def cal_macd(self, df, fastperiod=3, slowperiod=26, signalperiod=9):
        """
        计算MACD指标
        @param df 包含Close价格的数据框
        @param fastperiod 快速EMA周期，默认12
        @param slowperiod 慢速EMA周期，默认26  
        @param signalperiod 信号线EMA周期，默认9
        @return 包含MACD指标的数据框
        """
        # 创建副本避免修改原数据
        df_copy = df.copy()
        
        # 计算快速和慢速EMA
        ewma12 = df_copy['Close'].ewm(span=fastperiod, adjust=False).mean()
        ewma26 = df_copy['Close'].ewm(span=slowperiod, adjust=False).mean()
        
        # 计算DIF线（MACD线）
        df_copy['dif'] = ewma12 - ewma26
        
        # 计算DEA线（信号线）
        df_copy['dea'] = df_copy['dif'].ewm(span=signalperiod, adjust=False).mean()
        
        # 计算MACD柱状图（bar）
        df_copy['bar'] = (df_copy['dif'] - df_copy['dea']) * 2
        
        return df_copy

    def cal_macdbak(self, df, fastperiod=12, slowperiod=26, signalperiod=9):
        """
        计算MACD指标
        @param df 包含Close价格的数据框
        @param fastperiod 快速EMA周期，默认12
        @param slowperiod 慢速EMA周期，默认26
        @param signalperiod 信号线EMA周期，默认9
        @return 包含MACD指标的数据框
        """
        # 创建副本避免修改原数据
        df_copy = df.copy()

        # 计算快速和慢速EMA
        ewma12 = df_copy['Close'].ewm(span=fastperiod, adjust=False).mean()
        ewma26 = df_copy['Close'].ewm(span=slowperiod, adjust=False).mean()

        # 计算DIF线（MACD线）
        df_copy['dif'] = ewma12 - ewma26

        # 计算DEA线（信号线）- 使用ewm()替代已弃用的ewa()
        df_copy['dea'] = df_copy['dif'].ewm(span=signalperiod, adjust=False).mean()

        # 计算MACD柱状图
        df_copy['bar'] = (df_copy['dif'] - df_copy['dea']) * 2

        return df_copy

    def test_MACD(self):
        """
        测试MACD指标计算和绘图
        """
        file_name = "AAPL_prices.csv"
        df = pd.read_csv(file_name)
        df.columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume']
        df["Date"] = pd.to_datetime(df["Date"])
        df_macd = self.cal_macd(df)
        print(df_macd[['Date', 'Close', 'dif', 'dea', 'bar']].head(10))

        # 设置中文字体
        plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
        plt.rcParams['axes.unicode_minus'] = False  # 修复拼写错误

        plt.figure(figsize=(12, 8))
        
        # 绘制DIF和DEA线
        plt.subplot(2, 1, 1)
        plt.plot(df_macd.index, df_macd['dif'], color='blue', label='DIF', linewidth=1)
        plt.plot(df_macd.index, df_macd['dea'], color='red', label='DEA', linewidth=1)
        plt.legend(loc='best')
        plt.title('MACD - DIF和DEA线')
        plt.grid(True, alpha=0.3)

        # 绘制MACD柱状图
        plt.subplot(2, 1, 2)
        pos_bar = []
        pos_index = []
        neg_bar = []
        neg_index = []
        
        for index, row in df_macd.iterrows():
            if row['bar'] > 0:
                pos_bar.append(row['bar'])
                pos_index.append(index)
            else:
                neg_bar.append(row['bar'])
                neg_index.append(index)
        
        # >0用红色表示，<=0用绿色表示
        if pos_bar:
            plt.bar(pos_index, pos_bar, width=0.8, color='red', alpha=0.7, label='正值')
        if neg_bar:
            plt.bar(neg_index, neg_bar, width=0.8, color='green', alpha=0.7, label='负值')
        
        plt.title('MACD柱状图')
        plt.legend(loc='best')
        plt.grid(True, alpha=0.3)
        
        # 设置X轴标签（每10个点显示一个日期）
        step = max(1, len(df_macd) // 10)
        major_index = df_macd.index[::step]
        major_dates = df_macd['Date'].iloc[::step].dt.strftime('%Y-%m-%d')
        plt.xticks(major_index, major_dates, rotation=45)
        
        plt.tight_layout()
        plt.show()
