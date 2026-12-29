def my_csv_parser(param_1, param_2):
    if not param_1:
        return []
    
    rows = []
    lines = param_1.split("\n")
    for line in lines:
        if line == "":
            continue
        col = line.split(param_2)
        rows.append(col)

    return rows

#print(my_csv_parser("a,b,c,e\n1,2,3,4\n", ","))