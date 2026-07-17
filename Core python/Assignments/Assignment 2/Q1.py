#convert the time entered in hh, min and sec into seconds.

hours = int(input("Enter hours: "))
minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))

# Convert to total seconds
total_sec = hours * 3600 + minutes * 60 + seconds

print("Total seconds:", total_sec)

# 2 hr = 2 × 3600 = 7200 seconds
# 15 min = 15 × 60 = 900 seconds
# 30 sec = 30 seconds

# Total = 7200 + 900 + 30 = 8130 seconds