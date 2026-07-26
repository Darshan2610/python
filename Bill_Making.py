import datetime
while True:
    name = input("Enter Your Name: ")
    total = 0
    my_list = []

    while True:
        item = input("Item: ")
        price = float(input("Price: "))
        qty = float(input("Quantity: "))
        cur_total = price*qty
        total += cur_total
        my_list.append([item, price, qty, cur_total])

        stop = input("CHECK *Press Y: ")

        if stop == "y" or stop == "Y":
            print("\n",name)
            x = datetime.datetime.now()
            print(x,x.strftime("%p"))
            print("Item", "Price", "Qty", "Total", sep="\t")
            for li in my_list:
                print(li[0], li[1], li[2], li[3], sep="\t")
            print("\t\t\t",total)
            break
    break


print("~Code By Neev Jain")
