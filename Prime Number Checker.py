def prime():
    n = int(input("Enter A Number: "))
    for i in range(2,n):
        if n%i == 0:
            return("It Is Not A Prime Number")
    else:
        return ("It Is A Prime Number")
    
print(prime())