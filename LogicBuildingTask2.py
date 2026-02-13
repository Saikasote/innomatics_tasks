# --- Problem 1: Unique Words in a Sentence ---
sentence = "python is easy and python is powerful"
words = sentence.split()
unique_words = set(words)

print(f"Unique words count: {len(unique_words)}")
print(f"Unique words: {unique_words}\n")
print("------------------------------------------------------------------------------")


# Problem 2
employees = {
    "Ravi": 75000,
    "Anita": 68000,
    "Kiran": 72000
}

# Finding the key with the maximum value
curr_max_salary = 0
emp_name = ""

for name in employees:
    if employees[name] > curr_max_salary:
        curr_max_salary = employees[name]
        emp_name = name

print(f"Highest Salary: {emp_name} - {curr_max_salary}")
print("------------------------------------------------------------------------------")


# --- Problem 3: Find Maximum and Minimum Values ---
numbers = [45, 22, 89, 10, 66]
max_val = numbers[0]
min_val = numbers[0]

for num in numbers:
    if num > max_val:
        max_val = num
    if num < min_val:
        min_val = num

print(f"List: {numbers}")
print(f"Max: {max_val} | Min: {min_val}\n")
print("------------------------------------------------------------------------------")

# --- Problem 4: Count Products Above a Price Threshold ---
prices = [450, 1200, 899, 1500, 300]
threshold_count = sum(1 for price in prices if price > 1000)
print(f"Products above 1000: {threshold_count}\n")


# --- Problem 5: Calculate Attendance Percentage ---
attendance = ["P", "P", "A", "P", "P"]
present_days = attendance.count("P")
attendance_percentage = (present_days / len(attendance)) * 100
print(f"Attendance Percentage: {attendance_percentage}\n")
print("------------------------------------------------------------------------------")


# --- Problem 6: Remove Duplicate Phone Numbers ---
phone_numbers = [9876543210, 9123456789, 9876543210]
unique_phones = set(phone_numbers)
print(f"Unique phone numbers: {unique_phones}\n")
print("------------------------------------------------------------------------------")


# --- Problem 7: Count Character Frequency ---
text = "pythonp"
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1
print(f"Character Frequency: {frequency}\n")
print("------------------------------------------------------------------------------")


# --- Problem 8: Convert List to Tuple ---
data_list = [10, 20, 30]
data_tuple = tuple(data_list)
print(f"Tuple: {data_tuple}\n")
print("------------------------------------------------------------------------------")


# --- Problem 9: Check if a Key Exists in a Dictionary ---
employee_data = {"Name": "Ravi", "ID": 101}
search_key = "Name"
if search_key in employee_data:
    print("Employee exists\n")
else:
    print("Employee not found\n")
print("------------------------------------------------------------------------------")

# --- Problem 10: Calculate Average Marks ---
marks = [80, 70, 60, 80]
average = sum(marks) / len(marks)
print(f"Average Marks: {average}")
print("------------------------------------------------------------------------------")