import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder

from purchase_predict.pipelines.processing.nodes import encode_features, split_dataset

BALANCE_THRESHOLD = 0.1
MIN_SAMPLES = 5000


def test_encode_features(dataset_not_encoded):
    encoded: dict[str, pd.DataFrame | dict[str, LabelEncoder]] = encode_features(dataset_not_encoded)
    features_value = encoded["features"]
    assert isinstance(features_value, pd.DataFrame), "Expected DataFrame for features"
    df: pd.DataFrame = features_value

    assert df["purchased"].isin([0, 1]).all()
    for col in df.columns:
        assert pd.api.types.is_numeric_dtype(df[col])
    assert df.shape[0] > MIN_SAMPLES
    assert (df["purchased"].value_counts() / df.shape[0] > BALANCE_THRESHOLD).all()
    print(df.head())  # noqa: T201


def test_split_dataset(dataset_encoded, test_ratio):
    X_train, y_train, X_test, y_test = split_dataset(dataset_encoded, test_ratio).values()
    assert X_train.shape[0] == y_train.shape[0]
    assert X_test.shape[0] == y_test.shape[0]
    assert X_train.shape[0] + X_test.shape[0] == dataset_encoded.shape[0]
    # train_test_split (scikit-learn) utilise np.ceil pour la taille du jeu de test
    assert np.ceil(dataset_encoded.shape[0] * test_ratio) == X_test.shape[0]
