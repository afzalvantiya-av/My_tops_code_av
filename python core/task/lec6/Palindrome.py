num=int(input("Enter the number :"))
copy=num
sum=0

while num > 0:
    r=num%10
    sum= (sum*10) + r
    num=int(num/10)
    print(r,"\t",sum,"\t",num)

if copy == sum:
    print("num is palindrome",sum)
else:
    print("num is not palindrome",sum)