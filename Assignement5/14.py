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
