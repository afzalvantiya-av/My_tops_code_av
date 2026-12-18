volunteer_code ="FEST26"

attempt=0

unlocked=False

while attempt < 3 and unlocked == False :

    volunteer_code=input("Enter the volunteer code :")

    attempt=attempt+1

    if volunteer_code == "FEST26" :
        unlocked = True

if unlocked == True :
    print("Gate Unlocked.")
else :
    print("Gate locked.")