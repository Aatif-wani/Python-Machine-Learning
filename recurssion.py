marks =[90, 91, 98, 99, 90 ]
def ele(marks , indx = 0):
    if (len(marks) == indx):
        return 
    print(marks[indx])
    ele[marks, indx + 1]
print(ele(marks))