password = "Tops@2026"

print(len(password))
print(password[0])
print(password[-1])
print(password[::-1])

digits=0
uppercase=0
lowercase=0
special=0

for char in password:

    if char.isdigit():
        digits=digits+1

    elif char.isupper():
        uppercase=uppercase+1

    elif char.islower():
        lowercase=lowercase+1

    else:
        special=special+1

print("Digits:",digits)
print("Uppercase letters:",uppercase)
print("Lowercase letters:",lowercase)
print("Special characters:",special)