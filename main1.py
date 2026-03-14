from fastapi import FastAPI
from model1 import Studnet
app= FastAPI()

@app.get("/")

def getdata():
    return "hey shibukhan"

students=[
       Studnet(id=1,name="shibukhan",course="BCA",course_code=102),
       Studnet(id=2,name="salamakhan",course="MCA",course_code=103),
       Studnet(id=3,name="serebhai",course="B.tech",course_code=104),
       Studnet(id=4,name="Rustambhai",course="BBA",course_code=105),
       Studnet(id=5,name="Asmakhan",course="Bsc",course_code=106),
       Studnet(id=6,name="shaheenkhan",course="Msc",course_code=107)
        
]

@app.get("/student")

def get_all_data():
    return students

@app.get("/student/{id}")
def get_by_id(id:int):
    for student in students:
        if student.id==id:
            return student
    return "Student Id is Not Found....404...."    

@app.post("/student")

def Add_new_Record(student: Studnet):
    if students.append(student):
        return student

@app.put("/student")

def update_recoreds(id:int, student: Studnet):
    for i in range(len(students)):
        if students[i].id== id:
            students[i]=student
            return "New Recourde is Updated "
     
    return "Student record is not founded " 

    
@app.delete("/student")

def Delete_recored(id: int ):
    for i in range(len(students)):
        if students[i].id== id:
            del students[i]
            return " Recored is Successfully.."
    return " Recored is not founded ...." 

           
    