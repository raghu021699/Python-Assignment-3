#Task 1 
for x in range (1,51): 
    print(x,end=" ") 
 
print() #prints new line 
 
#Task 2 
for x in range(1,101): 
    if x % 2 == 0: 
        print(x,end=" ") 
 
print() #prints new line 
 
#Task 3 
for x in range(1,101): 
    if x % 2 != 0: 
        print(x,end=" ") 
 
print() #prints new line 
 
#Task 4 
for x in range(1,71): 
    if x % 7 == 0: 
        print(x,end=" ") 
 
print() #prints new line 
#Task 5 
sum_value =0 
for x in range(1,101): 
    sum_value += x 
print(sum_value) 
 
#Task 6 
for x in range(50,0,-1): 
    print(x,end=" ") 
 
print() 
#Task 7 
num=0 
for x in range(1,101): 
    if x % 3 == 0: 
        num += 1 
print(num) 
 
#Task 8 
for x in range(1,11): 
    print(x**2,end=" ") 
 
print() 
 
#Task 9 
for x in range(1,11): 
    print(x**3,end=" ") 
 
print() 
 
#Task 10 
n=int(input("Enter a number : ")) 
for x in range(1,n+1): 
    print(x,end=" ")