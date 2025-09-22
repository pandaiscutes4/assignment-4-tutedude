# Program to write, append, and then read content from output.txt

# Step 1: Take user input and write it to output.txt (overwrites old content)
user_input = input("Enter some data: ")
with open("output.txt", "w") as file:
    file.write(user_input + "\n")

# Step 2: Append additional data to the same file
extra_data = input("Enter more data to append: ")
with open("output.txt", "a") as file:
    file.write(extra_data + "\n")

# Step 3: Read and display the final content of the file
print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    print(file.read())
