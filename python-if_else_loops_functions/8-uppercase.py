#!/usr/bin/python3
def uppercase(word):
    ll = []
    for i in word:
        if ord(i) >= 97 and ord(i) <= 122:
            ll.append(chr(ord(i) - 32))
        else:
            ll.append(i)
    print("{}".format("".join(ll)))


uppercase("best")
uppercase("Best School 98 Battery street")