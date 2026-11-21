## if-elif-else condition

status_code=400

if status_code==200:
    print("the status is 200")
elif status_code==201 or status_code==202:
    print("print status is either 201 or 202")
elif status_code==400:
    print("status code is 400 and not str")
else:
    print("unmatched status code")

## for loop

tools = ["search", "retrieve", "summarize", "calculate"]

for tool in tools:
    print("value:", tool, ", in upper:", tool.upper(), ", number of char:", len(tool))

## loop dictionary

agent_details={
    "model":"gpt",
    "version":"3.4",
    "max_token":456,
    "temp":6
}

for key, value in agent_details.items():
    print("key:",key," value:", value)

for key in agent_details.keys():
    print("key:", key)

for value in agent_details.values():
    if type(value) is int:
        print("value:", value)

##range

tools=["abc","hgd","agsdgh"]

for key in range(len(tools)):
    print("key:", tools[key], " index:", key)

##enumerate

for tool, index in enumerate(tools, start=1):
    print("tool:", tool, "index:", index)

## while loop

attempt=6

while attempt>1:
    print("value of attempt:", attempt)
    attempt-=1

##break and pass

tools = ["search", "retrieve", "text", "summarize", "calculate"]

for tool in tools:
    print("tool name:", tool)
    if tool=="summarize":
        break
    else:
        pass

##Continue 

for tool in tools:
    if tool=="retrieve":
        continue
    print("tool:",tool)
 
## List comprehention | new_list = [expression for item in iterable if condition]

tools = ["search", "retrieve", "summarize", "calculate", "memory"]

## List comprehention | transformation

tools_transformed=[tool.upper() for tool in tools]
print("tool transformed:", tools_transformed)

## List comprehension | Filtering

tools_filter=[tool for tool in tools if len(tool)>6]
print("tools filtered:", tools_filter)

## List comprehention | transformation & Filter

tools_transform_filter=[tool.upper() for tool in tools if len(tool)>6]
print("tools transformed and filtered:", tools_transform_filter)

## List comprehension | Conditional expression

tool_conditional=["Long" if len(tool)>6 else "Short" for tool in tools]
print("conditional comprehension:", tool_conditional)

## Dictionary comprehention | new_dict = {key: value for item in iterable if condition}

tools = ["search", "retrieve", "summarize", "calculate", "memory"]

tools_dictionary={tool:tool.upper() for tool in tools}
print("dictionary comprehension:",tools_dictionary)

## with filtering
tools_dict_filter={tool:tool.upper() for tool in tools if len(tool)>6}
print("dictionary comprehension with filtering:",tools_dict_filter)