password=input("Enter your password :")

print(password[:2]+"*" * (len(password) - 4)+password[-2:])