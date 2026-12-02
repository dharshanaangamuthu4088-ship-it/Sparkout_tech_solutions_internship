print("Welcome to \"CALZO\".\n Lets do some basic arithmetic operations")
def calculate(a,b,op):
    match op:
        case"+":
            return a+b
        case"-":
            return a-b
        case"*":
            return a*b
        case"/":
            if b!=0:
                return a/b
            return "Error: Division by zero"
        case"%":
            if b!=0:
              return a%b
            return "Error: Division by zero"
        case"**":
            return a**b
        case"//":
            if b!=0:
                return a//b
            return "Error: Division by zero"
        case _:
            return "Invalid operation"
print("ENTER YOUR FIRST NUMBER: ")
a = float(input())
print("ENTER YOUR SECOND NUMBER: ")
b = float(input())
print("ENTER THE OPERATION (+, -, *, /, %, **, //): ")
op = input().strip()
result = calculate(a, b, op)
print(f"Result: {result}")