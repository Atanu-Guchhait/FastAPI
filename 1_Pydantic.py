from pydantic import BaseModel, Field, EmailStr, AnyUrl
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(title='Name of the Patient', description='Give the name of Patient', examples='Atanu')]
    age: Annotated[int, Field(gt=0, description='Give the age of the patient')]
    weight: Annotated[float, Field(gt=0, description='Give weight of the patient')]
    email: Annotated[EmailStr, Field(description='Give patient email ID')]
    linkedin_url : Annotated[AnyUrl, Field(description='Give Patient Linkedin profile url')]
    married: Annotated[Optional[bool], Field(default=False, description='Give patient maretial status')]
    alergies: Annotated[Optional[List[str]], Field(default=None, description='Give type of alergies exists')]
    contact_details: Annotated[Dict[str, str], Field(description="Give contact details of Patient")]
    

patient_info = {'name': 'Atanu', 'age': '21', 'weight': 64.2, 'email': 'abc@gmail.com', 'linkedin_url': 'http://linkedin.com/1322',   'contact_details': { 'phone': '23345456'}}

patient1 = Patient(**patient_info)

def insert_patient_info(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.alergies)
    print(patient.married)
    print("Data Inserted Sucessfully")

insert_patient_info(patient1)    