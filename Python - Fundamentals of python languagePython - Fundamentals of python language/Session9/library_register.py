shelf=["Python","HTML","CSS","Java","C Programming","Web Development","Data Science","Ai"]

while True:
    print("=====LIBRARY MENU=====")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Exit")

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

        print("Thank you for visiting the library!")
        break

    else:
        print("Invalid choice")