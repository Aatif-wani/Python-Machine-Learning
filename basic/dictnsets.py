#----------------DICT------------------
# store key:value pairs , unordered, mutable, don't allow duplicate keys 

dic = {"table":["a piece of furniture", "list of facts and figures" ], 
       "cat" : "a samll animal"
       }


#--------------------we can store tuples in sets 
##---------------------------since lists and dict are mutable can't be stored in sets
################### sets:unordered, unique , elements must be immutable
cla ={"python",  "java", "javascript",  "java",   "python",   "java",  "C++", 
         "C" 
        }
print(len(cla))
#------------
marks = {}
for i in range(1,4):
    print(i, end=".")
    b = input ("Enter the suject name:")
    a = input("Enter the marks of the subject:")
    marks.update({b : a})
print(marks)


# ----------------
# empty set is created as while as dictionary empty is created as dict= {}
empty_set =set()
seperate = {("int", 9), ("float", 9.0)}
print(len(seperate))


