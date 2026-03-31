from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import List, Annotated, Literal, Optional
import json

app = FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(..., description="Enter ID of patient")]
    name: Annotated[str, Field(..., description="Enter Patient name")]
    city: Annotated[str, Field(..., description="Enter city of patient")]
    age: Annotated[int, Field(..., description="Enter patient age ")]
    gender: Annotated[Literal['male', 'female', 'other'], Field(..., description="Enter patient gender")]
    height: Annotated[float, Field(..., description='Enter height of the patient')]
    weight: Annotated[float, Field(..., description="Enter weight of the patient")]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = self.weight/(self.height**2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'


class UpdatePatient(BaseModel):
    name: Annotated[Optional[str], Field(default=None, description="Enter Patient name")]
    city: Annotated[Optional[str], Field(default=None, description="Enter city of patient")]
    age: Annotated[Optional[int], Field(default=None, description="Enter patient age ")]
    gender: Annotated[Optional[Literal['male', 'female', 'other']], Field(default=None, description="Enter patient gender")]
    height: Annotated[Optional[str], Field(default=None, description='Enter height of the patient')]
    weight: Annotated[Optional[str], Field(default=None,description="Enter weight of the patient")]



def load_data():
    with open(r"C:\Desktop\FastAPI\patients.json", 'r') as f:
        data = json.load(f)
    return data    

def save_data(data):
    with open(r"C:\Desktop\FastAPI\patients.json", 'w') as f:
        json.dump(data, f)

@app.get('/')
def hello():
    return {'message': 'Welcome to Patient Management System'}


@app.get('/about')
def about():
    return {'message': 'You can Manage Efficiently your Patient data'}    

@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description="Enter patient_id of a Patient exists in DB", examples='P001')):
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get('/sort')
def sort(sort_by : str=Query(...,description="Sort on the basis of height, weight and bmi"), order: str=Query('asc', description="Enter asc or desc in which order to sort")):

    valid_sort_values = ['height', 'weight', 'bmi']

    if sort_by not in valid_sort_values:
        raise HTTPException(status_code=404, detail="Please enter height, weight and bmi only")
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code=404,detail="Please enter asc or desc")
    
    data = load_data()

    reverse_order = True if order=='desc' else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=reverse_order)

    return sorted_data

@app.post('/create')
def create_patient(patient: Patient):

    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=301, detail="Patient already exists")
    
    data[patient.id] = patient.model_dump()

    save_data(data)

    return JSONResponse(status_code=201, content={'content': 'Patient Created Successfully'})

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=301, detail="Patient Not found")
    
    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=201, content={'message': "Patient successfully deleted"})

@app.put('/edit/{patient_id}')
def update_patient_info(patient_id: str, patient: UpdatePatient):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=401, detail="Patient not found")

    existing_patient_info = data[patient_id]
    updated_patient_info = patient.model_dump(exclude_unset=True) 



    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    existing_patient_info['id'] = patient_id   
    patient_pydantic_obj = Patient(**existing_patient_info)

    existing_patient_info = patient_pydantic_obj.model_dump(exclude='id')
    data['id'] = existing_patient_info

    save_data(data)

    return JSONResponse(status_code=201, content={'message': 'Patient updates successfully'})





    

        