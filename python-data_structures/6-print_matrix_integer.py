#!/usr/bin/python3

def print_matrix_integer(matrix=[]):
    if len(matrix) == 0:
        print('')
    else:
        for row in matrix:
            for i in range(len(row)):
                print("{:d}".format(row[i]), end='')
                if i < len(row) - 1:
                    print(" ", end='')
            print()
