from fastapi import FastAPI
from fastapi import Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing  import Annotated, Literal, Optional
import json

app = FastAPI()     # creates the web server. 


# make a helper function that get the data every time
def load_data():
    with open('patients.json','r') as file:
        data = json.load(file)
    return data
        
# make a helper function that save the data of patient
def save_data(data):
    with open('patients.json','w') as file:
        json.dump(data, file)


@app.get("/")       # it is a decorators for setting the URL
def hello():
    return {'message':'Patients Management System API'}


@app.get("/about")
def about():
    return {"message":"A fully functional API to manage you patient records"}


# Make another route to show all patients data 
@app.get('/view')
def view():
    data = load_data()
    return data


@app.get("/patient/{patient_id}")
def view_patient(patient_id:str):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    # return "Patient ID not fount...!"
    raise HTTPException(status_code=404, detail="Patient ID not fount...!") # It is better for other members to understand


# For Query parameters using 
@app.get("/sort")
def sort_patients(sort_by:str = Query(..., description="Sort on the basis of height, weight, and bmi"), order:str = Query("asc", description="sort in asc or desc order")):
    
    valid_fields = ['height','weight','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid fileds, select from {valid_fields}")
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400, detail="Invalid fields select from valid order asc and desc")
    
    
    data = load_data()
    sort_order = True if order=='desc' else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)
    return sorted_data

    


# ----------------------------- Portion to add pydantic  and create a patient as well ---------------------



class Patient(BaseModel):
    
    id: Annotated[str, Field(..., description="ID of the CReate", examples=["P001"])]      # ... => this field is required
    name:Annotated[str, Field(..., description="Name of the Patient")]
    city:Annotated[str, Field(..., description="City of the patient where he/she is living")]
    age:Annotated[int, Field(..., gt=0, lt=120, description="Age of the patient")]
    gender:Annotated[Literal['male', 'female', 'others'], Field(..., description="Gender of the patient")]
    height:Annotated[float, Field(..., gt=0, description="Height of the patient (in meters)")]
    weight:Annotated[float, Field(..., gt=0, description="Weight of the patient (in KG)")]
    
    # this create new from existing fields that called computed_field
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2), 2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 30:
            return "Normal"
        else:
            return "Overweight"
    
    
    
@app.post("/create")
def create_patient(patient:Patient):
    
    # step 1 -> load data
    data = load_data()
    
    # step 2 -> check if the patient already exists in the database 
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient already exists")
    
    # step 3 -> New patient add to the database
    data[patient.id] = patient.model_dump(exclude=['id'])
    
    # step 4 -> Save patient data into json file
    save_data(data)
    
    return JSONResponse(status_code=201, content={'message': 'Patient created sauccesfully'})




# ----------------------------- Portion to update patient with pydantic ---------------------


class PatientUpdate(BaseModel):
    
    name:Annotated[Optional[str], Field(default=None)]
    city:Annotated[Optional[str], Field(default=None)]
    age:Annotated[Optional[int], Field(default=None,gt=0)]
    gender:Annotated[Optional[Literal['male', 'female', 'others']], Field(default=None)]
    height:Annotated[Optional[float], Field(default=None, gt=0, description="Height of the patient (in meters)")]
    weight:Annotated[Optional[float], Field(default=None, gt=0, description="Weight of the patient (in KG)")]
    
    
@app.put('/edit/{patient_id}')
def updata_patient(patient_id:str, patient_update:PatientUpdate):
    
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    existing_patient_info = data[patient_id]
    
    updated_patient_info = patient_update.model_dump(exclude_unset=True)       # exclude_unset=True -> that mean only those which user needs for updation
    
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value
        
    # existing_patient_info -> Pydantic obj -> update bmi and verdict
    existing_patient_info['id'] = patient_id
    patient_pydantic_obj = Patient(**existing_patient_info)
    # patient_pydantic_obj -> dict
    existing_patient_info = patient_pydantic_obj.model_dump(exclude='id')
    
    # add data to dict
    data[patient_id] = existing_patient_info
    #save data
    save_data(data)
    
    return JSONResponse(status_code=200,content={'message':'Patient Updated Successfully...!'})



@app.delete('/delete/{patient_id}')
def delete(patient_id:str):
    
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    del data[patient_id]
    save_data(data)
    
    return JSONResponse(status_code=200, content={'message':'Patient deleted...!'})