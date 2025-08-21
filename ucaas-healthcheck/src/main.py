import argparse,json,pathlib,pandas as pd
from .reporting import report

def load_sample():
  return pd.DataFrame(json.loads((pathlib.Path(__file__).parents[1]/'sample_data'/'call_metrics_sample.json').read_text()))

def main():
  ap=argparse.ArgumentParser();ap.add_argument('--use-sample',action='store_true');ap.add_argument('--outdir',default='./out');a=ap.parse_args()
  df=load_sample() if a.use_sample else None
  roll=report.compute_aggregates(df)
  report.write_csv(roll,pathlib.Path(a.outdir))
  report.write_html(roll,pathlib.Path(a.outdir))
  print('done')
if __name__=='__main__':main()
