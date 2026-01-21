# Currency Converter (Fixed Rates Version)

# Predefined exchange rates compared to USD
rates = {
    'USD': 1.0,     # US Dollar
    'EUR': 0.92,    # Euro
    'INR': 83.50,   # Indian Rupee
    'GBP': 0.78,    # British Pound
    'JPY': 155.30   # Japanese Yen
}

def currency_converter(amount, from_currency, to_currency):
    # Convert from source currency to USD first
    amount_in_usd = amount / rates[from_currency.upper()]
    # Convert from USD to target currency
    converted_amount = amount_in_usd * rates[to_currency.upper()]
    return converted_amount

# Main Program
print("Available Currencies:", list(rates.keys()))

try:
    amount = float(input("Enter amount: "))
    from_currency = input("From Currency (e.g., USD): ").upper()
    to_currency = input("To Currency (e.g., INR): ").upper()

    if from_currency in rates and to_currency in rates:
        result = currency_converter(amount, from_currency, to_currency)
        print(f"{amount} {from_currency} = {result:.2f} {to_currency}")
    else:
        print("Invalid currency code. Available options:", list(rates.keys()))

except ValueError:
    print("Invalid amount entered. Please enter a number.")
