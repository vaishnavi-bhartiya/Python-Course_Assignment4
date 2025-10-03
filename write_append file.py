a= input("Enter text to write to the file: ")
with open("output.txt","r+") as MyInfo:
    writing= MyInfo.write(a + "\n")
print("Data successfully written to output.txt.")

b = input("\nEnter additional text to append: ")
with open("output.txt","a") as MyInfo:
    appending= MyInfo.write(b + "\n")
print("Data successfully appended")

with open("output.txt","r+") as MyInfo:
    print(f"\nFinal content of output.txt:\n" + MyInfo.read())

