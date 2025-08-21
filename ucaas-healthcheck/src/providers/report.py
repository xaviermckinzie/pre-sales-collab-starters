from pathlib import Path
import pandas as pd

def compute_aggregates(df:pd.DataFrame)->pd.DataFrame:
  if df.empty: return pd.DataFrame()
  df['date']=pd.to_datetime(df['timestamp']).dt.date
  return df.groupby('date').agg(avg_mos=('mos','mean'),avg_jitter_ms=('jitter_ms','mean'),avg_loss_pct=('packet_loss_pct','mean'),calls=('mos','count')).reset_index()

def write_csv(df:pd.DataFrame,outdir:Path):
  outdir.mkdir(parents=True,exist_ok=True);p=outdir/'health_metrics.csv';df.to_csv(p,index=False);return p

def write_html(df:pd.DataFrame,outdir:Path):
  outdir.mkdir(parents=True,exist_ok=True);p=outdir/'report.html';p.write_text(df.to_html(index=False));return p
