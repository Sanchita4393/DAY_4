# To remove duplicate charecters
# name = "prasant"
# output = prasnt

name = "prasant"
newname=''
for i in name:
    if i not in newname:
        newname +=i
print("Name: ",name)
print("New Name: ",newname)
