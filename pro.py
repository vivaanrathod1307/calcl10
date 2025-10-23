num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
operation=input("Enter operation (+, -, *, /): ")
if operation=='+':
    answer=num1+num2
elif operation=='-':
    answer=num1-num2
elif operation=='*':
    answer=num1*num2
elif operation=='/':
    answer=num1//num2
print("The answer is:", answer)