'''
Pydantic is a data validation library for Python. You use it to define the exact "shape" (schema) of your data using standard Python type hints (like str, int, list).

If the data doesn't match the strict type you defined, Pydantic throws a clear error immediately, preventing your app from crashing later. It also automatically converts data when possible (e.g., turning the string "20" into the integer 20).
 
You create a class that inherits from BaseModel. You declare the variables and their types.

'''



from pydantic import BaseModel

class Patient(BaseModel):
    name: str
    age: int
    
    
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Patient Inserted")


patient_info = {'name': "Manesh", 'age': 29}
# patient_info = {'name': "Manesh", 'age': 'twenty nine'}

p1 = Patient(**patient_info)    # ** => Unpacking the dictionary

insert_patient_data(p1)


    
def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Patient Updated")
    
    
patient_info1 = {'name': "Manesh", 'age': 30}
p2 = Patient(**patient_info1) 
update_patient_data(p2)
