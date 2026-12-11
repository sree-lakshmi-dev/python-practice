print("******************************* SIMPLE CALCULATOR:*********************************")

a=int(input("enter the first number:"))
b=int(input("enter the second number"))
choice=input("enter the choice:")
match choice:

    case'+':
        result=a+b
        print(f"{a}{choice}{b}={result}")
    case'-':
        result=a-b
        print(f"{a}{choice}{b}={result}")
    case'/':
        if b==0:
            print("not divided by zero")
        else:
            result=a/b
            print(f"{a}{choice}{b}={result}")
    case'%':
        if b==0:
            print("cannot perform modulo with zero")
        else:
            result=a%b
            print(f"{a}{choice}{b}={result}")
    case'*':
        result=a*b
        print(f"{a}{choice}{b}={result}")
    case _:
        print("not the correct choice:")


