# ============================================================
#                STOCK PORTFOLIO ANALYZER
#                   Code By Neev Jain
# ============================================================

# ---------------------- User Details ----------------------- #
user_name = input("Enter Your Name: ").strip()
capital = float(input("Enter The Amount Of Capital: "))

# ---------------- Portfolio Variables ---------------------- #
stocks = 0
capital_invested = 0
total_profit = 0

highest_allocation = -1
highest_return = float("-inf")
lowest_return = float("inf")

best_stock = ""
worst_stock = ""
most_invested_stock = ""

# ---------------------- Lists ------------------------------ #
stock_names = []
quantities = []
investments = []
current_values = []
profits = []
return_percentages = []
allocations = []

# ============================================================
#                    STOCK INPUT LOOP
# ============================================================

while True:

    print("\n" + "=" * 60)
    print(f"Stock #{stocks + 1}")
    print("=" * 60)

    stock_name = input("Enter The Name Of The Stock  : ").strip()
    quantity = int(input("Enter The Quantity         : "))
    purchase_price = float(input("Enter The Purchase Price  : "))
    current_price = float(input("Enter The Current Price   : "))

    # ---------------- Calculations ---------------- #

    investment = quantity * purchase_price
    current_value = quantity * current_price
    profit = (current_price - purchase_price) * quantity
    return_percentage = (profit / investment) * 100 if investment != 0 else 0
    allocation = (investment / capital) * 100 if capital != 0 else 0

    # ---------------- Store Data ---------------- #

    stock_names.append(stock_name)
    quantities.append(quantity)
    investments.append(investment)
    current_values.append(current_value)
    profits.append(profit)
    return_percentages.append(return_percentage)
    allocations.append(allocation)

    # ---------------- Update Portfolio ---------------- #

    stocks += 1
    capital_invested += investment
    total_profit += profit

    # ---------------- Best Stock ---------------- #

    if return_percentage > highest_return:
        highest_return = return_percentage
        best_stock = stock_name

    # ---------------- Worst Stock ---------------- #

    if return_percentage < lowest_return:
        lowest_return = return_percentage
        worst_stock = stock_name

    # ---------------- Highest Allocation ---------------- #

    if allocation > highest_allocation:
        highest_allocation = allocation
        most_invested_stock = stock_name

    # ---------------- Continue / Report ---------------- #

    while True:
        stop = input("\nDo you want to generate the report? (Y/N): ").strip().upper()

        if stop in ["Y", "N"]:
            break

        print("Please enter only Y or N.")

    if stop == "N":
        continue

    # ============================================================
    #                 CAPITAL VALIDATION
    # ============================================================

    if capital_invested > capital:

        excess = capital_invested - capital

        print("\n" + "=" * 60)
        print("❌ ERROR : INSUFFICIENT CAPITAL")
        print("=" * 60)
        print(f"Total Capital      : ₹{capital:,.2f}")
        print(f"Total Investment   : ₹{capital_invested:,.2f}")
        print(f"Excess Investment  : ₹{excess:,.2f}")
        print("\nPlease reduce your investment and try again.")
        print("=" * 60)

        break

    # ============================================================
    #                 FINAL PORTFOLIO CALCULATIONS
    # ============================================================

    current_portfolio_value = capital_invested + total_profit
    overall_returns = (
        (total_profit / capital_invested) * 100 if capital_invested != 0 else 0
    )

    capital_available = capital - capital_invested
    capital_utilization = (capital_invested / capital) * 100 if capital != 0 else 0

    # ---------------- Portfolio Rating ---------------- #

    if highest_allocation > 50:
        portfolio_rating = "🔴 Highly Concentrated"

    elif highest_allocation >= 30:
        portfolio_rating = "🟡 Moderately Diversified"

    else:
        portfolio_rating = "🟢 Well Diversified"

    # ---------------- Risk Level ---------------- #

    if highest_allocation > 60:
        risk = "🔴 High Risk"

    elif highest_allocation >= 40:
        risk = "🟡 Medium Risk"

    else:
        risk = "🟢 Low Risk"

    # ---------------- Performance ---------------- #

    if capital_utilization > 90:
        capital_utillization_status = "⭐ Excellent"

    elif capital_utilization >= 70:
        capital_utillization_status = "🟢 Good"

    elif capital_utilization >= 40:
        capital_utillization_status = "🟡 Average"

    else:
        capital_utillization_status = "🔴 Poor"

    # ============================================================
    #                     FINAL REPORT
    # ============================================================

    print("\n" + "=" * 70)
    print(" " * 22 + "STOCK PORTFOLIO ANALYZER")
    print("=" * 70)

    print("\nPORTFOLIO ANALYSIS")
    print("-" * 70)

    print(f"{'Investor Name':30}: {user_name}")
    print(f"{'Total Capital':30}: ₹{capital:,.2f}")
    print(f"{'Companies Invested':30}: {stocks}")
    print(f"{'Total Investment':30}: ₹{capital_invested:,.2f}")
    print(f"{'Current Portfolio Value':30}: ₹{current_portfolio_value:,.2f}")
    print(f"{'Total Profit / Loss':30}: ₹{total_profit:,.2f}")
    print(f"{'Overall Return':30}: {overall_returns:.2f}%")
    print(f"{'Portfolio Rating':30}: {portfolio_rating}")
    print(f"{'Risk Level':30}: {risk}")
    print(f"{'Capital Utilization':30}: {capital_utilization:.2f}%")
    print(f"{'Capital Utilization':30}: {capital_utillization_status}")
    print(f"{'Capital Available':30}: ₹{capital_available:,.2f}")

    # ============================================================
    #               INDIVIDUAL STOCK ANALYSIS
    # ============================================================

    print("\n" + "=" * 70)
    print("INDIVIDUAL STOCK ANALYSIS")
    print("=" * 70)

    for i in range(stocks):

        if return_percentages[i] >= 0:
            status = "🟢 Profit"
        else:
            status = "🔴 Loss"

        print(f"\nStock #{i + 1}")
        print("-" * 70)

        print(f"{'Stock Name':25}: {stock_names[i]}")
        print(f"{'Quantity':25}: {quantities[i]} Units")
        print(f"{'Investment':25}: ₹{investments[i]:,.2f}")
        print(f"{'Current Value':25}: ₹{current_values[i]:,.2f}")
        print(f"{'Profit / Loss':25}: ₹{profits[i]:,.2f}")
        print(f"{'Return':25}: {return_percentages[i]:.2f}%")
        print(f"{'Allocation':25}: {allocations[i]:.2f}%")
        print(f"{'Status':25}: {status}")

    # ============================================================
    #                  PORTFOLIO INSIGHTS
    # ============================================================

    print("\n" + "=" * 70)
    print("PORTFOLIO INSIGHTS")
    print("=" * 70)

    print(f"✓ Best Performing Stock  : {best_stock} ({highest_return:.2f}%)")
    print(f"✗ Worst Performing Stock : {worst_stock} ({lowest_return:.2f}%)")
    print(
        f"💰 Most Invested Stock   : {most_invested_stock} ({highest_allocation:.2f}%)"
    )
    print(f"📈 Total Stocks Held     : {stocks}")

    print("=" * 70)

    break

print("\n~ Code By Neev Jain")
