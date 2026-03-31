from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import List, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(description="Enter name of the Patient")]
    age : Annotated[int, Field(description='Enter age of the Patient')]
    email: Annotated[EmailStr, Field(description="Enter Patient email ID")]

    @field_validator('name')
    @classmethod
    def name_validator(cls, name):
        return name.upper()
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, email):
        valid_emails = ['hdfc.com', 'icici.com']

        extract_email = email.split('@')[-1]

        if extract_email not in valid_emails:
            raise ValueError('Not a valid Email')

patient_info = {'name': 'Atanu', 'age': 21, 'email': 'atanuguchhait721437@hdfc.com'}

patient1 = Patient(**patient_info)

def insert_patient_info(patient: Patient):
    print("Inserted Successfully")

insert_patient_info(patient1)