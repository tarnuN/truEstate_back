def build_filters(p):
    filters = []
    values = []

    # 🔍 Search text (name OR phone)
    if p.get("search"):
        filters.append("(customer_name LIKE ? OR phone_number LIKE ?)")
        values += [f"%{p['search']}%", f"%{p['search']}%"]

    # 🌍 Multi-select filters
    mapping = {
        "customer_region": "customer_region",
        "gender": "gender",
        "product_category": "product_category",
        "payment_method": "payment_method",
    }
    for key, column in mapping.items():
        if p.get(key):
            items = p[key].split(",")
            placeholders = ",".join(["?"] * len(items))
            filters.append(f"{column} IN ({placeholders})")
            values += items

    # 🏷 Tags (special handling — contains, not IN)
    if p.get("tags"):
        filters.append("tags LIKE ?")
        values.append(f"%{p['tags']}%")

    # 🔢 Age Range (independent)
    if p.get("age_min"):
        filters.append("age >= ?")
        values.append(int(p["age_min"]))
    if p.get("age_max"):
        filters.append("age <= ?")
        values.append(int(p["age_max"]))

    # 📆 Date Range (independent)
    if p.get("from"):
        filters.append("date >= ?")
        values.append(p["from"])
    if p.get("to"):
        filters.append("date <= ?")
        values.append(p["to"])

    # final WHERE condition
    where = "WHERE " + " AND ".join(filters) if filters else ""
    return where, values
