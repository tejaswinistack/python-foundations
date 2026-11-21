# Experiment 1: Aliasing

a=[10,20]
b=a

print(f"value of a:{a} and identifier of a:{id(a)}")
print(f"value of b:{b} and identifier of b:{id(b)}")

print(f"== funation usage(variefies if both has same values, id could be different):{a==b}")
print(f"is usage(verifies if both have same id/refernece): {a is b}")

# Experiment 2: Independent objects

#though same values but both are defined 
#independently so both will have a different id placeholder

a=[10,20]
b=[10,20]

print(f"== funation usage(variefies if both has same values, id could be different):{a==b}")
print(f"is usage(verifies if both have same id/refernece): {a is b}")

#Experiment 3: Mutation & Rebinding

#Mutation

original=[10,20]
orig_alias=original
orig_alias.append(30)

print(f"original list:{original}, ID of original:{id(original)}")
print(f"orig_alias list:{orig_alias}, ID of orig_alias:{id(orig_alias)}")

#Rebinding

orig_alias=[100,200]

print(f"original list:{original}, ID of original:{id(original)}")
print(f"orig_alias list:{orig_alias}, ID of orig_alias:{id(orig_alias)}")

print(f"comaring both with ==:{original==orig_alias}")
print(f"comparing both with 'is':{original is orig_alias}")

#Experiment 4: Mutable and Immutable objects

#Immutable String and int test

text_a="Python"
text_b=text_a
text_b+="programming"

num_a=100
num_b=num_a
num_b+=50

print(f"text_a value:{text_a} and id:{id(text_a)}")
print(f"text_b value:{text_b} and id:{id(text_b)}")
print(f"num_a value:{num_a} and id:{id(num_a)}")
print(f"num_b value:{num_b} and id:{id(num_b)}")


#Experiment 5 : shallow and deep copy

import copy

original = [
    ["Python", "Java"],
    ["GPT", "Claude"]
]

# Shallow copy: new outer list, shared inner lists
shallow=copy.copy(original)

# Deep copy: new outer list and independently copied inner lists
deep=copy.deepcopy(original)

print(f"original list:{original} and id of outer original:{id(original)} and id of inner 0 original:{id(original[0])}")
print(f"shallow list:{shallow} and id of outer shallow:{id(shallow)} and id of inner 0 shallow:{id(shallow[0])}")
print(f"deep list:{deep} and id of outer deep:{id(deep)} and id of inner 0 deep:{id(deep[0])}")

shallow[0][0]="C++"
deep[0][0]="Cprogram"
shallow.append(["a,b"])
deep.append(["c","d"])

print(f"original list:{original} and id of outer original:{id(original)} and id of inner 0 original:{id(original[0])}")
print(f"shallow list:{shallow} and id of outer shallow:{id(shallow)} and id of inner 0 shallow:{id(shallow[0])}")
print(f"deep list:{deep} and id of outer deep:{id(deep)} and id of inner 0 deep:{id(deep[0])}")

#Experiment 6 : function args and references

def update_chat_history(history):
    history.append("update message")
    history=["Reset history"]
    history.append("another message")
    print("Local history:", history)


chat_conversation=["new message"]

update_chat_history(chat_conversation)

print(f"original conversation:{chat_conversation}")


