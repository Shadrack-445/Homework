age = int(input("Enter your age: "))
citizenship_years = int(input("Enter years of US citizenship: "))

if age >= 30 and citizenship_years >= 9:
    senator_eligibility = "Eligible"
else:
    senator_eligibility = "Not eligible"

if age >= 25 and citizenship_years >= 7:
    rep_eligibility = "Eligible"
else:
    rep_eligibility = "Not eligible"

print("US Senator eligibility:", senator_eligibility)
print("US Representative eligibility:", rep_eligibility)
