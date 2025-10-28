start_hour = int(input("Enter starting hour (0-23): "))
start_minute = int(input("Enter starting minute (0-59): "))
end_hour = int(input("Enter ending hour (0-23): "))
end_minute = int(input("Enter ending minute (0-59): "))

start_time = start_hour + start_minute / 60
end_time = end_hour + end_minute / 60

rate_before_9pm = 2.50
rate_after_9pm = 1.75
cutoff_time = 21

if end_time <= cutoff_time:
    total = (end_time - start_time) * rate_before_9pm
elif start_time >= cutoff_time:
    total = (end_time - start_time) * rate_after_9pm
else:
    total = (cutoff_time - start_time) * rate_before_9pm + (end_time - cutoff_time) * rate_after_9pm

print("Total bill: $", round(total, 2))
