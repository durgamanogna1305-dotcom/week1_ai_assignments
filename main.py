import json
import random
import datetime

# 1. Ask the user for their name and say hello
name = input("Enter your name: ")
print(f"Welcome, {name}!")

# 2. Open and read the tips.json file
with open("tips.json", "r") as file:
    data = json.load(file)

# 3. Keep showing the menu until the user wants to quit
while True:
    print("\n--- MENU ---")
    print("1. Get Study Tip")
    print("2. Get Motivation")
    print("3. Show Date & Time")
    print("4. Exit")
    
    choice = input("Pick a number (1-4): ")

    # If they choose Option 1: Study Tip
    if choice == "1":
        result = random.choice(data["study_tips"])
        print(f"Tip: {result}")
        
    # If they choose Option 2: Motivation
    elif choice == "2":
        result = random.choice(data["motivational_quotes"])
        print(f"Quote: {result}")
        
    # If they choose Option 3: Date and Time
    elif choice == "3":
        result = str(datetime.datetime.now())
        print(f"Date/Time: {result}")
        
    # If they choose Option 4: Exit the program
    elif choice == "4":
        print("Goodbye!")
        break
        
    # If they type anything else
    else:
        print("Invalid choice, try again.")
        continue  # Skip the saving part below and restart the loop

    # 4. Save whatever result they got into the output.txt file
    with open("output.txt", "a") as log_file:
        log_file.write(f"User: {name} | Result: {result}\n")
    print("Saved to output.txt!")