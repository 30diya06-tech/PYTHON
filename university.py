"""The university module contains the university class for the
   University Library Management. It contains and stores University Name,
   University Location,course departemnts and the university email"""
 

class University:
 
 """To represent the University"""


 """To initialise the university details"""


 def __init__(self,university_name,university_location,course_departments,university_email):
   self.university_name=university_name
   self.university_location=university_location
   self.course_department=course_departments
   self.university_email=university_email

   """To display the detils of the university"""

 def display_university(self):
   print("University Name:",self.university_name)
   print("University_location:",self.university_location)
   print("Course Departments:",self.course_departments)
   print("University email:",self.university_email)

   """To serach for a specific university course departement"""

 def search_department(self,department_name):
   for department in self.course_departments:
     if department.upper()==department_name.upper():
      print("Department Found")
     else:
      print("Department not found")

     """To add a new departement to the libarary management system"""

 def add_department(self,department_name):
    self.course_departments=department_name
    self.append(department_name)
    print("Department added Succesfully!!")

    """To remove a course departement"""

 def remove_departement(self,department_name):
      self.course_department=department_name
      self.remove(department_name)
      print("Department Removed")

      """To count the toatl number of departements"""

 def total_departments(self,department_name):
      self.course_department=department_name
      self.len(department_name)
      print("The Total number of department is:")






