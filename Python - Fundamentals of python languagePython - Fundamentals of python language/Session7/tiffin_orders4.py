total_tiffins=0

total_bill=0

while True :

    name=input("Enter the customer name : ")

    if name == "stop" :
        break

    tiffins=int(input("Enter the total number of tiffins : "))

    plan_number=int(input("Enter the plan number (1,2 or 3): "))

    if plan_number == 1 :
        price=60

    elif plan_number == 2 :
        price=70

    elif plan_number == 3 :
        price=90

    else :
        print("Enter the valid plan number. ")
        continue

    if tiffins >= 10 :
        pass # bulk discount to be added later
    
    bill=tiffins * price

    total_tiffins=total_tiffins+tiffins

    total_bill=total_bill+bill

    if total_tiffins >= 20 :

        print("Kitchen full.")

        break

    print("Customer name : ",name)
    print("Order bill : ",bill)

print("Total tiffins : ",total_tiffins)
print("Total Bill : ",total_bill)