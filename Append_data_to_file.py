data_1 = input("Enter text to write to the file: ")

with open("output.txt", "w") as file:
    file.write(data_1 + "\n")
print("Data successfully written to 'output.txt'.\n")

data_2 = input("Enter additional text to append to the file: ")
with open("output.txt", "a") as file:
    file.write(data_2 + "\n")
    print("Data successfully appended.\n")

with open("output.txt", "r") as file:
    print("Final content of output.txt:")
    content = file.read()
    print(content)
