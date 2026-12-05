####### LECTURE 3

movie = []

for i in range(1,4):
        print(i,end=".")
        a = input("Enter the name of the fav movie:")
        movie.append(a)
        print(movie)
        
#############################palindrome list
num =[1, 2, 3, 2, 1]
rim = num.copy()
rim.reverse()
check = True
for i in range(len(num)):

    if( num[i] != rim[i] ):

        check = False
        break
if(check):
    print("The string is  plaindrome")
else:
    print("The string is not palindrome")
##or slicing list[start:stop;step]
if num == num[ : :-1]:
    print("Palindrome")
else:
    print("Not palindrome")    
 