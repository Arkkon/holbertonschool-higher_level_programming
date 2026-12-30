#!/usr/bin/python3
def new_in_list(my_list, idx, new_element):
    a = my_list.copy()
    if idx < 0 or idx >= len(my_list):
        return None 
    else:
        a[idx] = new_element
    return a
