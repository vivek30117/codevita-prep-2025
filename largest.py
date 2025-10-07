n = int(input("enter range of numbers : "))#take input from user
arr = list(map(int,input("enter numbers : ").split()))#take input from user
larg=0#initialize largest number to 0
for i in arr:#iterate through the array
    if i > larg:#check if the number is greater than the largest number
        larg = i#update the largest number
        larg = i
print(larg)#print the largest number    