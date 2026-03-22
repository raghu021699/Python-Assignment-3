#Task 11 
x = 1 
while x <= 20: 
    print(x, end=" ") 
    x += 1 
print() 
 
#Task 12 
number=5 
fac=1 
while number > 0: 
    fac=number*fac 
    number -= 1 
 
print(fac, end=" ") 
print() 
 
#Task 13 
num = 123 
mun = 0 
print("Number : ", num) 
while num > 0: 
    digit = num % 10 
    mun = mun * 10 + digit 
    num = num // 10 
print("Reversed number:", mun) 
 
#Task 14 
num=123 
count = 0 
while num > 0: 
    count+=1 
    num = num // 10 
 
print(count) 
 
#Task 15 
while (True): 
    x=input("Enter a value: ") 
    if x == "stop": 
        break