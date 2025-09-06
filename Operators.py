'''
1. Create two variables a and b with numeric values.
Calculate the sum, difference, product, and quotient of a and b.
Print the results.

import sys


def sum(a, b):
    return a+b
def diff(a, b):
    return a-b
def product(a, b):
    return a*b
def quotient(a, b):
    return a/b

a = int(sys.argv[1])
operator = sys.argv[2]
b = int(sys.argv[3])
if operator == 'sum':
    print(sum(a, b))
elif operator == 'diff':
    print(abs(diff(a, b)))
elif operator == 'product':
    print(product(a, b))
elif operator == 'quotient':
    print(quotient(a, b))
else:
    print('Invalid operator')

'''
#import sys

'''
2. Compare the values of a and b using the following comparison operators: <, >, <=, >=, ==, and !=.
Print the results of each comparison.

def greaterthan(a, b):
    if a > b:
        return True
    else:
        return False
def lessthan(a, b):
    if a < b:
        return True
    else:
        return False
def greaterthenequal(a, b):
    if a >= b:
        return True
    else:
        return False
def lessthenequal(a, b):
    if a <= b:
        return True
    else:
        return False
def equals(a, b):
    if a == b:
        return True
    else:
        return False
def notequals(a, b):
    if a != b:
        return True
    else:
        return False
a = int(sys.argv[1])
operator = sys.argv[2]
b = int(sys.argv[3])

if operator == '>':
    print(greaterthan(a, b))
elif operator == '<':
    print(lessthan(a, b))
elif operator == '<=':
    print(lessthenequal(a, b))
elif operator == '>=':
    print(greaterthenequal(a, b))
elif operator == '==':
    print(equals(a, b))
elif operator == '!=':
    print(notequals(a, b))
else:
    print('Invalid operator')

'''
'''
3. Create two boolean variables, x and y.
Use logical operators (and, or, not) to perform various logical operations on x and y.
Print the results.


def logical_and(x, y):
    return x and y
def logical_or(x, y):
    return x or y
def logical_not(x):
    return not x

x = sys.argv[1]
operator = sys.argv[2]
y = sys.argv[3]

if operator == 'and':
    print(logical_and(x, y))
elif operator == 'or':
    print(logical_or(x, y))
elif operator == 'not':
    print(logical_not(x))
else:
    print('Invalid operator')
'''

'''
4. Create a list my_list containing a few elements.
Use identity operators (is and is not) to check if two variables are the same object.
Use membership operators (in and not in) to check if an element is present in my_list.
Print the results.
'''
import sys
def my_list(arr):
    a = int(input("Enter the element to check : "))
    if a in arr:
            return True
    else:
            return False
n = sys.argv[1:]
num = []
for i in n:
    num.append(int(i))
print(my_list(num))
