def get_some_strings(n):
    strings = []
    for i in range(n):
        s = input(f"Enter string {i+1}: ")
        strings.append(s)
    return strings

def main():
    count = int(input("How many strings will you enter? "))
    user_strings = get_some_strings(count)
    print("Here is the list of strings you entered:")
    print(user_strings)

main()
