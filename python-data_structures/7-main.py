#!/usr/bin/python3
def add_tuple(tuple_a, tuple_b):
    value_a0 = tuple_a[0] if len(tuple_a) >= 1 else 0
    value_a1 = tuple_a[1] if len(tuple_a) > 1 else 0
    value_b0 = tuple_b[0] if len(tuple_b) >= 1 else 0
    value_b1 = tuple_b[1] if len(tuple_b) > 1 else 0

    summ = (value_a0 + value_b0, value_a1 + value_b1) 
    return summ


tuple_a = (1, 89)
tuple_b = (88, 11)
new_tuple = add_tuple(tuple_a, tuple_b)
print(new_tuple)

print(add_tuple(tuple_a, (1, )))
print(add_tuple(tuple_a, ()))

# (89, 100)
# (2, 89)
# (1, 89)
