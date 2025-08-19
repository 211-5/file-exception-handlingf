# Read from 'input.txt' and write a modified version to 'output.txt'

try:
    with open("input.txt", "r") as file:
        content = file.read()
    
    # Modify the content (e.g., uppercase all letters)
    modified_content = content.upper()

    with open("output.txt", "w") as file:
        file.write(modified_content)

    print("File has been modified and saved as 'output.txt'.")

except FileNotFoundError:
    print("The file 'input.txt' does not exist. Please create it and try again.")
