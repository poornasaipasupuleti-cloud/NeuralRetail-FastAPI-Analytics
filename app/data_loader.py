import pandas as pd
from functools import lru_cache

@lru_cache(maxsize=1)
def load_data():

    df = pd.read_csv(
        "data/Online_Retail.csv",
        encoding="latin1"
    )

    return df