def my_array_uniq(param_1):
    unique = []
    seen = set()

    for number in param_1:
        if number not in seen:
            seen.add(number)
            unique.append(number)
    return unique

# print(my_array_uniq([1,1,1,2,2,3,5,7]))