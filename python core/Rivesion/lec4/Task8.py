'''for i in range(5):
    print(11**i)

for i in range (5) :
    print(" " * (5-i),end="")
    print(11 ** i)''' 

c =1
for i in range (1,6) :
    for j in range (1, i+1) :
        print(c, end="")
        c = c+1
    print()