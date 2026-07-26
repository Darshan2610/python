while True:

    print("         **Area Calculator**         ")

    print("""        General Instructions:

        The Following Are The Operation Numbers To Find:
        *Press 1 To Find The Area of Square
        *Press 2 To Find The Area of Rectangle
        *Press 3 To Find The Area of Circle
        *Press 4 To Find The Area of Triangle
        
        **PLEASE ENTER A VALID NUMBER!!
        
        """)

    choice = int(input("Please Enter The Operation Number: "))

    if choice == 1:
        while True:
            side = float(input("Please Enter The Length Of THe Side Of The Square:"))
            area = side**2
            print("The Area of Square Is:", area)
            repeat = input("\n Do You Wanna Repeat This Operation With Square? Press Yes Else No:")
            if repeat.upper() == "NO":
                break

    elif choice == 2:
        length = float(input("Please Enter The Length Of The Rectangle:"))
        breadth = float(input("Please Enter The Breadth Of The Rectangle:"))
        area = length * breadth
        print("The Area of Rectangle Is:", area)
        repeat = input("\n Do You Wanna Repeat This Operation With Rectangle? \n Press Yes Else No:")
        if repeat.upper() == "NO":
            break

    elif choice == 3:
        radius = float(input("Please Enter The Radius Of The Circle:"))
        area = 3.14159 * (radius**2)
        print("The Area of Circle Is:", area)
        repeat = input("\n Do You Wanna Repeat This Operation With Circle? \n Press Yes Else No:")
        if repeat.upper() == "NO":
            break

    elif choice == 4:
        height = float(input("Please Enter The Height Of The Side Of The Triangle:"))
        base = float(input("Please Enter The Base Of The Side Of The Triangle:"))
        area = (height * base) / 0.5
        print("The Area of Triangle Is:", area)
        repeat = input("\n Do You Wanna Repeat This Operation With Triangle? \n Press Yes Else No:")
        if repeat.upper() == "NO":
            break

    else:
        print("""
                                ERROR 404!!!
                    YOU HAVE INSERTED AN INVALID OPERATION NUMBER
        PLEASE VERIFY WHETHER YOU HAVE INSERTED A VALID OPERATION NUMBER
            """)

    repeat1 = input("\n Do You Wanna Repeat This Operation? \n Press Yes Else No:")
    if repeat1.upper() == "NO":
        break


print("\n ~Code By Neev Jain")
