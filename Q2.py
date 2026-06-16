class person:
    
    def walk(self):
        print("Person is walking")

    def talk(self):
        print("Person is talking")

class Teacher(person):
    def teach(self):
        print("person is teaching")

class Student(person):
    def student(self):
        print("student studing")     


t=Teacher()
s=Student()
s.walk()
s.talk()

t.teach()