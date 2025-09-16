from app.tools import sql_tool, dq_tool, viz_tool

def run_agent(query: str):
    q = query.lower()
    if "missing" in q:
        return dq_tool.profile_missingness("labs_sdtm_like")
    elif "plot" in q or "hist" in q:
        return viz_tool.plot_hist("labs_sdtm_like", "lab_value")
    elif "select" in q:
        return sql_tool.sql_query(query)
    else:
        return {"message": "I can check missingness, run SQL, or plot histograms."}