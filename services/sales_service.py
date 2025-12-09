from database import get_connection
from utils.query_builder import build_filters

def get_sales(params):
    conn = get_connection()
    cursor = conn.cursor()

    page = int(params.get("page", 1))
    limit = 10
    offset = (page - 1) * limit

    where_clause, values = build_filters(params)

    sort_by = params.get("sortBy", "date")
    sort_order = "DESC" if params.get("sortOrder", "desc") == "desc" else "ASC"

    query = f"""
        SELECT * FROM sales
        {where_clause}
        ORDER BY {sort_by} {sort_order}
        LIMIT {limit} OFFSET {offset}
    """

    total_query = f"SELECT COUNT(*) FROM sales {where_clause}"

    cursor.execute(query, values)
    rows = [dict(row) for row in cursor.fetchall()]

    cursor.execute(total_query, values)
    total = cursor.fetchone()[0]

    conn.close()
    return rows, total
