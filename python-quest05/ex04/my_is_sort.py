def my_is_sort(param_1):
    ascending = True
    descending = True
    for i in range(len(param_1)-1):
        if param_1[i] > param_1[i +1]:
            ascending = False
        if param_1[i] < param_1[i + 1]:
            descending = False
    return ascending or descending

#print(my_is_sort([4, 7, 0, 3]))