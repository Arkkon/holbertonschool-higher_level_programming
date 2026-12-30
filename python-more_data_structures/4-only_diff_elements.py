#!/usr/bin/python3

def only_diff_elements(set_1, set_2):
    combined = set_1 | set_2
    ss = set()
    for i in combined:
        if i not in set_1 or i not in set_2:
            ss.add(i)
    return ss
