#data types

age_int=23
name_str="John"
exp_float=12.3
complex_num=3+4j
isValid=True
none_value=None


print(f"age:{age_int},type:{type(age_int)}")
print(f"name:{name_str}, type:{type(name_str)}")
print(f"experience:{exp_float},type:{type(exp_float)}")
print(f"complex real:{complex_num.real},complex imaginary:{complex_num.imag}")
print(f"boolean value isValid: {isValid}, type:{type(isValid)}")
print(f"the none value is :{none_value}")

if none_value is None:
    print("value is None")
else:
    print("value is not None")

#type conversion
age_str=str(age_int)
print(f"age in string:{age_str}, type:{type(age_str)}")

#boolean operator
print(f"bollean operator greater than : {age_int>50}")
print(f"bollean operator greater than : {age_int>=50}")
print(f"bollean operator greater than : {age_int<50}")
print(f"bollean operator greater than : {age_int<=50}")
print(f"bollean operator greater than : {age_int==50}")
print(f"bollean operator greater than : {age_int!=50}")

#boolean logical operations

is_auth=True
is_valid=True

print(f"boolean and: {is_auth and is_valid}")
print(f"boolean OR: {is_auth or is_valid}")
print(f"bollean NOT: {not(is_auth)}")

#int numeric calculations

a=10
b=20

print(f"add:{a+b},subtract:{a-b},multiply:{a*b},divide:{a/b},rounded_divide:{a//b},reminder:{a%b}")

#float numeric calculations

c=0.1
d=0.2

print(f"add:{c+d},subtract:{c-d},multiply:{c*d},divide:{c/d},floor_divide:{c//d},reminder:{c%d}")

f=c+d

print(f"equate floating values:{f==0.3}")

values=[False, 0, 0.0, {}, "", [], "test", None]
for value in values:
    print(f"value:{value}, type:{type(value)}, bollean value:{bool(value)}")