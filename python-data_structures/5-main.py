#!/usr/bin/python3


def no_c(abc):
    new_string = ""

    for i in abc:
        if i.lower() != 'c':
            new_string += i

    return new_string
        
print(no_c("Best School"))
print(no_c("Chicago"))
print(no_c("C is fun!"))


# Best Shool
# hiago
#  is fun!