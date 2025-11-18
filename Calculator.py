def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    if y == 0:
        return 'error'
    else:
        return x / y

print("Select method")
print("1. Add")
print("2. Sub")
print("3. Mul")
print("4. Div")

choice = input("Enter choice (1/2/3/4): ")

num1 = int(input("Enter 1st num: "))
num2 = int(input("Enter 2nd num: "))

if choice == '1':
    print("Result: ", add(num1, num2))
elif choice == '2':
    print("Result: ", sub(num1, num2))
elif choice == '3':
    print("Result: ", mul(num1, num2))
elif choice == '4':
    print("Result: ", div(num1, num2))
else:
    print("Invalid input")
