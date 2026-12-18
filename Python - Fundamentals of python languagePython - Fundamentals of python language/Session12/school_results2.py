students={"Afzal" : (85, 78, 92, 88),"Agam" : (65, 70, 58, 72),"Hadi" : (45, 38, 52, 41),"jay" : (92, 95, 89, 97),"Rohan" : (30, 35, 48, 28)}

def get_total(marks):
    total=0

    for m in marks:
        total=total+m
    return total

def get_grade(percentage):
    if percentage >= 75:
        return "A"
    
    elif percentage >= 60:
        return "B"
    
    elif percentage >= 40:
        return "C"
    
    else:
        return "F"

def get_result(marks):
    total = get_total(marks)
    percentage = (total / 400) * 100
    grade = get_grade(percentage)

    return total, percentage, grade

print("SCHOOL RESULT: ")
for name, marks in students.items():
    total, percentage, grade = get_result(marks)

    print(name, ": Total =", total,
          "| Percentage =", round(percentage, 2), "%",
          "| Grade =", grade)
