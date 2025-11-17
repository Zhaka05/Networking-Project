import yfinance

def market_data(ticker):
    print(yfinance.download(tickers=ticker))