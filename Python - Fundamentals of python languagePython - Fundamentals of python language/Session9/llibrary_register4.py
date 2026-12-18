shelf=["Python","HTML","CSS","Java","C Programming","Web Development","Data Science","Ai"]

while True:
    print("=====LIBRARY MENU=====")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Add book")
    print("4. Exit")
    print("5. Remove last title")
    print("6. Sort Shelf")

    choice=input("Enter your choice: ")

    if choice == "1":

        print("Books available on shelf:")

        for book in shelf:
            print(book)

    elif choice == "2":

        title=input("Enter book name: ")

        if title in shelf:

            shelf.remove(title)
            print(title,"book issued")

        else:
            print("Book is not available.")


    elif choice == "3":
        title = input("Enter new book title: ")
        position = int(input("Enter position (0 for top, other for end): "))

        if position == 0:

            shelf.insert(0, title)
            print("Book added at the top!")

        else:
            shelf.append(title)
            print("Book added at the end!")

        print("\nUpdated shelf:")
        for book in shelf:
            print(book)

    elif choice == "4":

        print("Thank you for visiting the library!")
        break

    elif choice == "5":

        if len(shelf) > 0 :
           
           removed = shelf.pop()
           print("Removed Book : ", removed)

        else :
           print("Shelf is empty")


    elif choice == "6":
        print("Books from Z to A : ")
        print(sorted(shelf, reverse=True))

        shelf.sort()

        print("Books from A to Z : ")
        print(shelf)

    else:
        print("Invalid choice")