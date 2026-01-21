while True:
    print("choose the operation you want to perform")
    print("enter 1: Addition")
    print("enter 2: Subtraction")
    print("enter 3: Multiplication")
    print("enter  4: Division")
    print("enter 5: square root")
    print("enter 6: exit")
    i = int(input("enter your choice: "))

    if i == 1:
        a = int(input("enter first number: "))
        b = int(input("enter second number: "))
        print(a, "+", b, "=", a+b)
    
    elif i == 2:
        a = int(input("enter first number: "))
        b = int(input("enter second number: "))
        print(a, "-", b, "=", a-b)

    elif i == 3:
        a = int(input("enter first number: "))
        b = int(input("enter second number: "))
        print(a, "*", b, "=", a*b)

    elif i == 4:
        a = int(input("enter first number: "))
        b = int(input("enter second number: "))
        print(a, "/", b, "=", a/b)

    elif i == 5:
        a = int(input("enter first number: "))
        print(a,  "=", a**0.5)
    
    else:
        break

