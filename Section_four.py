#Task 21 
String = "hello world" 
count = 0 
 
for x in String: 
    count += 1 
print(count) 
 
#Task 22 
String = "raghu narayanan" 
count = 0 
 
for x in String: 
    if x in ("a","e","i","o","u"): 
        count += 1 
print("Vowels :",count) 
 
#Task 23 
String = "raghu narayanan" 
count = 0 
 
for x in String: 
    if x not in ("a","e","i","o","u"): 
        count += 1 
print("Consonants: ",count) 
 
#Task 24 
string = "python" 
reverse = "" 
i = len(string) - 1 
while i >= 0: 
    reverse += string[i] 
    i -= 1 
print(reverse) 
 
#Task 25 
str = "madam" 
i = 0 
j = len(str) - 1 
res = True 
while i < j: 
    if str[i] != str[j]: 
res = False 
break 
i += 1 
j -= 1 
if res: 
print("Palindrome") 
else: 
print("Not Palindrome")