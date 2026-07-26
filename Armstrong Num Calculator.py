while True:
    n = int(input("Please Enter A Number: "))
    temp = n
    cube = 0
    res = 0

    while temp > 0:
        dig = temp%10
        cube = dig**3
        temp =  temp//10
        res += cube

    if n == res:
        print(n,"Is A Armstrong Number")
    else:
        print(n,"Is Not A Armstrong Number")

    repeat = input("\n Do You Want TO Repeat The Operation? \n Press Yes Else No: \n")
    if repeat.upper() == "NO":
        break
    
print("\n ~Code By Neev Jain")