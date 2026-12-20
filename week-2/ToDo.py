tasks=[]
class  ToDo:   
    def add(self):
        id=int(input("enter the task number:"))
        pro=input("enter the new task:")
        task={'id':id,'task':pro}
        tasks.append(task)

    def view(self):
        for task in tasks:
            print(task['id'],"=",task['task'])
    def delete(self):
        s_id=int(input("enter the task id"))
        for task in tasks:
            if s_id==task["id"]:
                tasks.remove(task)
                print("task remove sucseesfully")
            else:
                print("task not found")

t=ToDo()

while True:
    print("press-1 for add task:")
    print("press-2 for delete task:")
    print("press-3 for display:")
    print("press-4 for exit:")
    ch=int(input("enter your choice:"))
    if ch==1:
        t.add()
    elif ch==2:
        t.delete()
    elif ch==3:
        t.view()
    elif ch==4:
        print("Good Bye!!")
        exit(0)
    else:
        print("Invalid choice!!!")
            
    
    

       

