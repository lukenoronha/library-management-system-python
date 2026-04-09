from tabulate import tabulate


class Book:
    id_counter = 1

    def __init__(self, title, author, genre):
        self.id = Book.id_counter
        Book.id_counter += 1
        self.title = title
        self.author = author
        self.genre = genre
        self.is_issued = False
        self.issued_to = None

    def issue_book(self, member_id):
        if not self.is_issued:
            self.is_issued = True
            self.issued_to = member_id
            return f"Book '{self.title}' issued to Member ID {member_id}."
        return f"Book '{self.title}' is already issued."

    def return_book(self):
        if self.is_issued:
            self.is_issued = False
            member_id = self.issued_to
            self.issued_to = None
            return f"Book '{self.title}' returned by Member ID {member_id}."
        return f"Book '{self.title}' was not issued."

    def to_row(self):
        return [self.id, self.title, self.author, self.genre, "Yes" if self.is_issued else "No", self.issued_to or "-"]


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name


class Library:
    def __init__(self):
        self.books = []
        self.members = {}

    def add_books(self, book_list):
        for title, author, genre in book_list:
            self.books.append(Book(title, author, genre))

    def add_member(self, member_id, name):
        if member_id in self.members:
            return f"Member ID {member_id} already exists."
        self.members[member_id] = Member(member_id, name)
        return f"Member '{name}' added with ID {member_id}."

    def show_all_books(self):
        if not self.books:
            return "No books available in the library."
        headers = ["ID", "Title", "Author", "Genre", "Issued", "Issued To"]
        table = [book.to_row() for book in self.books]
        return tabulate(table, headers=headers, tablefmt="grid")

    def show_members(self):
        if not self.members:
            return "No members registered."
        headers = ["Member ID", "Name"]
        table = [[m.member_id, m.name] for m in self.members.values()]
        return tabulate(table, headers=headers, tablefmt="grid")

    def find_book_by_id(self, book_id):
        return next((book for book in self.books if book.id == book_id), None)


def main():
    library = Library()

    while True:
        print("\n" + "=" * 40)
        print("Library Management System".center(40))
        print("=" * 40)
        print("1. Add Books")
        print("2. Add Member")
        print("3. Show All Books")
        print("4. Show Members")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Exit")
        print("=" * 40)

        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                n = int(input("How many books to add? "))
                books = []
                for _ in range(n):
                    title = input("Title: ")
                    author = input("Author: ")
                    genre = input("Genre: ")
                    books.append((title, author, genre))
                library.add_books(books)
                print(f"{n} books added.")
            except ValueError:
                print("Invalid input. Please enter valid values.")
        elif choice == "2":
            member_id = int(input("Enter Member ID: "))
            name = input("Enter Member Name: ")
            print(library.add_member(member_id, name))
        elif choice == "3":
            print(library.show_all_books())
        elif choice == "4":
            print(library.show_members())
        elif choice == "5":
            try:
                book_id = int(input("Enter Book ID to issue: "))
                member_id = int(input("Enter Member ID: "))
                if member_id not in library.members:
                    print("Member not found.")
                else:
                    book = library.find_book_by_id(book_id)
                    if book:
                        print(book.issue_book(member_id))
                    else:
                        print("Book not found.")
            except ValueError:
                print("Invalid input.")
        elif choice == "6":
            try:
                book_id = int(input("Enter Book ID to return: "))
                book = library.find_book_by_id(book_id)
                if book:
                    print(book.return_book())
                else:
                    print("Book not found.")
            except ValueError:
                print("Invalid input.")
        elif choice == "7":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
