def my_levenshtein(param_1, param_2):
    if len(param_1) != len(param_2):
        return -1

    value = 0
    for i, j in zip(param_1, param_2):
        if i != j:
            value += 1

    return value

# print(my_levenshtein("accaggg", "actatgg"))