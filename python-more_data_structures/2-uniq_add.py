#!/usr/bin/python3

def uniq_add(my_list):
    ll = []
    for i in my_list:
        if ll.count(i) == 0:
            ll.append(i)
    return sum(ll)
