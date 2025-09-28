# 获取数据并保存为CSV
import yfinance as yf

# 设置股票代码和时间范围（例如：苹果公司，2023年全年）
symbol = "AAPL"
start_date = "2025-05-01"
end_date = "2025-09-25"

# 下载数据
data = yf.download(symbol, start=start_date, end=end_date)

# 保存为CSV
data.to_csv(f"{symbol}_prices.csv")

# 查看数据格式
# print(data.head())