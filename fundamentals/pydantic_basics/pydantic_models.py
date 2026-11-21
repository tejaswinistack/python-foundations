from pydantic import BaseModel

#runtime validation and type conversion | age is passed as string, pydantic have internally validated
#and converted it to int as per definition in the User class. Can see the result in type(user.age) as int
# by default all fields are required

class User(BaseModel):
    name:str
    age:int

user=User(name="Alex",age="25")

print("User model",user)
print("name attribute",user.name)
print("age attribute",user.age)
print("type of age attribute:",type(user.age))

class UserWithDefaults(BaseModel):
    name:str
    age:int=25 # Not required; if no value passed then consider this default value
    email:str | None # email can be string or None but required
    place:str | None = None ## Not required; defaults to None

## condition 1 : age is not passed, testing non required
user1=UserWithDefaults(name="Alex",email="alex@gmail.com",place="Bangalore") 
print("Default value and not required check:",user1)

## condition 2 : None value check
user2=UserWithDefaults(name="Alex",age=34,email=None,place="Bangalore")
print("None value check:",user2)

## condition 3 : not required and defaulting to None check
user3=UserWithDefaults(name="Alex",age=54,email="test@email.com")
print("not required and defaulting to None :",user3)

## Lax vs strict validation

## above User class has Lax validation where 
# if string is sent for a int defined value, pydantic will convert it to int if compatible as in case of field age.

## example below shows strict validation

from pydantic import ConfigDict

class StrictUser(BaseModel):
    model_config=ConfigDict(strict=True) ## Sets validation to be strict

    name:str
    age:int

strict_user=StrictUser(name="Alex",age=25)
print("Strict validation implementation:",strict_user)

## Field constraints using Field()

from pydantic import Field

class UserwithFieldConstraint(BaseModel):
    name:str= Field(max_length=50, min_length=2, description="specifies user name", examples=["Alex","Bob"])
    age:int=Field(default=25,le=100,ge=18)
    salary:float=Field(gt=0)

user_field_constraint=UserwithFieldConstraint(name="alex",salary=456.77)
print("field constraint implementation:",user_field_constraint)

## Nested pydantic model

class Address(BaseModel):
    city:str
    country:str

class UserWithAddress(BaseModel):
    name:str
    age:int
    address:Address

address_inst=Address(city="Bangalore",country="India")
nested_user=UserWithAddress(name="Alex",age=25,address=address_inst) ## passing nested model instace
nested_user_dict=UserWithAddress(name="Alex",age=25,address={"city":"Mysore","country":"India"}) ## passing dictionary directly

print("Nested pydantic model implementation:",nested_user)
print("value 'city' from nested class address:",nested_user.address.city)
print("nested pydantic model with dict implementation:",nested_user_dict)

## pydantic serialization

class UserSerialize(BaseModel):
    name:str
    age:int
    address:Address

user_serialize_instace=UserSerialize(name="Alex",age=34,address={"city":"Mysore","country":"India"})

# serailize pydantic model instance to json
json_string=user_serialize_instace.model_dump_json(indent=4)
print("Json of pydantic instance:",json_string)
print("type:",type(json_string))

#serialize pydantic model instance to python dict
python_dictionary=user_serialize_instace.model_dump()
print("Dictionary of pydantic instance:",python_dictionary)
print("Type:",type(python_dictionary))

## pydantic Validation

## validating an input/output dictionary

customer_response = {
    "name": "Alex",
    "age": 30,
    "address": {
        "city": "Bangalore",
        "country": "India"
    }
}

class Address(BaseModel):
    city: str
    country: str

class Customer(BaseModel):
    name: str
    age: int
    address: Address

customer=Customer.model_validate(customer_response)
print("Pydantic validation response instance(dict):",customer)

## validating an input/output json

customer_response = """
{
    "name": "Alex",
    "age": 30,
    "address": {
        "city": "Bangalore",
        "country": "India"
    }
}"""

customer = Customer.model_validate_json(customer_response)
print("Pydantic validation response instance(json):",customer)