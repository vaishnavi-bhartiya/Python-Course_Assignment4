

try:
    with open("Sample.txt","r+") as MyInfo:
        print("Reading file content:\n"+ MyInfo.read())
except FileNotFoundError:
     print("The file 'Sample.txt' was not found")




