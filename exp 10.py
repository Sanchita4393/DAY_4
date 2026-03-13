#check whether palindrome or not
name = input("Enter a name ")
if name == name[::-1]:
    print("The name is palindrome")
else:
    print("The name is not palindrome")