import duckdb, base64
import matplotlib.pyplot as plt
from io import BytesIO

def plot_hist(table: str, column: str):
    con = duckdb.connect("data/warehouse.duckdb")
    df = con.execute(f"select {column} from {table} where {column} is not null").df()
    fig, ax = plt.subplots()
    df[column].hist(ax=ax, bins=20)
    buf = BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    img_b64 = base64.b64encode(buf.read()).decode("utf-8")
    return {"image_b64": img_b64, "caption": f"Histogram of {table}.{column}"}