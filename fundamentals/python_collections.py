
##list

programming_languages=["C","C++","Java","Python","Javascript"]

print(f"list elements:{programming_languages}")
print(f"first element:{programming_languages[0]}")
print(f"last element:{programming_languages[-1]}")
print(f"last but 1 element:{programming_languages[-2]}")
print(f"datatype:{type(programming_languages)}")

## list | can contain different data types and dups

data_list=["llm",2.1,1,True,"llm"]

print(f"list value 0:{data_list[0]} and type:{type(data_list[0])}")
print(f"list value 1:{data_list[1]} and type:{type(data_list[1])}")
print(f"list value 2:{data_list[2]} and type:{type(data_list[2])}")
print(f"list value 3:{data_list[3]} and type:{type(data_list[3])}")
print(f"list value 4:{data_list[4]} and type:{type(data_list[4])}")

## list | slicing

print(f"first 3 entries:{data_list[0:3]}")
print(f"last 2 entries:{data_list[-2:]}")
print(f"except first:{data_list[1:]}")
print(f"except last:{data_list[:-1]}")

## list | slicing with step, the 3rd parameter list[start:stop:step]

print(f"alternate elements:{data_list[::2]}")
print(f"slice to reverse the list:{data_list[::-1]}")

reversed_list=data_list[::-1]

print(f"id of original list:{id(data_list)}")
print(f"id of reversed list:{id(reversed_list)}")
print(f"check if both list have same refernce id:{data_list is reversed_list}")

##List | methods

data_list.append("agent")
print(f"append method:{data_list}")

#list |sorted list | same list gets updated | sort returns None
programming_languages.sort(reverse=True)
print(f"list sorted: {programming_languages}")

#list |insert method | inserts the value in given index and existing values gets shifted further
programming_languages.insert(0,"react")
print(f"list sorted: {programming_languages}")

#list |reverse method
programming_languages.reverse()
print(f"list sorted: {programming_languages}")

#list |remove | removes first occurnce of element
programming_languages.remove("Java")
print(f"list sorted: {programming_languages}")

#list | pop | removes an element from the list for given index
programming_languages.pop(1)
print(f"list sorted: {programming_languages}")

#list | extend | extend() accepts any iterable, not just another list. For example, a tuple or string can also be passed.
programming_languages.extend(["a","b"])
print(f"list sorted: {programming_languages}")

## ------------------------------

##Tuples

lang_tuple=("english","kannada","hindi")
print(f"simple tuple print:{lang_tuple}")
print(f"first tuple element:{lang_tuple[0]}")
print(f"last element of tuple:{lang_tuple[-1]}")

## Tuple | single element tuple
single_tuple=(1,)
print(f"single tuple print:{single_tuple} and type {type(single_tuple)}")

# Tuple | unpacking

lang1, lang2, lang3=lang_tuple
print(f"unpacked tuple: 1.{lang1}, 2.{lang2}, 3.{lang3}")

# Tuples | different data types and dups

data_tuples=("llm",2.1,1,True,"llm")

print(f"tuple value 0:{data_tuples[0]} and type:{type(data_tuples[0])}")
print(f"tuple value 1:{data_tuples[1]} and type:{type(data_tuples[1])}")
print(f"tuple value 2:{data_tuples[2]} and type:{type(data_tuples[2])}")
print(f"tuple value 3:{data_tuples[3]} and type:{type(data_tuples[3])}")
print(f"tuple value 4:{data_tuples[4]} and type:{type(data_tuples[4])}")

## tuples | slicing

print(f"first 3 entries:{data_tuples[0:3]}")
print(f"last 2 entries:{data_tuples[-2:]}")
print(f"except first:{data_tuples[1:]}")
print(f"except last:{data_tuples[:-1]}")

## tuples | slicing with step, the 3rd parameter list[start:stop:step]

print(f"alternate elements:{data_tuples[::2]}")

## tuples | methods

print(f"count element in tuble:{data_tuples.count('llm')}")
print(f"print tuple:{data_tuples}")
print(f"get element index from a tuple:{data_tuples.index(1)}")


##----------------------------------------------------

## Set

collection={1,2,3,4}

print(f"set values : {collection} and type:{type(collection)}")

## Set | dup in set not possible

collection_dup={1,2,3,1,4,1,2,2}

print("set with dups removed:",collection_dup, "and len also doesnt hold len:", len(collection_dup))

## Set | empty set

empty_set=set()

print("type of empty set :", type(empty_set))

## Set | methods

collection.add(9)
collection.remove(1)
collection.discard(2)

print("collection post method exec:", collection, collection.__contains__(9), 9 in collection)

## Set | union, intersection

collection_2={2,3,5,6}

print("Union of sets:", collection.union(collection_2))
print("Intersection of set:", collection.intersection(collection_2))
print("difference of set:", collection.difference(collection_2))

##-----------------------------------------------------

## Dictionary

agent_config={
    "model":"gtp4",
    "temperature":3,
    "max_tokens":456,
    "tools_enabled":True
}

print("dictionary values:",agent_config,", collection type:", type(agent_config))

null_agentConfig={}

print("null dictionary:", null_agentConfig)

null_agentConfig["model"]="new_model"
null_agentConfig["temperature"]=6

print("post entry dictionary:",null_agentConfig)

null_agentConfig["temperature"]=2 ## if key already present then its value gets updated

print("post update dictionary:",null_agentConfig)
print("value of a dict key 'model':",agent_config["model"])
print("fetch a key which is not present:",agent_config.get("extra"))
print("print all keys:",agent_config.keys())
print("print all values:",agent_config.values())
print("print all key-value pairs:", agent_config.items())

agent_config.pop("model")
print("post removing a key:", agent_config)

#Nested dictionary

nested_dict={
    "model":"gpt",
    "tokens":"465",
    "used_by":{
        "company":"google",
        "duration": 3
    }
}

print("nested dictionary:", nested_dict)
print("element from inner dictionary:", nested_dict["used_by"]["company"])

