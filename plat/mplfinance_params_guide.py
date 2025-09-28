"""
mplfinance.plot() 参数速查表
为了解决IDE没有代码提示的问题，这里列出所有可用参数

使用方法：
import mplfinance as mpf
mpf.plot(df, **参数)
"""

# ===== 基本绘图参数 =====
BASIC_PARAMS = {
    'type': 'candle',  # 图表类型: 'candle', 'ohlc', 'line', 'renko', 'pnf'
    'style': 'default',  # 样式: 'default', 'charles', 'checkers', 'yahoo', 'nightclouds', 'sas', 'starsandstripes'
    'volume': True,  # 是否显示成交量
    'mav': (3, 6, 9),  # 移动平均线周期
    'ema': (12, 26),  # 指数移动平均线周期
    'title': 'Stock Price',  # 图表标题
    'ylabel': 'Price',  # Y轴标签
    'ylabel_lower': 'Volume',  # 下方面板Y轴标签
}

# ===== 显示控制参数 =====
DISPLAY_PARAMS = {
    'show_nontrading': True,  # 显示非交易时间
    'figsize': (12, 8),  # 图表大小 (width, height)
    'figscale': 1.0,  # 图表缩放比例
    'figratio': (8, 5),  # 图表宽高比
    'tight_layout': False,  # 紧凑布局
    'scale_padding': 1.0,  # 边距缩放
    'block': True,  # 是否阻塞显示
    'savefig': 'chart.png',  # 保存图片路径
}

# ===== 坐标轴参数 =====
AXIS_PARAMS = {
    'xlim': (0, 100),  # X轴范围 (min, max)
    'ylim': (100, 200),  # Y轴范围 (min, max)
    'volume_ylim': (0, 1000000),  # 成交量Y轴范围
    'datetime_format': '%Y-%m-%d',  # 日期格式
    'xrotation': 45,  # X轴标签旋转角度
    'yscale': 'linear',  # Y轴刻度: 'linear', 'log', 'symlog', 'logit'
    'volume_yscale': 'linear',  # 成交量Y轴刻度
    'axisoff': False,  # 是否隐藏坐标轴
}

# ===== 颜色和样式参数 =====
COLOR_PARAMS = {
    'linecolor': '#00ff00',  # 线条颜色
    'volume_alpha': 0.8,  # 成交量透明度
    'marketcolor_overrides': None,  # 市场颜色覆盖
}

# ===== 面板控制参数 =====
PANEL_PARAMS = {
    'main_panel': 0,  # 主面板编号
    'volume_panel': 1,  # 成交量面板编号
    'num_panels': None,  # 总面板数
    'panel_ratios': (3, 1),  # 面板比例
}

# ===== 线条绘制参数 =====
LINE_PARAMS = {
    'hlines': 150,  # 水平线价格
    'vlines': '2023-01-01',  # 垂直线日期
    'alines': [('2023-01-01', 100), ('2023-02-01', 120)],  # 任意线条
    'tlines': [('2023-01-01', '2023-02-01')],  # 趋势线
}

# ===== 高级参数 =====
ADVANCED_PARAMS = {
    'addplot': None,  # 添加额外绘图
    'fill_between': None,  # 填充区域
    'returnfig': False,  # 返回图形对象
    'return_calculated_values': {},  # 返回计算值
    'return_width_config': {},  # 返回宽度配置
    'update_width_config': {},  # 更新宽度配置
    'scale_width_adjustment': 1.0,  # 宽度调整比例
    'width_adjuster_version': 'v1',  # 宽度调整版本
    'warn_too_much_data': 599,  # 数据量警告阈值
    'ax': None,  # 指定matplotlib轴对象
    'volume_exponent': None,  # 成交量指数
    'tz_localize': True,  # 时区本地化
    'saxbelow': True,  # 成交量轴在后
    'closefig': 'auto',  # 自动关闭图形
}

# ===== 使用示例 =====
def example_usage():
    """
    使用示例
    """
    import pandas as pd
    import mplfinance as mpf
    
    # 假设你有数据框 df
    # df = pd.read_csv('your_data.csv')
    # df['Date'] = pd.to_datetime(df['Date'])
    # df.set_index('Date', inplace=True)
    
    # 基本K线图
    # mpf.plot(df, type='candle', volume=True, title='Stock Chart')
    
    # 带移动平均线的K线图
    # mpf.plot(df, type='candle', volume=True, mav=(5, 10, 20), title='Stock with MA')
    
    # 自定义样式
    # mpf.plot(df, 
    #          type='candle',
    #          volume=True,
    #          style='yahoo',
    #          figsize=(12, 8),
    #          title='Custom Style Chart',
    #          ylabel='Price ($)',
    #          ylabel_lower='Volume',
    #          datetime_format='%m/%d',
    #          xrotation=30)

if __name__ == "__main__":
    print("mplfinance 参数速查表已创建")
    print("在你的代码中导入此文件，就可以看到所有可用参数了")
