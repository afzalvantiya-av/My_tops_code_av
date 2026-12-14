num=int(input("Enter the number :"))
copy=num
sum=0

while num > 0:
    r=num%10
    sum= sum+ (r*r*r)
    num=int(num/10)

if copy == sum:
    print("num is armstrong",sum)
else:
    print("num is not armstrong",sum)