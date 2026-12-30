#!/usr/bin/python3
def delete_at(my_list, idx):
    a = []
    b = my_list.copy()

    if idx < 0 or idx >= len(b):
        return my_list
    else:
        for i in range (0, len(b)):
            if i != idx:
                a.append(my_list[i])
    
        return a
