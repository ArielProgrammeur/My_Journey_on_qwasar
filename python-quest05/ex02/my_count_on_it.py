def my_count_on_it(param_1):
    counter = []
    for item in range(len(param_1)):
        counter.append(len(param_1[item]))
    return counter

#print(my_count_on_it(["This", "is", "the", "way"]))