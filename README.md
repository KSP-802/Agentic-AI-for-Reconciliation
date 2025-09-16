# Agentic AI Starter Repo

This is a starter implementation of an **Agentic AI assistant** that:
- Loads data into **DuckDB/Postgres**
- Profiles data quality & missingness with **Great Expectations**
- Queries data with **natural language → SQL**
- Generates **visualizations** (histograms, boxplots, timeseries)
- Exposes a **chat-style UI** with Streamlit

## Setup

```bash
cd agentic-ai
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

- `dbt run` inside `dbt_project`
- `python expectations/ge_checkpoint.py`
- `uvicorn app.main:app --reload`
- `streamlit run ui/streamlit_app.py`
