name = int(input("Enter the name : "))
copy = name 
sum = 0

while name > 0 :
    r = name % 10
    sum = sum + (r*r*r)
    name = name // 10

if sum == copy :
    print("armstrong")
else :
    print("not armstrong")
