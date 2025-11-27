import sys

if len(sys.argv) == 3:
    held = int(sys.argv[1])
    attended = int(sys.argv[2])
else:
    print("No input provided. Using default values...")
    held = 50       # default
    attended = 45   # default

if held == 0:
    print("Classes held cannot be zero.")
else:
    percentage = (attended / held) * 100
    print("Attendance Percentage:", percentage)