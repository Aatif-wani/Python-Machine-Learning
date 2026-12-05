# # range(start,stop,step)
counter =1
while counter <=5:
        print("APna collage")
        counter +=1
print("End of code")
############################################################

for i in range(2,11,2):
        print(i)
############################################################

for i in range(3,51,3):
        print(i)
        if(i == 21):
            break
############################################################

for i in range(1,21,2):
       print(i)    
for i in range(57,571,57): 
       print(i)   
############################################################
       
for i in range(3,51,3):
       if i==15:
              continue
       print(i)
############################################################
# a = int(input("Enter one number:"))       
# b = int(input("Enter 2nd number:"))
# for i in range(1,1001):
       
#        if i%a==0 and i%b==0:
#               print(i)
#               break
############################################################ LIST:
marks =[98,99,97,90,93]
print(marks[-3:]) 
print(marks[-3:-1])  
print(marks[:3])  

marks.append(60)
print(marks)
marks.insert(0,40)
print(marks)
print(97 in marks)
############################################################ TUPLE--Imuatible:
games = (1, 9, 8, 0, 8)
print(games[3])
print(games.index(0),games.count(8))

############################################################ SET:UNIQUES item collection
sport = {1, 2, 3, 4, 5, 4} #since len = 6
print(len(sport))  #but 5 since 4 duplicate

############################################################ DICT:
pointer ={"Maths" :9,"EDC" : 7,"lab" : {1 : 8 , 2 : 9, 3 : 10}}
print(pointer["lab"])
for m in pointer:
       print(m, pointer[m])
pairs = list(pointer.items()) ##returns in tuples that is inside a list
print(pairs[2])
pointer["lab"] = 9

########################################################### EX:5:
row = [101, 105, 102, 101, 108, 105, 110]
unique_row =set(row)
print("the unique rows are", unique_row)

###############################################
for i in row:
       if row.count(i) == 1:
              print(i)
       
Employee_ID = (101, 102 , 103)
Employee_name =("Alice", "Bob", "Charie")
Salary =(50000, 65000, 45000)

a = int(input("Enter Employee id :"))
print( a in Employee_ID)
####################################
employee =[
    (101, "Alice", 50000),
    (102, "Bob", 65000),
    (103, "Charlie", 45000)
]
a = int(input("Enter Employee id :"))
b = False
for i in employee:
       employee_id = i[0]
       if a == employee_id:
              print("--------------------EMployee found-------------------")
              print("---->Employee_ID:",employee_id)
              print("---->EMployee name:",i[1])
              print("---->Employee salary:",i[2])
              b = True
              break
       if b == False:
              print("Employee not found")
########################################################
import random
print(random.randint(10,20))

#######################################number of Vowels:
s = input("Enter the string:")
s =  s.lower()

count = 0
for i in s:
    if i == 'a' or i == 'e' or i=='i' or i =='o' or i == 'u':
        count += 1
print(count)   
     
###########################################
# def prime():
n = int(input("ENTER the number:"))  
if(n <= 1):
       print("The number is neither prime nor non-prime")
else:

       for i in range(2,n):
              if(n%i == 0):
                     print("the number is composite")
                     break
              else:
                     print("the number is prime")
              
               
#######################################################################
def avg(marks):
       avg = sum(marks) / len(marks)
       return avg

s_marks = [90, 91, 92, 93]
result = avg(s_marks)
print("average marks:", result)

 
        
