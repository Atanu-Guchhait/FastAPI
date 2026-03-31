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

# temp = patient1.model_dump(exclude=['name'])

# print(temp)
# print(type(temp))

temp = patient1.model_dump_json(include=['name'])

print(temp)
print(type(temp))
