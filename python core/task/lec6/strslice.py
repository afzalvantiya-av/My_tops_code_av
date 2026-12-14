for num in range (1, 101) :
    counter = 0
    for i in range (1, num + 1) :
        if num % i == 0 :
            counter = counter + 1

    if counter == 2 :
        print(num, end="",sep=" , ")
