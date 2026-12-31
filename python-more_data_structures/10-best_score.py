#!/usr/bin/python3
def best_score(dic):
    if dic is not None and len(dic) > 0:
        return max(dic.key())
    else:
        return None

