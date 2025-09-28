import tkinter as tk
from tkinter import messagebox, simpledialog

# --- Sample Users and Book Library Data ---
users = {"admin": "password123", "disha": "disha24"}
library = []

# --- Functions ---

def login():
    username = username_entry.get()
    password = password_entry.get()
    if username in users and users[username] == password:
        login_window.destroy()
        open_library_window()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

def open_library_window():
    def add_book():
        title = simpledialog.askstring("Add Book", "Enter book title:")
        author = simpledialog.askstring("Add Book", "Enter author name:")
        if title and author:
            library.append({'title': title, 'author': author})
            messagebox.showinfo("Success", f"Book '{title}' added.")
        else:
            messagebox.showwarning("Invalid Input", "Both fields are required!")

    def display_books():
        if not library:
            messagebox.showinfo("Library Empty", "No books to display.")
            return
        display_text = "\n".join([f"{i+1}. {book['title']} by {book['author']}" for i, book in enumerate(library)])
        messagebox.showinfo("Book List", display_text)

    def search_book():
        query = simpledialog.askstring("Search Book", "Enter book title or author:")
        results = [book for book in library if query.lower() in book['title'].lower() or query.lower() in book['author'].lower()]
        if results:
            found_text = "\n".join([f"{book['title']} by {book['author']}" for book in results])
            messagebox.showinfo("Search Results", found_text)
        else:
            messagebox.showwarning("Not Found", "No matching books found.")

    def delete_book():
        title = simpledialog.askstring("Delete Book", "Enter exact book title to delete:")
        for book in library:
            if book['title'].lower() == title.lower():
                library.remove(book)
                messagebox.showinfo("Deleted", f"Book '{title}' deleted.")
                return
        messagebox.showwarning("Not Found", f"No book found with title '{title}'.")

    # Library GUI
    lib_win = tk.Tk()
    lib_win.title("Library System")

    tk.Label(lib_win, text="Welcome to the Book Library!", font=("Arial", 16)).pack(pady=10)

    tk.Button(lib_win, text="Add Book", width=20, command=add_book).pack(pady=5)
    tk.Button(lib_win, text="Display All Books", width=20, command=display_books).pack(pady=5)
    tk.Button(lib_win, text="Search Book", width=20, command=search_book).pack(pady=5)
    tk.Button(lib_win, text="Delete Book", width=20, command=delete_book).pack(pady=5)
    tk.Button(lib_win, text="Exit", width=20, command=lib_win.destroy).pack(pady=10)

    lib_win.mainloop()

# --- Login GUI ---
login_window = tk.Tk()
login_window.title("Login Page")

tk.Label(login_window, text="Username:").grid(row=0, column=0, padx=10, pady=10)
username_entry = tk.Entry(login_window)
username_entry.grid(row=0, column=1)

tk.Label(login_window, text="Password:").grid(row=1, column=0, padx=10, pady=10)
password_entry = tk.Entry(login_window, show="*")
password_entry.grid(row=1, column=1)

tk.Button(login_window, text="Login", command=login).grid(row=2, column=0, columnspan=2, pady=10)

login_window.mainloop()
