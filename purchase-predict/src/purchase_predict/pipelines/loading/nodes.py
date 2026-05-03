import glob
import tempfile
from pathlib import Path

import pandas as pd
from google.cloud import storage


def load_csv_from_bucket(project: str, bucket_path: str) -> pd.DataFrame:
    """
    Loads multiple CSV files from bucket (as generated from Spark).
    """
    storage_client = storage.Client(project=project) if project else storage.Client()
    bucket_name = bucket_path.split("/")[0]
    # Préfixe = dossier GCS (tous les CSV : ``part-*.csv``, ``1part-*.csv``, etc.)
    object_prefix = "/".join(bucket_path.split("/")[1:])
    if object_prefix and not object_prefix.endswith("/"):
        object_prefix = f"{object_prefix}/"
    tmp_dir = Path(tempfile.gettempdir())

    for blob in storage_client.list_blobs(bucket_name, prefix=object_prefix):
        filename = blob.name.split("/")[-1]
        if filename.lower().endswith(".csv"):
            blob.download_to_filename(str(tmp_dir / filename))

    all_files = glob.glob(str(tmp_dir / "*.csv"))
    li = []

    for filename in all_files:
        df = pd.read_csv(filename, index_col=None, sep=",")
        li.append(df)

    df = pd.concat(li, axis=0, ignore_index=True)
    return df
