def my_csv_parser(param_1, param_2):
    result = []
    if not param_1:
        return result
    lines = param_1.split("\n")

    for line in lines:
        if line == "":
            continue
        columns = line.split(param_2)
        result.append(columns)
    return result

# print(my_csv_parser("a,b,c,d\n1,2,3,4\n", ";"))