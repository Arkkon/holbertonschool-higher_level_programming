#!/usr/bin/python3
def no_c(abc):
    new_string = ""

    for i in abc:
        if i.lower() != 'c':
            new_string += i

    return new_string
