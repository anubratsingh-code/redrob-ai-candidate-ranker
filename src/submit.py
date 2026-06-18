import pandas as pd

def save_submission(rows):

    df = pd.DataFrame(rows)

    df.to_csv(
        "submission.csv",
        index=False
    )