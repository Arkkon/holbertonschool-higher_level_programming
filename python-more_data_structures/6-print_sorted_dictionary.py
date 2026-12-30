#!/usr/bin/python3

def print_sorted_dictionary(dict):
    for keys in sorted(dict):
        print("{}: {}".format(keys, dict[keys]))
