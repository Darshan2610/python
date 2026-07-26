amt = int(input("Enter The Amount: "))
rate = float(input("Enter The Rate(%): "))
duration = int(input("Enter The Tenure(*In Years): "))
tenure = duration * 12
monthly_rate = rate / 12 / 100
future_value = 0
balance = amt


def sip(amt):
    new_balance = 0
    print(
        f"{'Amount Invested':<18}{'Balance':<12}{'Interest(₹)':<15}{'New Balance':<20}"
    )
    for row in range(1, tenure + 1):
        balance = round((amt + new_balance), 2)
        gain = round((balance * monthly_rate), 2)
        new_balance = round((balance + gain), 2)
        print(f"{amt:<18}{balance:<12}{gain:<15}{new_balance:<20}")
    return new_balance


returns = sip(amt)
amt_invested = amt * tenure
dividend = returns - amt_invested


print("\n")
print("Total Return: ", returns)
print("Amount Invested: ", amt_invested)
print("Total Dividend: ", round((dividend), 3))
