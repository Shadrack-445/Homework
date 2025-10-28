n = int(input("Enter a starting natural number: "))

if n <= 0:
    print("Please enter a positive integer.")
else:
    print("Syracuse sequence starting with", n, ":")
    while n != 1:
        print(n, end=" ")
        if n % 2 == 0:
            n = n // 2  
        else:
            n = 3 * n + 1
    print(1)
