import json
import sys

# Check if the correct number of command-line arguments is provided
if len(sys.argv) != 4:
    print("Usage: python add_users.py <file.json> <username> <tenant>")
    sys.exit(1)

# Load the existing data from the JSON file
try:
    file = open(sys.argv[1], "r+")
except FileNotFoundError:
    print(f"File '{sys.argv[1]}' not found.")
    sys.exit(1)
else:
    with file:
        data = json.load(file)

        # Check if name already exists in the "users" list
        if exists := any(user["name"].lower() == sys.argv[2].lower() for user in data["users"]):
            print(f"User '{sys.argv[2].lower()}' already exists.")
            sys.exit(1)

        # Add a new user to the "users" list
        data["users"].append({
            "name": sys.argv[2],
            "tenant": sys.argv[3],
        })

        # Move the file pointer to the beginning of the file
        file.seek(0)

        # Save the updated data back to the JSON file
        json.dump(data, file, indent=4)

        # Print a success message
        print(f"User '{sys.argv[2]}' added successfully.")
