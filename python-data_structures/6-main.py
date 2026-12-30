#!/usr/bin/python3
# print_matrix_integer = __import__('6-print_matrix_integer').print_matrix_integer

def print_matrix_integer(matrix = []):
    if len(matrix) == 0:
        print('')
    else:
        for row in matrix:      
            for number in row:
                print(number, end=' ')
            print()
                
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print_matrix_integer(matrix)
print("--")
print_matrix_integer()

# guillaume@ubuntu:~/$ ./6-main.py | cat -e
# 1 2 3$
# 4 5 6$
# 7 8 9$