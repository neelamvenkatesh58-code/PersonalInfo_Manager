# Personal Information Manager

# Step 1: Get user input
name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")

# Step 2: Get hobbies (multiple)
hobbies = input("Enter your hobbies (comma-separated): ")

# Step 3: Format the hobbies
hobby_list = [h.strip() for h in hobbies.split(",")]

# Step 4: Display formatted output
print("\n===== Personal Information =====")
print(f"Name   : {name}")
print(f"Age    : {age}")
print(f"City   : {city}")
print(f"Hobbies: {', '.join(hobby_list)}")
print("================================")

# Optional: Save info to file
with open("personal_info.txt", "w") as f:
    f.write(f"Name: {name}\nAge: {age}\nCity: {city}\nHobbies: {', '.join(hobby_list)}")

print("\nYour details have been saved to personal_info.txt!")
