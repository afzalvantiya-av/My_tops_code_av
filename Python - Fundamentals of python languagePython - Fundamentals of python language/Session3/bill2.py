customername=input("Enter name :")
itemname=input("Enter item name :")
quantity=int(input("Enter quantity: "))
price=float(input("Enter price per unit: "))

#print("Customer Name : {} with Item name {} quantity {}".format(customername,itemname,quantity))

amount=quantity*price

gst=amount*5/100

finalamount=amount+gst

print("\t\"Afzal store\"")
print("Customer:\t" + customername)
print("Item:\t\t" + itemname)
print("Quantity:\t" + str(quantity))
print("Price per unit: Rs. " + str(price))
print("Item Amount: Rs.\t" + str(amount))
print("GST (5%): Rs.   \t" +str(gst))
print("Final Total amount: Rs.\t" + str(finalamount))