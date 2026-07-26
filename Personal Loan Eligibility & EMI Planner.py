monthly_income = float(input("Enter Your Monthly Income: ₹"))
monthly_expenses = float(input("Enter Your Monthly Expenses: ₹"))
loan_amount = float(input("Enter Your Loan Amount: ₹"))
annual_interest_rate = float(input("Enter Your Annual Interest Rate (%): "))
loan_tenure = int(input("Enter The Loan Tenure (In Years): "))
asset = input("Do You Own An Asset? (Yes/No): ").strip().upper()

# -----------------------------
# Calculations
# -----------------------------
tenure = loan_tenure * 12
monthly_rate = annual_interest_rate / 12 / 100

# Bank allows EMI up to 40% of monthly income
payment_capacity = monthly_income * 0.40

# EMI Formula
emi = (loan_amount * monthly_rate * (1 + monthly_rate) ** tenure) / (
    ((1 + monthly_rate) ** tenure) - 1
)

# Debt-to-Income Ratio
dti = (emi / monthly_income) * 100

# Remaining income after expenses and EMI
remaining_income = monthly_income - monthly_expenses - emi

# DTI Meaning
if dti < 30:
    meaning = "🟢 Excellent"
elif dti <= 40:
    meaning = "🟡 Good"
elif dti <= 50:
    meaning = "🟠 Risky"
else:
    meaning = "🔴 High Risk"

# -----------------------------
# Report
# -----------------------------
print("\n")
print("=" * 65)
print("                 LOAN ELIGIBILITY & EMI REPORT")
print("=" * 65)

print("\nApplicant Details")
print("-" * 65)
print(f"Monthly Income          : ₹{monthly_income:,.2f}")
print(f"Monthly Expenses        : ₹{monthly_expenses:,.2f}")

print("\nLoan Details")
print("-" * 65)
print(f"Loan Amount             : ₹{loan_amount:,.2f}")
print(f"Interest Rate           : {annual_interest_rate:.2f}% per annum")
print(f"Loan Tenure             : {loan_tenure} Years ({tenure} Months)")

print("\nLoan Analysis")
print("-" * 65)
print(f"Monthly EMI             : ₹{emi:,.2f}")
print(f"Maximum Affordable EMI  : ₹{payment_capacity:,.2f}")
print(f"Debt-To-Income Ratio    : {dti:.2f}%")
print(f"Risk Level              : {meaning}")
print(f"Remaining Income        : ₹{remaining_income:,.2f}")

print("\nDecision")
print("-" * 65)

# -----------------------------
# Loan Decision
# -----------------------------
if emi <= payment_capacity and remaining_income > 0:

    print("Loan Status             : ✅ APPROVED")
    print("Reason                  : EMI is within the repayment capacity.")

elif asset == "YES":

    asset_value = float(input("\nEnter Current Market Value Of Your Asset: ₹"))

    if asset_value >= (loan_amount * 0.40):

        print("\nLoan Status             : ✅ APPROVED (Against Asset)")
        print("Reason                  : Asset can be used as collateral.")

        print("\nNOTE:")
        print("If the borrower fails to repay the loan,")
        print("the bank may seize the pledged asset as per the loan agreement.")

    else:

        print("Loan Status             : ❌ REJECTED")
        print("Reason                  : Asset value is insufficient.")

else:

    print("Loan Status             : ❌ REJECTED")
    print("Reason                  :")
    print("- EMI exceeds 40% of monthly income.")
    print("- No eligible collateral available.")

print("=" * 65)


print("\n ~Code By Neev Jain")
