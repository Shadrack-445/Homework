def get_average(count):
    total = 0.0
    for i in range(count):
        num = float(input(f"Enter number {i+1}: "))
        total += num
    return total / count 

def main():
    n = int(input("How many numbers do you want to average? "))
    avg = get_average(n)
    print("The average is:", float(avg))

main()


# 1. ValueError: Occurs if the user enters a non-numeric value when asked for 'n' or the numbers.
#    The program will crash unless exception handling is added to catch this and prompt the user again.
# 2. ZeroDivisionError: Occurs if the user enters 0 for 'n', causing division by zero in total / count.
#    The program will crash unless exception handling or input validation is added to prevent a count of 0.
