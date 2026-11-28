def validate_sql_query(query: str) -> dict[str, str]:
    upper_query = query.lstrip().upper()

    if not (upper_query.startswith("SELECT") or upper_query.startswith("INSERT INTO ")):
        return {"error": "Only SELECT and INSERT INTO queries are allowed."}

    if ";" in query.rstrip().rstrip(";"):
        return {"error": "Multiple statements are not allowed."}

    return {"success": "True"}
