import pandas as pd
from plots_for_project import plot_quotations_chart, plot_macd_signal, plot_pl_transactions, plot_holdings

# Reading data from file
def read_data(path):
    try:
        file = pd.read_csv(path)
    except FileNotFoundError:
        print("Error: File not found")
        return None
    except pd.errors.EmptyDataError:
        print("Error: The file is empty")
        return None
    file["Data"] = pd.to_datetime(file["Data"])
    file = file.sort_values("Data")
    return file


# Computing EMA
def compute_ema(series, period):
    alpha = 2 / (period + 1)
    ema_values = [series.iloc[0]]

    for i in range(1, len(series)):
        ema = series.iloc[i] * alpha + ema_values[-1] * (1 - alpha)
        ema_values.append(ema)

    return pd.Series(ema_values, index=series.index)


# Computing MACD & SIGNAL
def compute_macd(file):
    ema_12 = compute_ema(file['Zamkniecie'], 12)
    ema_26 = compute_ema(file['Zamkniecie'], 26)
    macd = ema_12 - ema_26
    macd = pd.Series(macd, index=data.index)
    signal = compute_ema(macd, 9)
    signal = pd.Series(signal, index=data.index)
    return macd, signal


# Buy/Sell signals
def trade_signal(file, macd, signal):
    buy_signal = [None] * len(file)
    sell_signal = [None] * len(file)
    buy_signal_quotation = [None] * len(file)
    sell_signal_quotation = [None] * len(file)

    for i in range(1, len(file)):
        current_macd = macd.iloc[i]
        previous_macd = macd.iloc[i - 1]
        current_signal = signal.iloc[i]
        previous_signal = signal.iloc[i - 1]
        if current_macd > current_signal and previous_macd <= previous_signal:
            buy_signal[i] = current_macd
            buy_signal_quotation[i] = file["Zamkniecie"].iloc[i]
        elif current_signal > current_macd and previous_signal <= previous_macd:
            sell_signal[i] = current_macd
            sell_signal_quotation[i] = file["Zamkniecie"].iloc[i]

    buy_signal = pd.Series(buy_signal, index=data.index)
    sell_signal = pd.Series(sell_signal, index=data.index)
    buy_signal_quotation = pd.Series(buy_signal_quotation, index=data.index)
    sell_signal_quotation = pd.Series(sell_signal_quotation, index=data.index)
    return buy_signal, sell_signal, buy_signal_quotation, sell_signal_quotation


# Calculating if transaction ended in profit or loss
def compute_profit_loss(file, buy_signal, sell_signal):
    financial_assets = None
    transaction_status = []
    for i in range(len(file)):
        if pd.notna(buy_signal.iloc[i]):
            financial_assets = file["Zamkniecie"].iloc[i]
        elif pd.notna(sell_signal.iloc[i]) and financial_assets is not None:
            sell_price = file["Zamkniecie"].iloc[i]
            transaction_status.append(sell_price - financial_assets)
            financial_assets = None
    return transaction_status


#Simulation algorithm
def simulation(scope, buy_signal, sell_signal, macd, signal, base_investment_fraction, base_sell_fraction, min_hold_period, transaction_fee):
    investment_unit = 1000
    earned_cash = 0
    last_buy_period = -min_hold_period
    profitable_trades = 0
    losing_trades = 0
    wallet_after_transaction = []
    wallet_cash_stock = []
    share_acquisition_price = []
    transaction_dates = []
    stock_units_quantity = []
    stock_units_value = []

    for i in range(1, len(scope)):
        investment_fraction = min(1.0, abs(macd.iloc[i] - signal.iloc[i])  * base_investment_fraction)
        sell_fraction = min(1.0, abs(macd.iloc[i] - signal.iloc[i]) * base_sell_fraction)
        if pd.notna(sell_signal.iloc[i]):
            if investment_unit > 0:
                units_for_sell = investment_unit * sell_fraction
                sell_price = scope["Zamkniecie"].iloc[i]
                sell_value = units_for_sell * sell_price * (1 - transaction_fee)
                earned_cash += sell_value
                investment_unit -= units_for_sell
            if share_acquisition_price != []:
                buy_price = share_acquisition_price.pop(0)
                if sell_price > buy_price:
                    profitable_trades += 1
                else:
                    losing_trades += 1
        elif pd.notna(buy_signal.iloc[i]) and (i - last_buy_period) >= min_hold_period:
            if earned_cash > 0:
                units_for_purchase = (earned_cash * investment_fraction) / ( scope["Zamkniecie"].iloc[i] * (1 + transaction_fee))
                investment_unit += units_for_purchase
                earned_cash -= units_for_purchase * scope["Zamkniecie"].iloc[i] * (1 + transaction_fee)
                last_buy_period = i
                share_acquisition_price.append(scope["Zamkniecie"].iloc[i])
        wallet = earned_cash
        wallet_after_transaction.append(wallet)
        transaction_dates.append(scope["Data"].iloc[i])
        stock_units_quantity.append(investment_unit)
        stock_units_value.append((investment_unit * scope.iloc[i]["Zamkniecie"] * (1 - transaction_fee)))
        wallet_cash_stock.append(wallet + (investment_unit * scope.iloc[i]["Zamkniecie"] * (1 - transaction_fee)))

    #plot_holdings(transaction_dates, wallet_after_transaction, "Cash Balance 01.01.2023 - 27.02.2024","Cash Balance")
    #plot_holdings(transaction_dates, wallet_cash_stock, "Cash & Stock Balance 01.01.2023 - 27.02.2024","Cash & Stock Balance")
    #plot_holdings(transaction_dates, stock_units_quantity, "Stock Units Quantity 01.01.2023 - 27.02.2024", "Stock Units")
    #plot_holdings(transaction_dates, stock_units_value, "Stock Units Value 01.01.2023 - 27.02.2024", "Stock Units Value")
    final_wallet_value = wallet_after_transaction[-1]
    final_stock_value = stock_units_value[-1]
    final_wallet_cash = wallet_cash_stock[-1]
    print("Profitable trades:", profitable_trades)
    print("Losing trades:", losing_trades)
    return final_wallet_value, investment_unit, final_stock_value, final_wallet_cash


# Project data
path = "data_macd.csv"
data = read_data(path)
if data is not None:
    macd, signal = compute_macd(data)
    data_buy_signal, data_sell_signal,  data_buy_signal_quotation, data_sell_signal_quotation = trade_signal(data, macd, signal)
    plot_macd_signal(data, macd, signal, data_buy_signal, data_sell_signal)

    periods = [("16-09-2020", "27-02-2025"),("2023-12-01", "2024-02-01"), ("2021-04-10", "2021-09-01"), ("01-01-2023", "27-02-2024")]
    for start_date, end_date in periods:
        scope = data[(data["Data"] >= start_date) & (data["Data"] <= end_date)]
        scope_macd = macd[(data["Data"] >= start_date) & (data["Data"] <= end_date)]
        scope_signal = signal[(data["Data"] >= start_date) & (data["Data"] <= end_date)]
        scope_buy_signal_quotation = data_buy_signal_quotation[ (data["Data"] >= start_date) & (data["Data"] <= end_date)]
        scope_sell_signal_quotation = data_sell_signal_quotation[(data["Data"] >= start_date) & (data["Data"] <= end_date)]
        #plot_quotations_chart(scope, scope_buy_signal_quotation, scope_sell_signal_quotation, "History chart " +  start_date + "-" + end_date)
        if not (start_date, end_date) == ("16-09-2020", "27-02-2025"):
            scope_buy_signal = data_buy_signal[(data["Data"] >= start_date) & (data["Data"] <= end_date)]
            scope_sell_signal = data_sell_signal[(data["Data"] >= start_date) & (data["Data"] <= end_date)]
            status = compute_profit_loss(scope, scope_buy_signal_quotation, scope_sell_signal_quotation)
            print("Period: " + start_date + " - " + end_date)
            print("Profit/Loss for each transaction:", [round(float(effort), 2) for effort in status])
            #plot_pl_transactions(scope, scope_macd, scope_signal, scope_buy_signal, scope_sell_signal, "MACD & SIGNAL chart " +  start_date + "-" + end_date)
        if (start_date, end_date) == ("01-01-2023", "27-02-2024"):
            wallet, units, units_value, wallet_cash_units= simulation(scope, scope_buy_signal, scope_sell_signal, scope_macd, scope_signal, 0.4, 0.2, 5, 0.001)
            print("Final investor capital (cash):",round(float(wallet), 2) )
            print("Final investor capital (cash & units):", round(float(wallet_cash_units), 2))
            print("Remaining investor units:", round(float(units)))
            print("Remaining investor units value:", round(float(units_value), 2))
