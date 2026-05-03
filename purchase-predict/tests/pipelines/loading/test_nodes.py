"""TP8 §6 : test unitaire sur le node ``load_csv_from_bucket``."""

import pandas as pd
import pytest
from google.auth.exceptions import DefaultCredentialsError

from purchase_predict.pipelines.loading.nodes import load_csv_from_bucket


def test_load_csv_from_bucket(project_id, primary_folder):
    try:
        df = load_csv_from_bucket(project_id, primary_folder)
    except DefaultCredentialsError as exc:
        pytest.skip(
            "Identifiants GCP absents : définissez GOOGLE_APPLICATION_CREDENTIALS "
            "ou exécutez `gcloud auth application-default login`. "
            f"({exc})"
        )
    assert type(df) is pd.DataFrame
    assert df.shape[1] == 16
    assert "purchased" in df
