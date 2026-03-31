from pydantic import BaseModel, Field
from typing import Annotated

class Address(BaseModel):
    village: Annotated[str, Field(description="Enter village name")]
    dist: Annotated[str, Field(description="Enter District")]
    state: Annotated[str, Field(description="Enter State")]


class Patient(BaseModel):
    name: Annotated[str, Field(description="Enter name")]
    age: Annotated[int, Field(description="Enter age")]
    address: Annotated[Address, Field(description="Enter address")]

address_info = {'village': 'Madhabchak', 'dist': 'Paschim Medinipur', 'state': 'West Bengal'}
address1 = Address(**address_info)

patient_info = {'name': 'Atanu', 'age': 21, 'address': address1 }
patient1 = Patient(**patient_info)

print(patient1)


# Better organization of related data (e.g., vitals, address, insurance)

# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)

# Readability: Easier for developers and API consumers to understand

# Validation: Nested models are validated automatically—no extra work needed