
# Using if 
x = -5

if x != 0:
    result = 10 / x
    print("Result using if:", result)
else:
    print("Cannot divide by zero (handled by if)")

# Using try/except
y = -5

try:
    result = 10 / y
    print("Result using try/except:", result)
except ZeroDivisionError:
    print("Cannot divide by zero (handled by try/except)")


# Similarities:
#- Both handle special cases and prevent the program from crashing.
# Differences:
#- 'if' is proactive; 'try/except' is reactive.
#- 'if' is for expected conditions; 'try/except' can handle unexpected runtime errors.
