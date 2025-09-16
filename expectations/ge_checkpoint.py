import great_expectations as ge
import pandas as pd

df = pd.read_csv("data/sample_labs.csv")
ge_df = ge.from_pandas(df)

results = {
    "missing": df.isnull().mean().round(3).to_dict(),
    "n_rows": len(df),
}
print("Missingness:", results["missing"])