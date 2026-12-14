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
print("Final Total amount: Rs.\t",int(finalamount))

"""
Enter name :afzal
Enter item name :rice
Enter quantity: 4
Enter price per unit: 45.50
        "Afzal store"
Customer:       afzal
Item:           rice
Quantity:       4
Price per unit: Rs. 45.5
Item Amount: Rs.        182.0
GST (5%): Rs.           9.1
Final Total amount: Rs. 191.1"""

"""
Enter name :afzal
Enter item name :rice
Enter quantity: 2
Enter price per unit: 150
        "Afzal store"
Customer:       afzal
Item:           rice
Quantity:       2
Price per unit: Rs. 150.0
Item Amount: Rs.        300.0
GST (5%): Rs.           15.0
Final Total amount: Rs. 315.0"""