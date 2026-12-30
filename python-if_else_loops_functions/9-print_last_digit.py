#!/usr/bin/env python3
def print_last_digit(num):
    print(abs(num)%10, end='')
    return abs(num)%10 


print_last_digit(98)
print_last_digit(0)
r = print_last_digit(-1024)
print(r)
