from pydantic import BaseModel, Field, EmailStr, computed_field
from typing import List, Annotated, Dict

class Patient(BaseModel):
    name: Annotated[str, Field(description="Enter name of the Patient")]
    age : Annotated[int, Field(description='Enter age of the Patient')]
    email: Annotated[EmailStr, Field(description="Enter Patient email ID")]
    contact_details: Annotated[Dict[str, str], Field(description="Give contact details of Patient")]
    height: Annotated[float, Field(description="Enter height of the Patient")]
    weight: Annotated[float, Field(description="Enter weight of the patient")]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = self.weight/(self.height**2)
        return bmi

    
    

patient_info = {'name': 'Atanu', 'age': 89, 'email': 'atanuguchhait721437@hdfc.com','height': 1.67, 'weight': 65.3, 'contact_details': {'phone': '122'}}

patient1 = Patient(**patient_info)

def insert_patient_info(patient: Patient):
    print(patient.bmi)
    print("Inserted Successfully")

insert_patient_info(patient1)