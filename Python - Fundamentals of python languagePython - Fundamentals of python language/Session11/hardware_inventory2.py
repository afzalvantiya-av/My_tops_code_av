stock={"Hammer" : 25,"Screwdriver" : 8,"Pilers" : 40,"Wrench" : 6,"Nails" : 80,"Paint Brush" : 15}

prices={"Hammer" : 250,"Screwdriver" : 120,"Pilers" : 180,"Wrench" : 300,"Nails" : 90,"Paint Brush" : 60}

print("Current stock:")

for item, units in stock.items():

    print(item,"\t",units)

while True :

    print("1. Sale")
    print("2. Exit")

    choice=int(input("Enter Your choice : "))

    if choice == 1:

        item=input("Enter your item : ")

        quantity=int(input("Enter the quantity : "))

        if item in stock:

            if stock[item]>=quantity:

                stock[item]=stock[item]-quantity

                bill=quantity * prices[item]

                print("Sold",quantity,item,"-Bill: Rs.",bill)

            else :
                print("Not enough stock.")

        else :
            print("Invalid Choice.")