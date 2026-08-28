import matplotlib.pyplot as plt

# Plot for closing prices with buy/sell signal
def plot_quotations_chart(scope, data_buy_signal_quotation, data_sell_signal_quotation, title):
    plt.figure(figsize=(16, 8))
    plt.plot(scope["Data"], scope["Zamkniecie"], label="Closing Prices", color="blue")
    plt.plot(scope["Data"], data_buy_signal_quotation, marker='^', color='green', label="Buy Signal")
    plt.plot(scope["Data"], data_sell_signal_quotation, marker='v', color='red', label="Sell Signal")
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Closing Prices")
    plt.legend()
    plt.grid()
    #plt.savefig(title + ".png")
    plt.show()


# Plot for MACD & SIGNAL with buy/sell signal
def plot_macd_signal(file, macd, signal, buy_signal, sell_signal):
    plt.figure(figsize=(16, 8))
    plt.plot (file["Data"], macd, label="MACD", color="blue")
    plt.plot(file["Data"], signal, label="SIGNAL", color="orange")
    plt.plot(file["Data"], buy_signal, marker='^', color='green', label="Buy Signal")
    plt.plot(file["Data"], sell_signal, marker='v', color='red', label="Sell Signal")
    plt.title("MACD & SIGNAL chart (16.09.2020 - 27.02.2025)")
    plt.xlabel("Date")
    plt.ylabel("Value")
    plt.legend()
    plt.grid()
    #plt.savefig("09_2020_02_2025.png")
    plt.show()


# Plot for profit/loss transactions with crossovers
def plot_pl_transactions(scope, macd, signal, data_buy_signal, data_sell_signal, title):
    plt.figure(figsize=(16, 8))
    plt.plot(scope["Data"], macd, label="MACD", color="blue")
    plt.plot(scope["Data"], signal, label="SIGNAL", color="orange")
    plt.plot(scope["Data"], data_buy_signal, marker='^', color='green', label="Buy Signal")
    plt.plot(scope["Data"], data_sell_signal, marker='v', color='red', label="Sell Signal")
    crossover_x = []
    crossover_y = []

    for i in range(1, len(scope)):
        current_macd = macd.iloc[i]
        previous_macd = macd.iloc[i - 1]
        current_signal = signal.iloc[i]
        previous_signal = signal.iloc[i - 1]
        if (current_macd > current_signal and previous_macd <= previous_signal) or (current_macd < current_signal and previous_macd >= previous_signal):
            alpha = (previous_signal - previous_macd) / ((current_macd - previous_macd) - (current_signal - previous_signal))
            point_x = scope["Data"].iloc[i - 1] + alpha * (scope["Data"].iloc[i] - scope["Data"].iloc[i - 1])
            point_y = previous_macd + alpha * (current_macd - previous_macd)
            crossover_x.append(point_x)
            crossover_y.append(point_y)

    plt.plot(crossover_x, crossover_y, marker='x', color='black', linestyle='', mew=2, label="MACD & SIGNAL Crossover")
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Value")
    plt.legend()
    plt.grid()
    #plt.savefig(title + ".png")
    plt.show()


# Plot for stock/wallet holdings: value, quantity
def plot_holdings(transaction_dates, stock_units, title, label):
    plt.figure(figsize=(16, 8))
    plt.plot(transaction_dates, stock_units, label="Stock Units", color="green")
    plt.xlabel("Date")
    plt.ylabel(label)
    plt.title(title)
    plt.legend()
    plt.grid()
    #plt.savefig(title + ".png")
    plt.show()