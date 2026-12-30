#!/usr/bin/python3

def uniq_add(my_list):
    l = []
    for i in my_list:
        if l.count(i) == 0:
            l.append(i)
    return sum(l)

