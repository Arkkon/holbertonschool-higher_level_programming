#!/usr/bin/python3
from sys import argv

if __name__ == "__main__":
    say = len(argv) - 1
    argv = argv[1:]
    if say == 0:
        print("0 arguments.")

    elif say == 1:
        print("1 argument:")
        print("{}: {}".format(1, argv[0]))

    else:
        print("{} arguments:".format(say))
        for i in range(0, len(argv)):
            print("{}: {}".format(i + 1, argv[i]))
