import datetime

def _transform_email(email):
    if "@" in email:
        return email.split("@", 1)[1]
    return email

def _transform_age(ages):
    age = int(ages)
    if 1 <= age <= 20:
        return "1->20"
    if 21 <= age <= 40:
        return "21->40"
    if 41 <= age <= 65:
        return "41->65"
    return "66->99"

def _transform_order_at(order_str):
    dat = datetime.datetime.strptime(order_str.strip(), "%Y-%m-%d %H:%M:%S")
    hour = dat.hour
    if 6 <= hour <= 11:
        return "morning"
    if 12 <= hour <= 17:
        return "afternoon"
    return "evening"

def my_data_transform(param_1):
    if not param_1:
        return []

    lines = [line for line in param_1.split("\n") if line != ""]
    if not lines:
        return []

    header = lines[0]
    col = header.split(",")
    email_idx = col.index("Email")
    age_idx = col.index("Age")
    order_idx = col.index("Order At")
    result = [header]

    for line in lines[1:]:
        parts = line.split(",")
        parts[email_idx] = _transform_email(parts[email_idx])
        parts[age_idx] = _transform_age(parts[age_idx])
        parts[order_idx] = _transform_order_at(parts[order_idx])
        result.append(",".join(parts))
    return result