"""Dataset profiling and ETL pipeline."""
import argparse,json,sqlite3
from pathlib import Path
import pandas as pd
def load(path):
    path=Path(path)
    if path.suffix.lower()==".csv": return pd.read_csv(path)
    if path.suffix.lower()==".xlsx": return pd.read_excel(path)
    raise ValueError("Supported file formats: CSV and XLSX")
def transform(df):
    original_rows=len(df)
    profile={"input_rows":original_rows,"duplicate_rows":int(df.duplicated().sum()),"missing":{k:int(v) for k,v in df.isna().sum().items()}}
    clean=df.drop_duplicates().copy()
    anomalies={}
    for col in clean.columns:
        if pd.api.types.is_numeric_dtype(clean[col]):
            median=clean[col].median()
            if pd.notna(median):
                clean[col]=clean[col].fillna(median)
            sigma=clean[col].std()
            if pd.notna(sigma) and sigma>0:
                anomalies[col]=int(((clean[col]-clean[col].mean()).abs()/sigma>3).sum())
        else:
            clean[col]=clean[col].astype("string").str.strip().fillna("Unknown")
    profile["output_rows"]=len(clean)
    profile["anomaly_counts"]=anomalies
    return clean,profile
def pipeline(source,output):
    output=Path(output); output.mkdir(parents=True,exist_ok=True)
    clean,report=transform(load(source))
    clean.to_csv(output/"clean.csv",index=False)
    (output/"quality.json").write_text(json.dumps(report,indent=2)+"\n")
    with sqlite3.connect(output/"dataset.sqlite") as db:
        clean.to_sql("dataset",db,if_exists="replace",index=False)
    return report
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source");p.add_argument("--out",default="artifacts")
    a=p.parse_args();print(json.dumps(pipeline(a.source,a.out),indent=2))
if __name__=="__main__": main()
