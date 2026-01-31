import pandas as pd
import os

FILE = "progress.csv"

def save_progress(subject, hours):
    data = {"Subject": subject, "Hours": hours}
    
    if os.path.exists(FILE):
        df = pd.read_csv(FILE)
        df = pd.concat([df, pd.DataFrame([data])])
    else:
        df = pd.DataFrame([data])
    
    df.to_csv(FILE, index=False)

def load_progress():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    return pd.DataFrame(columns=["Subject", "Hours"])
