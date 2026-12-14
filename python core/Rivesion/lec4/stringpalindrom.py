name=input("Enter name :")
name_reversed = name[::-1]

for char in name :
    if name.lower() == name_reversed.lower() :
        print("This num is palindrom.")
        break
else :
    print("This num is not palindrom.")
