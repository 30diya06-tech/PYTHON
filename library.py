"""Library module  contains the library class for University
 Library Management System.It contains and stores library name,
 library location,opening time,closing time,toatl number of books,
 available books,borrowed books."""


class Library:

 """To represent the Library in a University"""


 """To initialise the library details"""

 def __init__(self,library_name,library_location):
   self.library_name="GISMA University Library"
   self.library_location="Berlin,Germany"
   self.opening_time="07:00 AM"
   self.closing_time="06:00 PM"
   self.total_books= 1000
   self.available_books =800
   self.borrowed_books= 200

   """To display the library information"""

   def display_library_information(self):
     print("\n--------LIBRARY INFORMATION")
     print("Library Name:",self.library_name)
     print("Location:",self.location)
     print("Opening Time:",self.opening_time)
     print("Closing Time:",self.closing_time)

     """To display the working hours"""

def display_working_hours(self):
  print("\n-----LIBRARY WORKING HOURS-------")
  print("Opening Time:",self.opening_time)
  print("Closing Time:",self.closing_time)
  print("-------------------------------")

  """to display the information of the books"""

def display_book_information(self):
 print("\n-------BOOK INFORMATION------------")
 print("Total Books:",self.total_books)
 print("Available Books:",self.available_books)
 print("Borrowed Books:",self.borrowed_books)

 """ to change the working hours of the library"""

def change_working_hours(self,opening,closing):
    self.opening_time = opening
    self.closing_time = closing
    print("Library Hours Changed!!")


