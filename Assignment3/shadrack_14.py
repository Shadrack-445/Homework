limit = int(input("How many numbers do you want to enter:"))
numbers = input(f"Enter {limit} numbers you want to find average of with a space between them:")
num = [int(i) for i in numbers.split()]
total = sum(num)
average = float(total / limit)
if len(num)> limit:
    print("You have more numbers than the limit!")
else:
    print(f"Your average is '{average}'")