def my_data_process(param_1):
    if not param_1:
        return "{}"
    exc_col = {"FirstName", "LastName", "UserName", "Coffee Quantity"}
    head_col = param_1[0].split(",")
    kept_col = []

    for index, col_name in enumerate(head_col):
        if col_name not in exc_col:
            kept_col.append((index, col_name))
    group = {}

    for _, col_name in kept_col:
        group[col_name] = {}

    for row in param_1[1:]:
        values = row.split(",")
        for index, col_name in kept_col:
            val = values[index]
            if val not in group[col_name]:
                group[col_name][val] = 0
            group[col_name][val] += 1
    formatted = str(group).replace(", ", ",").replace(": ", ":").replace("'", '"')
    return formatted