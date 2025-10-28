P = 10000
n = 12
r = 0.08
t = float(input("Enter the number of years the money will be compounded for:"))
amount = P * (1 + (r/n))**(n * t)
print("Your total amount is", amount)

