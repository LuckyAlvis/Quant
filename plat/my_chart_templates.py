"""
我的图表模板 - 常用配置收集
"""
import mplfinance as mpf
import pandas as pd


def basic_kline(df, title="K线图"):
    """基础K线图"""
    return mpf.plot(df,
                    type='candle',
                    volume=True,
                    title=title,
                    style='yahoo')


def kline_with_ma(df, ma_periods=(5, 10, 20), title="带均线的K线图"):
    """带移动平均线的K线图"""
    return mpf.plot(df,
                    type='candle',
                    volume=True,
                    mav=ma_periods,
                    title=title,
                    style='charles')


def custom_style_kline(df, title="自定义样式K线图"):
    """自定义样式的K线图"""
    # 创建自定义颜色
    my_color = mpf.make_marketcolors(
        up='red',
        down='green',
        wick='inherit',
        volume={'up': 'red', 'down': 'green'}
    )

    # 创建自定义样式
    my_style = mpf.make_mpf_style(
        marketcolors=my_color,
        gridaxis='both',
        gridstyle='-.'
    )

    return mpf.plot(df,
                    type='candle',
                    volume=True,
                    style=my_style,
                    title=title,
                    figsize=(12, 8),
                    ylabel='价格',
                    ylabel_lower='成交量')


# 使用示例：
if __name__ == "__main__":
    import os
    
    # 获取当前脚本所在目录，确保能找到CSV文件
    current_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(current_dir, 'AAPL_prices.csv')
    
    # 读取数据文件
    df = pd.read_csv(csv_path)
    
    # 处理数据格式
    df.columns = ["date", "Open", "High", "Low", "Close", "Volume"]
    df["date"] = pd.to_datetime(df["date"])
    df.set_index("date", inplace=True)
    
    print("正在生成基础K线图...")
    basic_kline(df)
    
    print("正在生成带均线的K线图...")
    kline_with_ma(df, ma_periods=(5, 10, 20, 30))
    
    print("正在生成自定义样式K线图...")
    custom_style_kline(df)
