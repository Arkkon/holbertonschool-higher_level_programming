#!/usr/bin/python3
from sys import argv
argv = argv[1:]

if __name__ == "__main__":
    s = 0
    for i in argv:
        s += int(i)
    print(s)
