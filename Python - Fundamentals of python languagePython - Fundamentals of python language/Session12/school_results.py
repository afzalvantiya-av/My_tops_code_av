students={"Afzal" : (85, 78, 92, 88),"Agam" : (65, 70, 58, 72),"Hadi" : (45, 38, 52, 41),"jay" : (92, 95, 89, 97),"Rohan" : (30, 35, 48, 28)}

def get_total(marks):
    total=0

    for m in marks:
        total=total+m
    return total

for name,marks in students.items():

    total=get_total(marks)

    print(name + ": " + str(total))
