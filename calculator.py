operator = input ("Enter the operator (+ - * /): ")
num1 = float(input("Enter the 1st number here: "))
num2 = float(input("enter the 2nd number here: "))

if operator == "+":
    result = (num1+num2)
    print(result)
elif operator == "-":
    result = (num1-num2)
    print(result)
elif operator == "*":
    result = (num1*num2)
    print(result)
elif operator == "/":
    result = (num1/num2)
    print(result)
else:
    print(f"{operator} isn't a valid operator")


print(f"The result of the given function for {num1} & {num2} is {result}")