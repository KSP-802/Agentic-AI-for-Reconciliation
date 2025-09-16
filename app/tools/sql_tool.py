import duckdb

def sql_query(sql: str):
    if any(x in sql.lower() for x in ["drop", "delete", "update", "insert"]):
        return {"error": "Write operations not allowed"}
    con = duckdb.connect("data/warehouse.duckdb")
    df = con.execute(sql).df()
    return {"schema": df.dtypes.astype(str).to_dict(), "rows": df.to_dict("records")[:50]}