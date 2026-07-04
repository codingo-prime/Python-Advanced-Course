# 1. NoteBook with menu

# while True:
#     print("\n" + "="*30)
#     print(" My NoteBook")
#     print("="*30)
#     print("1. Write a new note")
#     print("2. View all notes")
#     print("3. Delete all notes")
#     print("4. Exit")
#     choice = input("\nChoose (1-4): ")
    
#     if choice == "1":
#         note = input("What's your note? ")
#         with open("notes.txt", "a", encoding="utf-8") as f:
#             f.write(note + "\n")
#         print("Note saved!")
    
#     elif choice == "2":
#         try:
#             with open("notes.txt", "r", encoding="utf-8") as f:
#                 print("\nYour notes:")
#                 print("-" * 40) 
#                 for i, line in enumerate(f, 1):
#                     print(f"{i:2}. {line.strip()}")
#                 print("-" * 40) 
#         except FileNotFoundError:
#             print("You haven't written any notes yet!")
    
#     elif choice == "3":
#         with open("notes.txt", "w", encoding="utf-8") as f:
#             pass
#         print("All notes deleted!")
    
#     elif choice == "4":
#         print("Goodbye! Take cate of yourself")
#         break

#     else:
#         print("Please only enter 1 to 4!")
                






# 2. Library management

import json

def load_books():
    try:
        with open("my_library.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_books(books):
    try:
        with open("my_library.json", "w", encoding="utf-8") as f:
            json.dump(books, f, ensure_ascii=False, indent=4)
        print("Library saved!")
    except Exception as e:
        print(f"An error occurred while saving the library: {e}")
        
def add_book(books, next_id):
    print('\n--- Add book ---')
    title = input("Book title: ")
    author = input("Author: ")
    year = input("Publishing year (optional): ") or "Unknown"
    
    books.append({
        "id": next_id,
        "title": title,
        "author": author,
        "year": year
    })
    print("Book added successfully!")
    return next_id + 1

def show_books(books):
    if not books:
        print("You haven't added any books yes!")
    else:
        print(f"\nNumber of books: {len(books)}")
        print("-" * 60)
        for b in books:
            print(f"[{b['id']}] {b['title']} - {b['author']} ({b['year']})")
        print("-" * 60)

def search_by_author(books):
    author = input("Enter the author's name: ")
    found = [b for b in books if author.lower() in b['author'].lower()]
    if found:
        print(f"\nBooks of {author}: ")
        for b in found:
            print(f"• {b['title']} ({b['year']})")
    else:
        print("No books found by this author!")

def delete_book(books):
    if not books:
        print("No books to remove!")
        return
    try:
        book_id = int(input("Enter the book ID: "))
        for i, b in enumerate(books):
            if b['id'] == book_id:
                removed = books.pop(i)
                print(f"Book «{removed['title']}» removed!")
                return
        print("No book found this ID!")
    except ValueError:
        print("Please enter a valid number!")
    

books = load_books()
next_id = max([b["id"] for b in books], default=0) + 1
print("Welcome to my personal library!")

while True:
    print("\n" + "="*40)
    print(" Library menu ")
    print("="*40)
    print("1. Add new book")
    print("2. Show all books")
    print("3. Search by author")
    print("4. Delete book")
    print("5. Save and exit")
    
    choice = input("\nWhat is your choice? ")
    
    if choice == "1":
        next_id = add_book(books, next_id)
    elif choice == "2":
        show_books(books)
    elif choice == "3":
        search_by_author(books)
    elif choice == "4":
        delete_book(books)
    elif choice == "5":
        save_books(books)
        print("Everything saved! Bye")
        break
    else:
        print("Just enter a number between 1 to 5!")