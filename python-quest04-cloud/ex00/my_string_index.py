def my_string_index(param_1, param_2):
    for i in range (len(param_1)):
        if param_1[i] == param_2:
            return i
    return -1

#print(my_string_index("hello", "l"))