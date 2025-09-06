import sys

def add(a, b):
   return a + b
def sub(a,b):
    return a - b
def mul(a,b):
    return a * b
def div(a,b):
    return a / b

a = float(sys.argv[1])
operation = sys.argv[2]
b = float(sys.argv[3])
if operation == 'add':
    print("The Addition of the Value :",add(a, b))
elif operation == 'sub':
    print("The Subtraction of the Value :",sub(a, b))
elif operation == 'mul':
    print("The Multiplication of the Value :",mul(a, b))
elif operation == 'div':
    print("The Division of the Value :",div(a, b))
else:
    print('Invalid operation')