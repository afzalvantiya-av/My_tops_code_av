dishes = ["Veg Sandwich","Masala Dosa","Pav Bhaji","Chole Bhature","Paneer Pizza","Veg Burger","French Fries","Cold Coffee"]

prices = [40,80,90,110,120,70,50,35]

count=0
total=0
costly_count=0

for dish in dishes:
    count=count+1
    print(str(count)+". "+dish)

for price in prices:
    total=total+price

    if price > 60:
        costly_count=costly_count+1

print("Total price of all dishes :",total)
print("Dishes price more than Rs.60 :",costly_count)
print("Weekly Canteen Offers :")

discount=10

for day in range(1,7):
    print("Day"+str(day)+" :"+str(discount)+"Rs "+"off")
    discount=discount+5

board_name="Welcome To Our College Canteen"

vowel_count=0
space_count=0

for letter in board_name:

    if letter in "aeiouAEIOU":
        vowel_count=vowel_count+1

    if letter == " ":
        space_count=space_count+1

print()
print("Board Name :",board_name)
print("Total vowels :",vowel_count)
print("Total spaces :",space_count)