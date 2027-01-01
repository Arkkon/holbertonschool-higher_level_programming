#!/usr/bin/python3
def roman_to_int(roman_number):
    if not isinstance(roman_number, str):
        return 0
    letters = "IVXLCDM"
    roman = {
        "I": 1, "V": 5, "X": 10,
        "L": 50, "C": 100, "D": 500, "M": 1000
    }

    result = 0

    if roman_number is None:
        return 0

    for letter in roman_number:
        if letter not in letters:
            return 0

    for i in range(len(roman_number)):
        current = roman[roman_number[i]]

        if i + 1 < len(roman_number):
            next_value = roman[roman_number[i + 1]]

            if current < next_value:
                result -= current
            else:
                result += current
        else:
            result += current

    return result
