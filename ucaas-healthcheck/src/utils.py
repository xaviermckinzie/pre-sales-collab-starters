import pandas as pd
def safe_mean(s: pd.Series)->float:
    s=s.dropna(); return float(s.mean()) if len(s) else 0.0
