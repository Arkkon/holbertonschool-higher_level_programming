#!/usr/bin/python3
def divisible_by_2(my_list):
    booly = []
    for i in my_list:
        if i % 2 == 0:
            booly.append(True)
        else:
            booly.append(False)
    return booly
