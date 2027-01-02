#!/usr/bin/python3
print_sorted_dictionary = \
    __import__('6-print_sorted_dictionary').print_sorted_dictionary


def multiply_by_2(dict):
    new = dict.copy()
    for key in dict:
        new[key] = dict[key] * 2
    return new
