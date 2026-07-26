# FIBONACCI SERIES:-


n = int(input("Enter A Number: "))
a = 0
b = 1

if n == 1:
    print(0)
elif n <= 0:
    print("Invalid Input")
else:

    print(a)
    print(b)

    for i in range(2, n):
        c = a + b
        a = b
        b = c
        print(c)


print("\n ~Code By Neev Jain")
