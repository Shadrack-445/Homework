sum_total = 0

while True:
    num = int(input("Enter a number (999 to stop): "))
    if num == 999:
        break 
    sum_total += num

print("Sum of the numbers entered is:", sum_total)
