import json

user_dict={
    "name":"Tej",
    "age":33,
    "is_active":True,
    "skill":["integration","cloud","AI"],
    "address":{
        "city":"Bangalore",
        "country":"India"
    }
}

#convert python dictionary to json string
def dict_to_json_string():
    json_string=json.dumps(user_dict)
    print("dictionary to json string:\n",json_string)

json_input_str="{\"name\": \"Alex\",\"age\": 25,\"active\": true}"

#convert jsonstring to python dictionary
def json_string_to_dict(json_input_str):
    converted_dict=json.loads(json_input_str)
    print("json string to dictionary:",converted_dict)

json_file_path = "json_handling/data/output_json.json"

#convert python dictionary to json file
def dict_to_json_file(json_file_path):
    with open(json_file_path,"w") as file:
        json.dump(user_dict,file)

    with open(json_file_path,"r") as file:
        print("rechecking file content for dict to json file:",file.read())

json_input_str="{\"name\": \"Alex\",\"age\": 25,\"active\": true}"

#convert json from file to python dictionary
def json_file_to_dict(json_file_path):
    with open(json_file_path,"r") as file:
        converted_dict=json.load(file)
        print("json file to dictionary result:",converted_dict)

def main():
    dict_to_json_string()
    json_string_to_dict(json_input_str)
    dict_to_json_file(json_file_path)
    json_file_to_dict(json_file_path)


main()