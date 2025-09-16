import duckdb

def profile_missingness(table: str):
    con = duckdb.connect("data/warehouse.duckdb")
    df = con.execute(f"select * from {table}").df()
    missing = df.isnull().mean().round(3) * 100
    return {"table": table, "missing_percent": missing.to_dict()}