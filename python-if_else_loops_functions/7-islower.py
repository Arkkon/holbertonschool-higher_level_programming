#!/usr/bin/python3
def islower(letter):
    if ord(letter) >= 97 and ord(letter) <= 122:
        return True
    elif ord(letter) >= 65 and ord(letter) <= 90:
        return False

print("a is {}".format("lower" if islower("a") else "upper"))
print("H is {}".format("lower" if islower("H") else "upper"))
print("A is {}".format("lower" if islower("A") else "upper"))
