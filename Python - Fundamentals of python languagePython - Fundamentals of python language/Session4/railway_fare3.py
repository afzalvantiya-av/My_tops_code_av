distance=float(input("Enter journey distance :"))
travel_class=input("Enter Travel class :")
age=int(input("Enter age :"))

if distance <=0:
    print("Invalid inout")
elif distance >3000:
    print("Invalid inout not more then 3000km")
elif age<1 or age>120:
    print("Invalid age.")

elif travel_class=="SL":
    fare=distance*0.80
    print("Travel Class :Sleeper(SL)")
    print("Total Fare: ",fare)

elif travel_class=="3A":
    fare=distance*2.10
    print("Travel Class :AC 3 Tier(3A)")
    print("Total Fare: ",fare)

elif travel_class=="2A":
    fare=distance * 3.00
    print("Travel Class :AC 2 Tier(2A)")
    print("Total Fare: ",fare)

else:
    print("Invalid class")
    print("Please enter SL, 3A or 2A.")