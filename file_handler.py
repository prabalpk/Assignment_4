try:
    with open("sample.txt", "r") as file:

        print("Reading file content:")
        Line_1 = file.readline()
        Line_2 = file.readline()

        
        print (f"Line 1: {Line_1.strip()}")
        print (f"Line 2: {Line_2.strip()}")

except FileNotFoundError:
    print ("Error: The file 'sample.txt' was not found.")

