username = input("Enter Username: ")
attempts = int(input("Enter Number of Login Attempts: "))

if attempts > 5:
    print("\n⚠️ Suspicious Login Activity Detected")
    print("User:", username)
else:
    print("\n✅ Normal Login Activity")
    print("User:", username)