from src.reporting.report import compute_aggregates
import pandas as pd

def test_counts():
 df=pd.DataFrame([{'timestamp':'2025-08-10T00:00:00Z','mos':4,'jitter_ms':10,'packet_loss_pct':0.5}]);out=compute_aggregates(df);assert out['calls'].sum()==1
