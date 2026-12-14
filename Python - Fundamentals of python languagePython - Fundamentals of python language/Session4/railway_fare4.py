distance=float(input("Enter journey distance :"))
travel_class=input("Enter Travel class :")
age=int(input("Enter age :"))

if travel_class=="SL":

    fare=distance*0.80

    if age>=60:
        concession=fare*40/100
    elif age<12:
        concession=fare*50/100
    else:
        concession=0

    finalfare=fare-concession
    print("Travel Class :Sleeper(SL)")
    print("Distance :",distance)
    print("Age :",age)
    print("Base Fare :",fare)
    print("Concession :",concession)
    print("Final Fare :",finalfare)

elif travel_class=="3A":
    fare=distance*2.10
    print("Travel Class :AC 3 Tier(3A)")
    print("Distance :",distance)
    print("Age :",age)
    print("Base Fare :",fare)

elif travel_class=="2A":
    fare=distance * 3.00
    print("Travel Class :AC 2 Tier(2A)")
    print("Distance :",distance)
    print("Age :",age)
    print("Total Fare: ",fare)

else:
    print("Invalid class")
    print("Please enter SL, 3A or 2A.")