students=[]
class Student:

    def add(self):
        id=int(input("enter the student id:"))
        name=input("enter the student name:")
        course=input("enter the student course:")
        section=input("enter the student section:")
        student={"id":id,"name":name,"course":course,"section":section}
        students.append(student)
   
    def view(self):
        for student in students:
           print("ID:",student["id"],"|Name:",student["name"],"|Course:",student["course"],"|Section",student["section"])
    def update(self):
        for student in students:
           S_id=int(input("enter the update student id:"))
           if S_id==student["id"]:
              student["name"]=input("enter the student name:")
              student["course"]=input("enter the student course:")
              student["section"]=input("enter the student section:")
              print("update sucsefulliy")
           else:
               print("student not found")
               
        
    def delete(self):
        for student in students:
           S_id=int(input("enter the  student id:"))
           if S_id==student["id"]:
              students.remove(student)
              print("delete sucsefulliy")
           else:
               print("student not found")
S1=Student()
while True:
    print("press-1 for add student: ")
    print("press-2 for update student: ")
    print("press-3 for view student: ")
    print("press-4 for delete student: ")
    print("press-5 for exit: ")

    ch=int(input("enter the your choice:"))
    if ch==1:
        S1.add()
    elif ch==2:
        S1.update()
    elif ch==3:
        S1.view()
    elif ch==4:
        S1.delete()
    elif ch==5:
        print("good bye")
        exit(0)
    else:
        print("invalid choices!!")
        
    