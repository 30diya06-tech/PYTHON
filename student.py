"""The student module contains the student class for the
   University Library Management. It contains and stores student ID,
   student name,Student course,student contact"""
 

class Student:
 
  """To represent the Students in a University"""
 
  def __init__(self,student_id,student_name,student_course,student_contact):
   self.student_id=student_id
   self.student_name=student_name
   self.student_course=student_course
   self.student_contact=student_contact

  """To initialise student with all the details"""

  
  """To display the details of all the Students"""
  
  def display_student(self,Student):
    print("Student ID:",self.student_id)
    print("Student Name:",self.student_name)
    print("Student Course:",self.student_course)
    print("Student_contact:",self.student_contact)

    """To find all the students in the university"""

  def find_student(self,Student):
    for student in Student:
     self.student_id== student.id
    print("Student Found!!")

    """To add new students"""
    
  def add_new(self,Student):
    for student in Student:
      self.student_id=student.id
      self.append(student.id)
      print("Student added Successfully!!")

    """To remove old students from the University Library Mnagement System"""

  def remove_old(self,Student):
    for student in student:
       self.student_id==student.id
       self.remove(student.id)
       print("Student removed Successfully!!")

    """To search for the active membership of the students."""

  def membership_active(self,Student):
    if self.membership_active==Student:
      print("Membership Active!!")
    else:
      print("Membership Inactive")




       

