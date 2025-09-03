import pyodbc
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime

def open_main_menu():
    main_menu = Tk()
    main_menu.geometry('500x500')
    main_menu.title("Main Menu")
    main_menu.title("Login and Registration Form")

    Reg_Title = Label(main_menu, text="Welcome to the System", width=20, font=("bold", 20))
    Reg_Title.place(x=90, y=50)
    Button(main_menu, text='Admin Page', width=20, bg='brown', fg='white', command=loginPage).place(x=100, y=120)
    Button(main_menu, text='Library Form', width=20, bg='brown', fg='white', command=open_library_form).place(x=300, y=120)

    main_menu.mainloop()

def loginPage():
    login_window = Tk()
    login_window.geometry('500x200')
    login_window.title("Login Form")

    Reg_Title = Label(login_window, text="Login form", width=20, font=("bold", 20))
    Reg_Title.place(x=90, y=10)

    # Username and password fields
    label_username = Label(login_window, text="Username:", width=20, font=("bold", 10))
    label_password = Label(login_window, text="Password:", width=20, font=("bold", 10))

    entry_username = Entry(login_window)
    entry_password = Entry(login_window, show="*")

    label_username.place(x=20, y=50)
    label_password.place(x=20, y=80)

    entry_username.place(x=200, y=50)
    entry_password.place(x=200, y=80)

    # Button to trigger login validation
    Button(login_window, text='Login', width=15, bg='brown', fg='white', command=lambda: login_validation(entry_username.get(), entry_password.get(), login_window)).place(x=260, y=120)

def login_validation(username, password, login_window):
    # Your login validation logic here.
    # For simplicity, I'm checking if the username is "admin" and the password is "password".
    if username == "admin" and password == "password":
        messagebox.showinfo("Login Successful", "Welcome, Admin!")
        login_window.destroy()  # Close the login window
        open_admission_form()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

def open_admission_form():
    admission_form_window = Tk()
    admission_form_window.geometry('500x500')
    admission_form_window.title("Admission Form")

    Label(admission_form_window, text="Student ID:").place(x=50, y=50)
    id_entry = Entry(admission_form_window)
    id_entry.place(x=200, y=50)

    Label(admission_form_window, text="Admission Date:").place(x=50, y=100)
    admission_date_entry = Entry(admission_form_window)
    admission_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
    admission_date_entry.config(state='readonly')
    admission_date_entry.place(x=200, y=100)

    Label(admission_form_window, text="Student Name:").place(x=50, y=150)
    name_entry = Entry(admission_form_window)
    name_entry.place(x=200, y=150)

    Label(admission_form_window, text="Father Name:").place(x=50, y=200)
    father_entry = Entry(admission_form_window)
    father_entry.place(x=200, y=200)

    Label(admission_form_window, text="Address:").place(x=50, y=250)
    address_entry = Entry(admission_form_window)
    address_entry.place(x=200, y=250)

    Label(admission_form_window, text="Mobile No.:").place(x=50, y=300)
    mobile_entry = Entry(admission_form_window)
    mobile_entry.place(x=200, y=300)

    Label(admission_form_window, text="Gender:").place(x=50, y=350)
    gender_var = StringVar()
    gender_var.set("Male")
    Radiobutton(admission_form_window, text="Male", variable=gender_var, value="Male").place(x=200, y=350)
    Radiobutton(admission_form_window, text="Female", variable=gender_var, value="Female").place(x=280, y=350)

    Button(admission_form_window, text='Submit', width=15, bg='brown', fg='white', command=lambda: submit_data(id_entry.get(), admission_date_entry.get(), name_entry.get(), father_entry.get(), address_entry.get(), mobile_entry.get(), gender_var.get())).place(x=100, y=400)

    admission_form_window.mainloop()

def submit_data(stu_id, admission_date, stu_name, father_name, address, mobile_no, gender):
    # Check if any field is empty
    if not (stu_id and admission_date and stu_name and father_name and address and mobile_no and gender):
        messagebox.showerror("Error", "All details are compulsory. Please fill in all fields.")
        return

    # Check mobile number length
    if len(mobile_no) <10:
        messagebox.showerror("Error", "Mobile number must be greater than 10 digits.")
        return

    try:
        # Connect to the database
        connection = pyodbc.connect('Driver={SQL Server};'
                                    'Server=RAVINDER2023\\SQLEXPRESS01;'
                                    'Database=dev1;'
                                    'Trusted_connection=yes;')

        cursor = connection.cursor()

        # Execute SQL query to insert data into the AdmissionTable
        sql = "INSERT INTO veracdb.AddmissionTable (Stu_id, Admission_Date, Stu_Name, Father_Name, Address1, MobileNo, Gender) VALUES (?, ?, ?, ?, ?, ?, ?)"
        cursor.execute(sql, (stu_id, admission_date, stu_name, father_name, address, mobile_no, gender))

        # Commit the transaction
        connection.commit()

        # Show success message
        messagebox.showinfo("Success", "Data Inserted Successfully...")
    except pyodbc.IntegrityError as e:
        connection.rollback()
        messagebox.showerror("ID Already Exists",
                             "Sorry, you cannot insert this ID because it already exists in the table.")
    except Exception as e:
        connection.rollback()
        messagebox.showerror("Error", f"Error: {e}")
    finally:
        connection.close()

def open_library_form():
    library_form_window = Tk()
    library_form_window.geometry('500x500')
    library_form_window.title("Library Form")

    Label(library_form_window, text="Student ID:").place(x=50, y=50)
    stu_id_entry = Entry(library_form_window)
    stu_id_entry.place(x=200, y=50)

    Label(library_form_window, text="Library ID:").place(x=50, y=100)
    lib_id_entry = Entry(library_form_window)
    lib_id_entry.place(x=200, y=100)

    Label(library_form_window, text="Load Date:").place(x=50, y=150)
    book_date_entry = Entry(library_form_window)
    book_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
    book_date_entry.config(state='readonly')
    book_date_entry.place(x=200, y=150)

    Label(library_form_window, text="Book Name:").place(x=50, y=200)

    options = ["Python", "DBMS", "Java", "HTML", "CSS", "SE"]
    selected_book = StringVar(value=options[0])  # Set a default value
    dropdown = ttk.Combobox(library_form_window, textvariable=selected_book, values=options)
    dropdown.place(x=200, y=200)

    Button(library_form_window, text='Submit', width=15, bg='brown', fg='white', command=lambda: submit_library_data(stu_id_entry.get(), lib_id_entry.get(), book_date_entry.get(), selected_book.get())).place(x=100, y=250)

    library_form_window.mainloop()

def submit_library_data(Lstu_id, Lib_id, BookDate, BookName):
    # Check if any field is empty
    if not (Lstu_id and Lib_id and BookDate and BookName):
        messagebox.showerror("Error", "All details are compulsory. Please fill in all fields.")
        return

    try:
        # Connect to the database
        connection = pyodbc.connect('Driver={SQL Server};'
                                    'Server=RAVINDER2023\\SQLEXPRESS01;'
                                    'Database=dev1;'
                                    'Trusted_connection=yes;')

        cursor = connection.cursor()

        # Check if the Stu_ID exists in the admission table
        check_sql = "SELECT 1 FROM veracdb.AddmissionTable WHERE Stu_id = ?"
        cursor.execute(check_sql, (Lstu_id,))
        if cursor.fetchone() is None:
            # Stu_ID does not exist in the admission table
            messagebox.showerror("Stu_ID Not Exists",
                                 "Sorry, you cannot insert this ID because it does not match Stu_ID entry in the admission table.")
            return

        # Execute SQL query to insert data into the libraryBca table
        sql = "INSERT INTO veracdb.libraryBca (LStu_ID, Lib_ID, Book_Date, BookName) VALUES (?, ?, ?, ?)"
        cursor.execute(sql, (Lstu_id, Lib_id, BookDate, BookName))

        # Commit the transaction
        connection.commit()

        # Show success message
        messagebox.showinfo("Success", "Data Inserted Successfully...")
    except pyodbc.Error as e:
        connection.rollback()
        error_message = f"SQL Server error: {e}"
        print(error_message)
        messagebox.showerror("Error", error_message)
    except Exception as e:
        connection.rollback()
        error_message = f"Error: {e}"
        print(error_message)
        messagebox.showerror("Error", error_message)
    finally:
        connection.close()


# Start the application with the main menu
open_main_menu()
