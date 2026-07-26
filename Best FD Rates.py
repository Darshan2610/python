fd_amt = float(input("Total Investment(₹): "))
fd_tenure = int(input("Tenure Period (*In Years): "))
fd_rates = {
    "Suryoday Small Finance Bank": 8.10,
    "Utkarsh Small Finance Bank": 8.10,
    "Jana Small Finance Bank": 8.00,
    "Equitas Small Finance Bank": 8.00,
    "Shivalik Small Finance Bank": 8.00,
    "ESAF Small Finance Bank": 7.75,
    "Ujjivan Small Finance Bank": 7.55,
    "AU Small Finance Bank": 7.40,
    "DCB Bank": 7.50,
    "IDFC FIRST Bank": 7.35,
    "CSB Bank": 7.35,
    "Jammu & Kashmir Bank": 7.30,
    "Yes Bank": 7.25,
    "City Union Bank": 7.25,
    "Dhanlaxmi Bank": 7.25,
    "Tamilnad Mercantile Bank": 7.25,
    "Bandhan Bank": 7.00,
    "RBL Bank": 7.00,
    "IndusInd Bank": 7.00,
    "Punjab & Sind Bank": 6.85,
    "Indian Bank": 6.80,
    "Bank of Baroda": 6.75,
    "Bank of India": 6.70,
    "Union Bank of India": 6.65,
    "Bank of Maharashtra": 6.65,
    "HDFC Bank": 6.50,
    "ICICI Bank": 6.50,
    "Axis Bank": 6.45,
    "State Bank of India": 6.45,
    "Punjab & Sind Bank": 6.85,
    "Indian Bank": 6.80,
    "Bank of Baroda": 6.75,
    "Bank of India": 6.70,
    "Union Bank of India": 6.65,
    "Bank of Maharashtra": 6.65,
    "HDFC Bank": 6.50,
    "ICICI Bank": 6.50,
    "Axis Bank": 6.45,
    "State Bank of India": 6.45,
}

print("\n")
print(
    f"{'Banks':<35}{'Investment(₹)':<18}{'Interest Rate(%)':<23}{'Return At Maturity(₹)':<20}"
)
for bank, rate in fd_rates.items():
    balance = fd_amt
    for time in range(1, fd_tenure + 1):
        gain = balance * rate / 100
        balance = round((balance + gain), 2)
    print(f"{bank:<35}{fd_amt:<18}{rate:<23}{balance:<20}")


for bank, rate in fd_rates.items():
    highest_rate = 0
    best_bank = ""
    for bank, rate in fd_rates.items():
        if rate > highest_rate:
            highest_rate = rate
            best_bank = bank

for bank, rate in fd_rates.items():
    lowest_rate = 100
    lesspreferred_bank = ""
    if rate < lowest_rate:
        lowest_rate = rate
        lesspreferred_bank = bank


print("\n")
print("The Bank With Highest Rate Of Return:")
print("Best Bank: ", best_bank)
print("Rate Of Return; ", highest_rate)

print("\n")
print("The Bank To Be Avoided:")
print("Less Preferred Bank: ", lesspreferred_bank)
print("Rate Of Return; ", lowest_rate)
