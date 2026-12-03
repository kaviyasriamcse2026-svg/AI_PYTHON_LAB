#menu drive(using function)student information
student={}
def add_student():
    roll=int(input("enter roll"))
    name=input("enter name:")
    dept=input("enter department:")
    student[roll]={"name":name,"departmentt:",dept}
    print("students added successfully")
def view_student():
    if not student():
        print("no studnet records found")
        return
    print("/n---student record-----")
    for roll,data in students.items():
        print()
