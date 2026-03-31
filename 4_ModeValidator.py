from pydantic import BaseModel, Field, EmailStr, field_validator, model_validator
from typing import List, Annotated, Dict

class Patient(BaseModel):
    name: Annotated[str, Field(description="Enter name of the Patient")]
    age : Annotated[int, Field(description='Enter age of the Patient')]
    email: Annotated[EmailStr, Field(description="Enter Patient email ID")]
    contact_details: Annotated[Dict[str, str], Field(description="Give contact details of Patient")]

    @model_validator(mode='after')
    def check_emergency_contact(self):
        if self.age>60 and 'emergency' not in self.contact_details:
            raise ValueError('Emnergency contact must be present')
        
        return self

    

patient_info = {'name': 'Atanu', 'age': 89, 'email': 'atanuguchhait721437@hdfc.com', 'contact_details': {'phone': '122'}}

patient1 = Patient(**patient_info)

def insert_patient_info(patient: Patient):
    print("Inserted Successfully")

insert_patient_info(patient1)