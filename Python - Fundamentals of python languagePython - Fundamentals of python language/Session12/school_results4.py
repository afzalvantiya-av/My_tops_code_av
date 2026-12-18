from functools import reduce

students={"Afzal" : (85, 78, 92, 88),"Agam" : (65, 70, 58, 72),"Hadi" : (45, 38, 52, 41),"jay" : (92, 95, 89, 97),"Rohan" : (30, 35, 48, 28)}

def get_total(marks):
    total=0

    for m in marks:
        total=total+m
    return total

totals=[]

for name in students:

    totals.append(get_total(students[name]))

print("All totals :",totals)

highet=reduce(lambda a,b : a if a > b else b,totals)

print("Highest total :",highet)

for name in students:

    if get_total(students[name]) == highet:

        print("Topper :",name)