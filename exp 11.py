# Check for Anagram
string1 = input("Enter a string 1:  ")
string2 = input("Enter a string 2:  ")

count1= 0
count2= 0

for i in string1:
    count1 += count1
for i in string2:
    count2 += count2
if count2 == count2 :
    print("ANAGRAM")
else:
    print("NOT ANAGRAM")