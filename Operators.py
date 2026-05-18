num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, %): ")
num2 = float(input("Enter second number: "))


# operator = input("Enter operator (+, -, *, /, %): ")

match operator:

    case "+":
        print("Result:", num1 + num2)

    case "-":
        print("Result:", num1 - num2)

    case "*":
        print("Result:", num1 * num2)

    case "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            print("Result:", num1 / num2)

    case "%":
        if num2 == 0:
            print("Error: Modulus by zero is not allowed.")
        else:
            print("Result:", num1 % num2)

    case _:
        print("Invalid operator entered.")