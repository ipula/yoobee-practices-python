from Book import Book # import book class

class BookController :
    # initialize the book controller
    def __init__(self):
        self.books = []
        self.count = 0

    # store book details in to a list
    def store(self, bookDetails):
        self.books.append(bookDetails)
        print(f"{self.count+1}. Book title is : {self.books[self.count]['title']}, author is : {self.books[self.count]['author']} \n")
        self.count+=1

    # search book by title
    def search_book(self, title):
        for book in self.books :
            if book['title'] == title :
                return f"Book found: {book['title']} by {book['author']}\n"
            else :
                return "SEARCH Book not found\n"

    # remove book by title
    def remove_book(self,title) :
        for index,book in enumerate(self.books) :
            if book['title'] == title :
                self.books.pop(index)
                self.count-=1
                return f"Book removed from the list {title}\n"
            else :
                return "REMOVE Book not found\n"
            
    # show book list
    def show(self):
        for index, book in enumerate(self.books):
            print(f"{index+1}. Book title is : {book['title']}, author is : {book['author']} \n")

            
# get user inputs as : "ADD test01,Test Author","SEARCH test01","REMOVE test01"
user_input = input("Enter book details : ")

# create list commands ex:['ADD title,author','SEARCH title]
input_commands = user_input.strip('"').split('","') 

# initiate book controller
book_controller = BookController() 

# loop through the actions and create, search and remove books
for command in input_commands :
    # create ADD command
    if command.startswith('ADD'):
        add_command = command.removeprefix('ADD').strip().split(",") # create title and author list ex: [tile,author] 
        if len(add_command) == 2 :
            book = Book(add_command[0],add_command[1])
            book_controller.store(book.create_book()) # calling create_book
        else :
            print("title or author not received, create book faild\n")
            exit()

    # create SEARCH command       
    elif command.startswith('SEARCH'):
        search_command = command.removeprefix('SEARCH').strip() # create title list ex: [title]
        if len(search_command) > 0 :
            print(book_controller.search_book(search_command)) # calling search_book
        else :
            print("search title not received, search book faild\n")
            exit()

    #  create REMOVE command
    elif command.startswith('REMOVE'):
        remove_command = command.removeprefix('REMOVE').strip() # create title list ex: [title]
        if len(remove_command) > 0 :
            print(book_controller.remove_book(remove_command)) # calling remove_book
            book_controller.show() # show books after removing a book
        else :
            print("Remove title not received, remove book faild \n")
            exit()

    else :
        print("Unknown command received,\n")
        exit()

