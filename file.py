def read_and_write_file():
    # Ask the user for a filename
    filename = input("Enter the filename: ")

    try:
        # Attempt to open and read the file
        with open(filename, 'r') as file:
            content = file.read()
            print(f"File '{filename}' read successfully.")

        # Modify the content (for example, converting to uppercase)
        modified_content = content.upper()

        # Create a new filename by appending "_modified" to the original filename
        new_filename = f"{filename.split('.')[0]}_modified.txt"

        # Write the modified content to the new file
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
            print(f"Modified content written to '{new_filename}' successfully.")

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except PermissionError:
        print(f"Error: Permission denied to read or write file '{filename}'.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Call the function
read_and_write_file()

