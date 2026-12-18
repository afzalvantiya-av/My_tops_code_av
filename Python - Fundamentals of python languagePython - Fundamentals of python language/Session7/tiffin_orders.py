total_tiffins=0

while True :
    name=input("Enter the customer name :")

    if name == "stop":
        break

    tiffins=int(input("Enter the total number of tiffins :"))

    total_tiffins=total_tiffins+tiffins
    
print("Total tiffins : ",total_tiffins)



        