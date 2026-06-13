def main():
    print("Welcome to the calculator!")
    user_input()

   
def user_input():
    while True:
        try:
            num1 = int(input("Enter First Number!: "))
            num2 = int(input("Enter a second number!: "))
            break

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    print("Choose from 1-5 from the following operations: ")
    print("1: Addition")
    print("2: Subtraction")
    print("3: Multiplication")
    print("4: Division")
    print("5: Modulus")
    print("Enter the operation below!")

    while True:
        try:
            operation = int(input("State the operation you want to perfom: "))
            break

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    perfom_operation(num1, num2, operation)


def perfom_operation(num1, num2, operation):
    match operation:
        case 1:
            print("Answer: " , num1 + num2)
        case 2:
            print("Answer: " , num1 - num2)
        case 3:
            print("Answer: " , num1 * num2)
        case 4 :
            print("Answer: " , num1 / num2)
        case 5 :
            print("Answer: " , num1 % num2)
        case _:
            print("Invalid operation! Please choose a number between 1 and 5.")
    

if __name__ == "__main__":
    main()














