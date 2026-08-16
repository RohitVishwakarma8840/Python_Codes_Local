# write a program to check for palindrome 
# in a list 
 
list = [1,4,3,2,1]
n = len(list)

copy_list = list.copy()

copy_list.reverse()

if list==copy_list:
    print("The list is a palindrome")
else:
    print("the list is not a palindrome")

