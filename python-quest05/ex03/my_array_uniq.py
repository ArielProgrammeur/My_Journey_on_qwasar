def my_array_uniq(param_1):
    unique = []
    memory = set()

    for i in param_1:
        if i not in memory:
            memory.add(i)
            unique.append(i)
    return unique

#print(my_array_uniq([1, 1, 1, 2, 3, 4, 1]))
        