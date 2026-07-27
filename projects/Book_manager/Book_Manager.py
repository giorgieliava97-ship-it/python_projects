# Book Manager


import json
import os

class Book:
    def __init__(self, title: str, author: str, year: int):
        self.title = title
        self.author = author
        self.year = year

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "year" : self.year
        }

    def __str__(self):
        return f"Title: '{self.title}' | Author: {self.author} | Year: {self.year}"
    

class BookManager:
    def __init__(self, filename="books.json"):
        self.filename = filename
        self.books = []
        self.load_from_file()

    def load_from_file(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)

                    self.books = [
                        Book(item["title"], item["author"], item["year"]) for item in data
                    ]
            except json.JSONDecodeError:
                print("File is empty or corrupt. Creating new list...")
                self.books = []

    def save_to_file(self):
        data = [book.to_dict() for book in self.books]

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def add_book(self, title: str, author: str, year: int):
        new_book = Book(title, author, year)
        self.books.append(new_book)

    def get_all_books(self):
        return self.books

    def search_by_title(self, title: str):
        found_book = [book for book in self.books if title.lower() in book.title.lower()]
       
        return found_book

def main():
    manager = BookManager()

    while True:
        print("\n---Book Management Menu---")
        print("1. Add a book")
        print("2. View all books")
        print("3. Search book by the title")

        choice = input('Choose desired action (1-3): ').strip()

        if choice == "1":
            while True:
                title = input('Please enter book title: ').strip()
                if not title:
                    print("Error: Title shouldn't be empty")
                    continue

                author = input('Please enter book author: ').strip()
                if not author:
                    print("Error: Author shouldn't be empty")
                    continue

                year_input = input("Please enter book publishment year: ").strip()
                if not year_input or not year_input.isdigit():
                    print("Error: Year must be a non-empty number!")
                    continue
                year = int(year_input)

                manager.add_book(title, author, year)
                manager.save_to_file()
                print("Book added successfully!")
                break
        elif choice == "2":
           
            books = manager.get_all_books()
            if not books:
                print("\n List is empty. Books haven't been added yet.")
            else:
                print("\n--- The list of Books ---")
                for index, book in enumerate(books, start=1):
                    print(f"{index}. {book}")

        elif choice == "3":
            search_title = input("Please enter title(or part of it) to search: ").strip()
            if not search_title:
                print("Error: your input is empty!")
                continue

            result = manager.search_by_title(search_title)
            if not result:
                print(f"{search_title} not found!")
            else:
                for book in result:
                    print(book)

        else:
            print("Wrong choice. Please choose number 1-3.")


if __name__ == "__main__":
    main()

