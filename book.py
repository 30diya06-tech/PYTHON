"""Book module  contains the book class for University
 Library Management System.It contains and stores Book number,
 book name,book author,book type and availability of the book."""


class Book:
  
  """To represent the Books in a University"""


  """To initialise the details of the book"""

  def __init__(self,book_number,book_name,book_author,book_type):
   self.book_number=book_number
   self.book_name=book_name
   self.book_author=book_author
   self.book_type=book_type
   self.available=True


  """ To display the details of the book."""

  def display_book(self):
    print("Book Number:",self.book_number)
    print("Book Name:",self.book_name)
    print("Book Author:",self.book_author)
    print("Book Type:",self.book_type)
    print("Book Available:",self.available)

    """To search for a particular type of book"""

  def search_type(self,book_type):
    if self.book_type.upper() == book_type.upper():
      print("Book type found!!")
    else:
      print("Type not found!!")

      """To search for particular book of an author."""

  def search_author(self,book_author):
    if self.book_author.title()== book_author.title():
      print("Book Available")
      self.display_book()
      return True
    else:
      return False

    """To borrow a book"""

  def borrow_book(self):
    if self.avaiable:
      self.available=True
      print("Borrowing Successful!!")
    else:
      print("Sorry,Not Available!!")

  """To return a book"""

  def return_book(self):
    if self.available:
      self.available=True
      print("Return Successful!!")
    else:
      print("Book not  Borrowed") 
      



