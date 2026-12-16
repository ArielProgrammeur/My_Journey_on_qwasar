def my_roman_numerals_converter(number):
    roman_numerals = [(1000, "M"),(900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    result = []
    for value, symbol in roman_numerals:
        while number >= value:
            result.append(symbol)
            number -= value

    return "".join(result)

# print(my_roman_numerals_converter(15))