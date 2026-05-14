import sys


def main():
    while True:

        print("Welcome to basic console calculator")
        a = int(input("Enter your first number to calculate.."))
        try:
            o = input("\n Enter (+, - , *, /) any one to operate")
            if o not in ['+', '-' , '*', '/']:

                raise ValueError("Invalid Operator!")
        except ValueError:
            print("Invalid Operator, exiting program fuck off")
            sys.exit()
        b = int(input("\n Enter your second number to calculate.."))
        result =  0
        match o:
            case '+':
                result = a+b
            case "-":
                result = a-b
            case "*":
                result = a*b
            case '/':
                if b == 0:
                    print("Error: Cannot divide by zero")
                    sys.exit()
                result = a/b
            case _:
                print("what the helly")
                sys.exit()

        print(f"{result}")

        again  = input("Press y to get the fuck out (y/n)?")
        if again.lower() != 'y':
            print('Thanks for using the calculate.')
            break





main()

