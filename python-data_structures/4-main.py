#!/usr/bin/python3
def new_in_list(my_list, idx, new_element):
    a = my_list.copy()
    if idx < 0 or idx >= len(my_list):
        return None 
    else:
        a[idx] = new_element
    return a

my_list = [1, 2, 3, 4, 5]
idx = 3
new_element = 9
new_list = new_in_list(my_list, idx, new_element)

print(new_list)
print(my_list)

# guillaume@ubuntu:~/$ ./4-main.py
# [1, 2, 3, 9, 5]
# [1, 2, 3, 4, 5]