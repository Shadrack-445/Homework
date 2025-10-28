limit = int(input("How many numbers do you want to sum:"))
numbers = input(f"Enter {limit} numbers you want to sum with a space between them:")
num = [int(i) for i in numbers.split()]
total = sum(num)
if len(num)> limit:
    print("You have more numbers than the limit!")
else:
    print(f"Your total is '{total}'")
