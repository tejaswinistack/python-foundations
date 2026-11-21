from utilities.calculator import add_num

print("This is the main service")

cal_result=add_num(3,4)
print("add num result from utility module:",cal_result)


import utilities
import sys

print("Package name:", utilities.__name__)
print("Package file:", utilities.__file__)
print("Package path:", utilities.__path__)

print("Is utilities cached:", "utilities" in sys.modules)

import importlib.util

spec = importlib.util.find_spec("utilities")

print("Utilities spec:", spec)
print("Origin:", spec.origin)
print("Locations:", spec.submodule_search_locations)