def fibonacci(n):
    a = 0
    b = 1
    c = 1
    for i in range(0,n):
        fib = a + b + c
        a = b
        b = c
        c = fib
    print(a)
number = int(input("Enter a number: "))
fibonacci(number)