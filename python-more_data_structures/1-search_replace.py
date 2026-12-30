#!/usr/bin/python3
def search_replace(my_list, search, replace):
    oldy = my_list.copy()
    for i in range(0, len(oldy)):
        if oldy[i] == search:
            oldy[i] = replace
    return oldy
