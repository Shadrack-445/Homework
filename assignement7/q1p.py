n = int(input("Enter which Fibonacci number to find (n >= 1): "))

if n == 1:
    fib_n = 1
elif n == 2:
    fib_n = 1
else:
    a, b = 1, 1 
    for _ in range(3, n + 1):
        fib_n = a + b
        a, b = b, fib_n

print(f"The {n}th Fibonacci number is: {fib_n}")
