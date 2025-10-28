words = input("Enter words to generate an acronym: ")
list = words.split()
acronym = ""

for w in list:
    acronym += w[0].upper()

print(acronym)

