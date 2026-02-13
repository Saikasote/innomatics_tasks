# QUESTION 1
user = {
    'username': 'admin',
    'password': '1234'
}
username = input("Enter Username")
password = input("Enter Password")

# Authentication logic
if username == user['username'] and password == user['password']:
    print("Login Successful")
else:
    print("Invalid Credentials")

# QUESTION 2
marks = [45, 78, 90, 33, 60]
pass_count = 0
fail_count = 0
for score in marks:
    if score >= 50:
        pass_count += 1
    else:
        fail_count += 1
print(f"Total Pass Students: {pass_count}")
print(f"Total Fail Students: {fail_count}")

# QUESTION 3
names = [" Alice ", "bob", " CHARLIE "]
cleaned_names = [name.strip().lower() for name in names]
print(f"Cleaned List: {cleaned_names}")

# QUESTION 4
messages = ["Hi", "Welcome to the platform", "OK"]
for msg in messages:
    length = len(msg)
    status = " (Long Message)" if length > 10 else ""
    print(f"Message: '{msg}' | Length: {length}{status}")

# QUESTION 5
logs = ["INFO", "ERROR", "WARNING", "ERROR"]
error_count = logs.count("ERROR")
print(f"Total ERROR entries found: {error_count}")