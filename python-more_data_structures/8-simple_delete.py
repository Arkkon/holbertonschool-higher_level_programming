#!/usr/bin/python3
print_sorted_dictionary = \
    __import__('6-print_sorted_dictionary').print_sorted_dictionary


def simple_delete(dict, word):
    removed = dict
    if word in dict:
        del removed[word]
    return removed
