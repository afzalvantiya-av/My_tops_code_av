customername=input("Enter name :")
itemname=input("Enter item name :")
quantity=int(input("Enter quantity: "))
price=float(input("Enter price per unit: "))

#print("Customer Name : {} with Item name {} quantity {}".format(customername,itemname,quantity))

amount=quantity*price

gst=amount*5/100

finalamount=amount+gst

print("Customer: " + customername)
print("Item: " + itemname)
print("Quantity: " + str(quantity))
print("Price per unit: Rs. " + str(price))
print("Item Amount: Rs. " + str(amount))
print("GST (5%): Rs. " +str(gst))
print("Final Total amount: Rs. " + str(finalamount))