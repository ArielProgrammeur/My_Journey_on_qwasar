def my_data_process(param_1):
    if not param_1:
        return "{}"
    out_columns = {"FirstName", "LastName", "UserName", "Coffee Quantity"}
    header_cols = param_1[0].split(",")

    kept_columns = []
    for idx, col_name in enumerate(header_cols):
        if col_name not in out_columns:
            kept_columns.append((idx, col_name))

    group = {}

    for _, col_name in kept_columns:
        group[col_name] = {}

    for row in param_1[1:]:
        values = row.split(",")
        for idx, col_name in kept_columns:
            val = values[idx]
            if val not in group[col_name]:
                group[col_name][val] = 0
            group[col_name][val] += 1

    foramtted = str(group).replace(", ", ",").replace(": ", ":").replace("'", '"')
    return foramtted

#example = ["Gender,FirstName,LastName,UserName,Email,Age,City,Device,Coffee Quantity,Order At", "Male,Carl,Wilderman,carl,yahoo.com,21->40,Seattle,Safari iPhone,2,afternoon", "Male,Marvin,Lind,marvin,hotmail.com,66->99,Detroit,Chrome Android,2,afternoon", "Female,Shanelle,Marquardt,shanelle,hotmail.com,21->40,Las Vegas,Chrome,1,afternoon", "Female,Lavonne,Romaguera,lavonne,yahoo.com,66->99,Seattle,Chrome,2,morning", "Male,Derick,McLaughlin,derick,hotmail.com,41->65,Chicago,Chrome Android,1,afternoon"]
#print(my_data_process(example))