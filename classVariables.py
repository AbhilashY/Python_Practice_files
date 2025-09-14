#Class Variables = Shared among all instances of a class
#                   Defined outside the constructor
#                   Allow you to share data among all objects created from that class

class Student:

    class_year = 2024 # class variable
    num_students = 0

    def __init__(self, name, age):
        self.name = name   # Instance varaible
        self.age = age
        #we can use self. , student1. student2. or Student.
        Student.num_students += 1

student1 = Student("Boss", 80)
student2 = Student("Nani", 32)
student3 = Student("hero", 40)
student4 = Student("sandy", 27)


# print(f"Name is {student1.name} & age is {student1.age}")
# print(student2.name)
# print(student2.age)

# print(Student.class_year) # By passing the class name as Student. we will know that we are accessing from Direct class Student
# print(Student.num_students)
print(f"My graduating class of {Student.class_year} has {Student.num_students} students")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)

