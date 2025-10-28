def sumList(nums):
    total = 0
    for n in nums:
        total += n
    return total

def main():
    numbers = [12, 17, 32, 9, 5]
    print("Numbers:", numbers)
    print("Sum of list:", sumList(numbers))

main()
