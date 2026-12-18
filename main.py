from student import Student
from university import University
from book import Book
from library import Library
from librarian import Librarian

library = Library("GISMA University Library",
                  "Berlin,Germany")
university = University("GISMA University","Berlin","IT","gismaberlin@gmail.com")


librarian=Librarian(205,"Ashiq","librarian@gismaberlin.com")
book=[]
student=[]
departments=["IT","Science","Literature"]


"""To dispaly the main menu"""

def display_menu():
  while True:
   print("\n----------------------------------------")
   print("      UNIVERSITY LIBRARY MANAGEMENT SYSTEM        ")
   print("------------------------------------------")

   print("1.University Management")
   print("2.Librarian Management")
   print("3.Library Management")
   print("4.Student Management")
   print("5.Book Management")
   print("6.Exit")
  
   choice = input ("Enter your choice:")
   if choice =="1":
         university_menu()
   elif choice=="2":
          librarian_menu()
   elif choice=="3":
          library_menu()
   elif choice =="4":
          student_menu()
   elif choice =="5":
          book_menu()
   elif choice =="6":
    break
   else:
     print("Invalid choice")


def university_menu():
  while True:
   print("\n---UNIVERSITY MANAGEMENT---")
   print("1.Display University")
   print("2.Search Departement")
   print("3.Add Department")
   print("4.Remove Department")
   print("5.Total Departement")
   print("6.Back to Main Menu")

   choice= input("Enter your choice:")
   if choice =="1":
    university.display_university()
   elif choice =="2":
    name=input ("Enter departement name:")
    university.search_department(name)
   elif choice =="3":
    name=input("Enter a new Department:")
    university.add_department(name)
   elif choice =="4":
    name=input("Enter a departement to  remove")
    university.remove_department(name)
   elif choice =="5":
    university.total_department(name)
   elif choice =="6":
    break
  else:
    print("Invalid choice")


  """To display the librarian menu"""

def librarian_menu():
   while True:
    print("\n------LIBRARIAN MANAGEMENT----")
    print("1.Display Librarian")
    print("2.Add Book")
    print("3.Remove Book")
    print("4.Search Book")
    print("5.Back to Main Menu")

    choice= input("Enter your choices:")
    if choice == "1":
       Librarian.display_librarian()

    elif choice == "2":
       number= input("Enter booking number:")
       name= input("Enter book name:")
       author= input("Enter book type:")
       book_type= input("Enter book type:")
       new_book= Book(number,name,author,book_type)
       Librarian.add_book(book,new_book)

    elif choice == "3":
       number = input ("Enter book number to remove:")
       found =False
       for book in Book:
          if str(book.booking_number)==number:
             librarian.remove_book(book,book)
             found=True
             break
          if not found:
             print("Book not found")
          elif choice =="4":
             name=input("Enter book name to search:")
             librarian.search_book(book,name)
          elif choice == "5":
             break
          else:
             print("Invalid choice")

   
     """To display the main menu of library"""                  
   
def library_menu():
 while True:
      print("\n---------LIBRARY MANAGEMENT-------")
      print("1.Display Library Information")
      print("2.Display Working Hours")
      print("3.Display Book Information")
      print("4.Change Working Hours")
      print("5.Back to Main Menu")

      choice= input("Enter your choices:")
      if choice == "1":
       Library.dispaly_library_information()
      elif choice == "2":
       Library.display_working_hours()
      elif choice =="3":
       Library.display_book_information()
      elif choice =="4":
        opening= input("Enter opening time:")
        closing= input("Enter closing time:")
        Library.change_working_hours(opening,closing)
      elif choice =="5":
          break
      else:
            print("Invalid choice")


   """To display the main menu of the book"""

def book_menu():
 while True:
      print("\n----BOOK MANAGEMENT----")
      print("1.Display Book Information")
      print("2.Search Book Type")
      print("3.Search a Book Author")
      print("4.Borrow Book")
      print("5.Return Book")
      print("6.Back to Main Menu")

      choice= input("Enter your choice:")
      if choice =="1":
       for book in Book:
        Book.display_book()
      if not Book:
       print("No books available")
      elif choice =="2":
       book_type=input("Enter book type:")
      found = False
      for book in Book:
       if Book.book_type.lower() == book_type.lower():
        Book.display_book()
        found=True
        if not found:
         print("No books found with this type")
        elif choice == "3":
                            author =input("Enter author name:")
                            found= False
                            for book in Book:
                                if Book.book_type.lower()== book_type.lower():
                                  Book.display_book()
                                  found = True
                                  if not found:
                                      print("No books found with this type")
         
  """To display the main menu of student """
def student_menu():
 while True:
    print("\n----STUDENT MANAGEMENT---")
    print("1.Display all Students")
    print("2.Find Student")
    print("3.Add New Student")
    print("4.Remove Student")
    print("5.Back to Main Menu")

    choice = input("Enter your choices:")
    if choice == "1":
     Student.display_student(student)
    elif choice == "2":
     student_id= input("Enter student ID:")
     student.find_student(student,student_id)
    elif choice == "3":
     student_id= input("Enter student ID:")
     name= input("Enter student name:")
     course= input("Enter student course:")
     contact=input("Enter student contact:")
     new_student=Student(student_id,name,course,contact)
     Student.append(new_student)
     print("Student added Successfully.")
    elif choice =="4":
     student_id= input("Enter student ID to remove:")
     found=False
     for s in student:
        if str(s.student_id)== student_id:
          student.remove_student(student,student_id)
          found= True
          break
        if not found:
          print("Student not found.")
        elif choice =="5":
          break
        else:
          print("Invalid choice")

if __name__ == "__main__":
   display_menu()
                            


    
