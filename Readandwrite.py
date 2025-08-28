filename = input("Enter the filename to read: ")

try:
    with open(filename, 'r') as infile:
        content = infile.read()
        # Example modification: convert text to uppercase
        modified_content = content.upper()
        
        # Write to a new file
        with open('modified_' + filename, 'w') as outfile:
            outfile.write(modified_content)
        print("Modified content successfully written to: modified_" + filename)
except FileNotFoundError:
    print("File not found error: The specified file does not exist.")
except PermissionError:
    print("Permission error: You do not have permission to read the file.")
except Exception as e:
    print(f"Unexpected error occurred: {e}")
# This script reads a text file, modifies its content, and writes the modified content to a new file.