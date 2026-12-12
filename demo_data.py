# Dados sintéticos, sem ligação a mercados reais.
PRICES = {'bitcoin': 65000.0, 'ethereum': 3400.0, 'tether': 1.0, 'ripple': 0.62, 'xrp': 0.62, 'solana': 145.0, 'bnb': 550.0, 'cardano': 0.45, 'dogecoin': 0.12, 'avalanche-2': 34.0, 'matic-network': 0.70}
ALIASES = {'btc': 'bitcoin', 'eth': 'ethereum', 'sol': 'solana', 'ada': 'cardano', 'doge': 'dogecoin', 'avax': 'avalanche-2', 'matic': 'matic-network', 'usdt': 'tether'}
def price(coin):
    coin = coin.lower()
    return PRICES.get(ALIASES.get(coin, coin), 0.0)
def history(coin):
    value = price(coin)
    return [value * (1 + 0.002 * (i - 23) + 0.012 * ((i % 7) - 3)) for i in range(24)] if value else []
NEWS = ['[DEMO] Bitcoin adoption expands in simulated market', '[DEMO] Ethereum research shows promising results', '[DEMO] SOL faces simulated volatility', '[DEMO] XRP records a positive test scenario']
