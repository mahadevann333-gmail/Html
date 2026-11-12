attendance = [18, 20, 19, 15, 21]

full_days = 0
total_attendance = 0

for count in attendance:

    if count >= 20:
        print("Full")
        full_days += 1
    else:
        print("Not Full")

    total_attendance += count

print("Number of full days:", full_days)
print("Total attendance:", total_attendance)