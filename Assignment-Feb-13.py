# 1. The function accepts two positive integers ‘r’ and ‘unit’ and 
# a positive integer array ‘arr’ of size ‘n’ as its argument ‘r’ represents 
# the number of rats present in an area, ‘unit’ is the amount of food each
# rat consumes and each ith element of array ‘arr’ represents the amount of
# food present in ‘i+1’ house number, where 0 <= i
# Note:
# Return -1 if the array is null
# Return 0 if the total amount of food from all houses is not sufficient for all the rats.
# Computed values lie within the integer range.

r=int(input("Enter no. of rats:"))
unit=int(input("Enter units of food for each rat:"))
n=int(input("Enter no. of houses:"))
arr=list(map(int,input("Enter food units in houses separated by space:").split()))

food_req=r*unit
food_contained=0
houses=0
if arr is None or n==0:
    print(-1)
else:
    for i in range(n):
        food_contained+=arr[i]
        houses+=1
        if food_req<=food_contained:
            print(houses)
            break
    else: # for-else  because 1st cond 1st house is insufficient then enter in to else (if else return under if)
        print(0) 

# OUTPUT:
# Enter no. of rats:5
# Enter units of food for each rat:2
# Enter no. of houses:6
# Enter food units in houses separated by space:4 2 5 3 2 1
# 3


# 2. check whether the string is palindrome or not

str1=input("Enter a string :").lower()
p1=0
p2=len(str1)-1
f=0
while p1<=p2:
    if str1[p1]==str1[p2]:
        p1+=1
        p2-=1
    else:
        f=1
        print("Not a Palindrome")
        break
if f==0:
    print("Palidrome")

# OUTPUT:
# Enter a string :Racecar
# Palidrome
            