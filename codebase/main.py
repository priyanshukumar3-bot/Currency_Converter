rates = {
    "INR": 1,
    "USD": 83,
    "EUR": 90,
    "GBP": 105
}


def convert_currency(amount, from_curr, to_curr):
    inr_amount = amount * rates[from_curr]
    return round(inr_amount / rates[to_curr], 2)


def main():
    print("CURRENCY CONVERTER")
    print("Available currencies: INR, USD, EUR, GBP")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Enter a number.")
        return

    from_curr = input("From currency: ").strip().upper()
    to_curr = input("To currency: ").strip().upper()

    if from_curr not in rates:
        print(f"Unsupported currency '{from_curr}'. Available: INR, USD, EUR, GBP")
        return

    if to_curr not in rates:
        print(f"Unsupported currency '{to_curr}'. Available: INR, USD, EUR, GBP")
        return

    if amount < 0:
        print("Amount cannot be negative.")
        return

    result = convert_currency(amount, from_curr, to_curr)
    print(f"{amount:g} {from_curr} = {result:.2f} {to_curr}")


main()