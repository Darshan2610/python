loan_amt = int(input("Enter The Loan Amount: "))
rate = float(input("Enter The Rate Of Interest: "))
tenure = int(input("Enter The Loan Tenure(*In Months): "))
statement = []

print("\nLoan Amount:", loan_amt)
print("Interest Rate:", rate, "%")
print("Tenure:", tenure, "Months")

monthly_int = rate / 12 / 100

emi = (
    loan_amt
    * (monthly_int * (1 + monthly_int) ** tenure)
    / ((1 + monthly_int) ** tenure - 1)
)

balance = loan_amt

for month in range(1, tenure + 1):
    ipmt = balance * monthly_int
    ppmt = emi - ipmt
    pmt = ipmt + ppmt
    balance = balance - ppmt

    statement.append(
        [month, round(ipmt, 2), round(ppmt, 2), round(pmt, 2), round(balance, 2)]
    )

print()

print(f"{'Month':<8}{'Interest':<15}{'Principal':<15}{'Payment':<15}{'Balance':<15}")

for i in statement:
    print(f"{i[0]:<8}" f"{i[1]:<15}" f"{i[2]:<15}" f"{i[3]:<15}" f"{i[4]:<15}")

total_interest = 0

for i in statement:
    total_interest += i[1]

total_payment = emi * tenure

print("\nLoan Amount:", loan_amt)
print("EMI:", round(emi, 2))
print("Total Interest Paid:", round(total_interest, 2))
print("Total Amount Paid:", round(total_payment, 2))
