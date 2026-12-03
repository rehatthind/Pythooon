books = []

while True:
    user_input = input("\n Enter command (ADD, REMOVE, SEARCH, OR EXIT):").strip()

    command = user_input.split(" ",1)

    action = command[0].upper()

    if action == "EXIT":
        print("Exiting the program.")
        break
    elif action == "ADD" and len(command) ==2:
        book_details = command[1].split("," ,1)

        if len(book_details) == 2:
            title = book_details[0].strip()
            author  = book_details[1].strip()

            found =  False

            for book in books:
                if book['title'].lower() == title.lower() and book['author'].lower() == author.lower():
                    found = True
                    break
            if found:
                print("Book already exists.")

            else:
                new_book = {'title': title, 'author': author}
                books.append(new_book)
                print ("Book added successfully")

        else:
            print("Invalid book details. Please provide both title and author.")

    elif action == "REMOVE" and len(command) == 2:
        title = command[1].strip()
        found = False

        for book in books:
            if book ['title'].lower() == title.lower():
                books.remove(book)
                found= True
                print("Book removed successfully.")
                break
        if not found:
            print("Book not found.")

    elif action =="SEARCH" and len(command)==2:

        title = command[1].strip()
        found = False
        for book in books:
            if book ['title'].lower() == title.lower():
                print(f"Book found: {book['title']} by {book['author']}")
                found = True
                break
        if not found:
            print("Book not found.")

    else:
        print("Invalid command. Please try again.")

