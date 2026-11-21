## functions

def process_tool():
    print("Processing AI tools")

process_tool()


def process_request(request_id,request_type="GET"):
    print("request_id:",request_id,"request_type:",request_type)


# 1. Positional arguments: values are assigned to parameters based on their position.
process_request(1, "get")

# 2. Keyword arguments: values are assigned using parameter names, so their order can change.
process_request(request_type="post", request_id=2)

# 3. Mixed arguments: positional arguments are supplied first, followed by keyword arguments.
process_request(1, request_type="patch")

# 4. if request_type is not passed, then it considers the default value defined
process_request(1) 



# ============================================================
# VARIABLE-LENGTH ARGUMENTS (*args)
# ============================================================

# *args allows a function to accept any number of positional
# arguments without having to define a fixed number of parameters.
#
# Python collects all positional arguments into a TUPLE named args.
# 'args' is a conventional name; the * operator is what enables
# variable-length argument collection.

def register_tools(*args):

    # args contains all positional arguments passed to this call.
    print("all args:", args)

    # *args is always a tuple, even when zero arguments are passed.
    # len(args) gives the number of positional arguments received.
    print("type:", type(args), "length:", len(args))

    # Iterate through the tuple to access each argument individually.
    for tool in args:
        print("tool name:", tool)

    # Membership check: verifies whether 'search' exists in the tuple.
    # This is simpler than manually iterating through every element.
    if "search" in args:
        print("search found")

    # RETURN sends values back to the caller.
    # Unlike print(), returned values can be stored and reused.
    #
    # Multiple comma-separated return values are automatically
    # packaged into a TUPLE by Python.
    return len(args), "Success"


# ------------------------------------------------------------
# 1. Calling a function with one positional argument
# ------------------------------------------------------------

# The single argument "search" is collected into a one-element tuple.
# Internally: args = ("search",)
register_tools("search")


# ------------------------------------------------------------
# 2. Capturing the function's returned values
# ------------------------------------------------------------

# Three positional arguments are collected into args.
# The function returns a tuple: (3, "Success").
#
# The complete returned tuple is assigned to output.
output = register_tools("search", "retrieve", "summarize")

# Display the returned tuple.
print("return output:", output)


# ------------------------------------------------------------
# 3. Unpacking multiple return values
# ------------------------------------------------------------

# Python returns: (3, "Success")
#
# Tuple unpacking assigns each returned element to its corresponding
# variable, in order:
# output1 = 3
# output2 = "Success"
#
# The number of receiving variables must match the number of
# returned elements when using ordinary unpacking.
output1, output2 = register_tools(
    "search", "retrieve", "summarize"
)

print("return output:", output1, output2)


# ------------------------------------------------------------
# 4. Calling a function without positional arguments
# ------------------------------------------------------------

# No positional arguments are supplied.
# Python creates an empty tuple: args = ()
# len(args) = 0
# The for loop executes zero times.
# The function still returns (0, "Success").
register_tools()


## First class function | passing function as argument

def search_tool():
    print("tool name : Search")

def summarize_tool():
    print("tool name : Summarize")

def execute_tool(func_name):
    func_name()

# calling search_tool via execute_tool

#1. assigning function to a variable
x=search_tool

#2. passing function as argument
execute_tool(x)
execute_tool(summarize_tool)

#check if an object is callable as a function using built-in callable() function

print(callable(search_tool))
print(callable(search_tool()))

#3. returning a function from another function

def get_agent_tool():
    def execute_search():
        print("search tool executed")

    return execute_search

func_obj=get_agent_tool()
# call the actaul function execute_search corresponding to object func_obj
func_obj()

## closure in function | variables in outer function which are used in inner function will still be made availble to inner function

def get_agent_tool():
    tool="search"

    def search_func():
        print("tool used:",tool)

    return search_func

closure_func_obj=get_agent_tool()
closure_func_obj()

# decorators | basic

def execute_with_logging(func_name):
    def wrapper_func():
        print("Start | service execution")
        func_name()
        print("End | service execution")
    return wrapper_func

def search_tool():
    print("Executing search : basic syntax")

enhanced_search_tool=execute_with_logging(search_tool)
enhanced_search_tool()

# decorator | with @ syntax

def execute_with_logging(func_name):
    def wrapper_func():
        print("Start | service execution")
        func_name()
        print("End | service execution")
    return wrapper_func

@execute_with_logging
def search_tool():
    print("Executing search : with @ syntax")   

search_tool()

# decorator with args

def execute_with_logging(func_name):
    def wrapper_func(*args,**kwargs):
        print("Start | service execution")
        func_name(*args,**kwargs)
        print("End | service execution")
    return wrapper_func

@execute_with_logging
def search_tool(tool_name, tool_func):
    print("Executing search : with toolname:", tool_name, "and tool func:", tool_func)   

search_tool("recurssive", tool_func="recurrive search")

# decorator with return

def execute_with_logging(func_name):
    def wrapper_func(*args,**kwargs):
        print("Start | service execution")
        func_return=func_name(*args,**kwargs)
        print("End | service execution")
        return func_return
    return wrapper_func

@execute_with_logging
def search_tool(tool_name, tool_func):
    print("Executing search : with toolname:", tool_name, "and tool func:", tool_func) 
    return "success"  

enhanced_return=search_tool("recurssive", tool_func="recurrive search")
print("return statment from enhanced search tool:", enhanced_return)

# decorators with @wraps(func_name) --maintains the original function metadata

from functools import wraps

def execute_with_logging(func_name):

    @wraps(func_name)
    def wrapper_func(*args,**kwargs):
        print("Start | service execution")
        func_return=func_name(*args,**kwargs)
        print("End | service execution")
        return func_return
    return wrapper_func

@execute_with_logging
def search_tool(tool_name, tool_func):
    print("Executing search : with toolname:", tool_name, "and tool func:", tool_func) 
    return "success"  

enhanced_return=search_tool("recurssive", tool_func="recurrive search")
print("return statment from enhanced search tool:", enhanced_return)
print("printing metadata from original with functools.wrap:",search_tool.__name__)

## TODO || decorator with decor arguments and decorator factory
## TODO || Nested decorator


## lambda function | lambda parameters: expression

## 1. simple lambda
lambda_output=lambda num: num*num
print("lambda function output:",lambda_output(5))

## 2. lambda sort
tools=["search","retrive","summarize","print"]

tools.sort(key=lambda tool:len(tool))
print("sorted tools:",tools)

## 3. lambda filter
scores = [45, 78, 90, 32, 88, 56, 95]

scores=list(filter(lambda score: score%2==0, scores))
print("even digits:", scores)

##type hint

def calculate_sum(num1:int,num2:int, num_list:list[int])->int:
    num=num1+num2+num_list[0]
    return num

output=calculate_sum(1,2,[1,2])
print("output:",output,"type:",type(output))
## its not necessary that same datatype to be use, typedef is info to viewers and not to interpretor.
output_float=calculate_sum(1.2,3.1,[1.2,3.4])
print("output_float:",output_float,"type:",type(output_float))

## docstring 

def search():
    """A docstring is a string literal placed as the first statement in a module, class or function. It documents the purpose and intended use of that object."""
    print("docstring service print")

search()

## global, local, nonlocal variable

username="global_Tej"

def global_nonlocal():
    global username
    print("username in main service before changing global:",username)
    username="local_Tej"
    print("username in main service after changing global:",username)
    password="12345"

    def inner_service():
        nonlocal password
        print("password in inner service before changing non_local:",password)
        password="3333"
        print("password in inner service after changing non_local:",password)

    inner_service()


global_nonlocal()