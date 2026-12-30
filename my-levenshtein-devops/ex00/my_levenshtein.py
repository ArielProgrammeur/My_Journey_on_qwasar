def my_levenshtein(param_1, param_2):
    if len(param_1) != len(param_2):
        return -1

    far = 0
    for c1, c2 in zip(param_1, param_2):
        if c1 != c2:
            far += 1
    return far

#print(my_levenshtein("GGACTGA", "GGACTGA"))