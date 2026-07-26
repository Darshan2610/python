n = input("Enter A Number: ")
t = n[::-1]

if n.isdigit():

    if n == t:
        print(n,"Is A Palindrome")
    else:
        print(n,"Is Not A Palindrome")

else:
    print("Invalid Input!!")


print("\n ~Code By Neev Jain")
