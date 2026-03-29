import os

def save_blocker():
    blocker = input("Enter your Daily Blocker: ")
    if os.path.exists("database.txt"):
        with open("database.txt", "a") as file:
            file.write(blocker + "\n")
    print("Blocker saved.\n")

def fetch_blockers():
    if os.path.exists("database.txt"):
        with open("database.txt", "r") as file:
            lines = file.readlines()

            if len(lines) == 0:
                print("No blockers saved yet.\n")
            else:
                print("Saved Blockers:")
                for line in lines:
                    print("- " + line.strip())
                print()
    else:
        print("File does not exist yet.\n")

def overwrite_file():
    if os.path.exists("database.txt"):
        print("WARNING: This will erase all previous blockers.")
        confirm = input("Type YES to continue: ")

        if confirm == "YES":
            new_text = input("Enter new blocker: ")
            with open("database.txt", "w") as file:
                file.write(new_text + "\n")
            print("File overwritten.\n")
        else:
            print("Operation cancelled.\n")
    else:
        print("File does not exist. Creating new file.")
        new_text = input("Enter blocker: ")
        with open("database.txt", "w") as file:
            file.write(new_text + "\n")
        print("File created.\n")

while True:
    print("\nTeam Daily Status")
    print("1. Save Blocker")
    print("2. Fetch Blockers")
    print("3. Overwrite File")
    print("4. Exit")

    option = input("Choose: ")

    if option == "1":
        save_blocker()
    elif option == "2":
        fetch_blockers()
    elif option == "3":
        overwrite_file()
    elif option == "4":
        print("Thanks for use the Daily blocker saver tool")
        break
    else:
        print("Invalid option.\n")
        
# STEP 5: ENGLISH PRACTICE

# Protocol Selection (3C Rule: Clear, Concise, Courteous)
# 1. I would use Slack to report a file error because it is the fastest way to communicate an immediate 
# blocker with the team.
# 2. I would use email if the issue needs a formal explanation and documentation for future reference.
# 3. I would use Jira if the file problem is part of a task or bug that needs to be tracked until it is resolved.

# Vocabulary Integration
# This script is used to fetch the user's Daily Blocker, save it in a text file for persistence, 
# and communicate the saved information through the terminal. It can also overwrite the file if the user 
# confirms the action. The program checks if the file exists before
# reading it, which helps prevent errors and keeps the logic organized.

# REFLECTIONS
# This task helps me to understand more about saving informaation using py and txt files
# This script allows the user to obtain and save a Daily Blocker to a text file.
# It uses append mode to maintain persistence and avoid losing previous data.
# It can also overwrite the file only after displaying a warning and requesting confirmation.
# Finally, the program helps communicate the saved blockers by displaying them in the terminal after reading the file.