import datetime

def _email_transform(email):
    if "@" in email:
        return email.split("@", 1)[1]
    return email

def _age_transform(age_str):
    age = int(age_str)
    if 1<= age <= 20:
        return "1->20"
    if 21 <= age <= 40:
        return "21->40"
    if 41 <= age <= 65:
        return "41->65"
    return "66->99"

def _date_transform(order_str):
    dte = datetime.datetime.strptime(order_str.strip(), "%Y-%m-%d %H:%M:%S")
    hour = dte.hour
    if 6 <= hour <= 11:
        return "morning"
    if 12 <= hour <= 17:
        return "afternoon"
    return "evening"

def my_data_transform(param_1):
    if not param_1:
        return []
    raw_lines = param_1.split("\n")
    lines = []
    for line in raw_lines:
        if line != "":
            lines.append(line)
    if not lines:
        return  []
    header = lines[0]
    columns = header.split(",")
    email_idx = columns.index("Email")
    age_idx = columns.index("Age")
    order_idx = columns.index("Order At")

    result = [header]

    for line in lines[1:]:
        parts = line.split(",")
        parts[email_idx] = _email_transform(parts[email_idx])
        parts[age_idx] = _age_transform(parts[age_idx])
        parts[order_idx] = _date_transform(parts[order_idx])
        result.append(",".join(parts))
    return result

# example = "Gender,FirstName,LastName,UserName,Email,Age,City,Device,Coffee Quantity,Order At\nMale,Carl,Wilderman,carl,wilderman_carl@yahoo.com,29,Seattle,Safari iPhone,2,2020-03-06 16:37:56\nMale,Marvin,Lind,marvin,marvin_lind@hotmail.com,77,Detroit,Chrome Android,2,2020-03-02 13:55:51\nFemale,Shanelle,Marquardt,shanelle,marquardt.shanelle@hotmail.com,21,Las Vegas,Chrome,1,2020-03-05 17:53:05\nFemale,Lavonne,Romaguera,lavonne,romaguera.lavonne@yahoo.com,81,Seattle,Chrome,2,2020-03-04 10:33:53\nMale,Derick,McLaughlin,derick,mclaughlin.derick@hotmail.com,47,Chicago,Chrome Android,1,2020-03-05 15:19:48\n"
# print(my_data_transform(example))