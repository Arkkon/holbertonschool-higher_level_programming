#!/usr/bin/python3
def replace_in_list(my_list, idx, new_element):
    a = my_list
    b = my_list.copy()
    
    if idx < 0:
        return b
    
    if idx >= len(my_list):
        return b

    else:
        a[idx] = new_element
    
    return a 


my_list = [1, 2, 3, 4, 5]
idx = 3
new_element = 9
new_list = replace_in_list(my_list, idx, new_element)

print(new_list)
print(my_list)

# [1, 2, 3, 9, 5]
# [1, 2, 3, 9, 5]
