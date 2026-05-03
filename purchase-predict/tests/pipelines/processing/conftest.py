"""
Fixtures TP10 (tests pré-entraînement / processing).

Équivalent des placeholders ``PROJET_GCP`` et ``FICHIER_CSV`` du cours : valeurs lues
depuis ``conf/base/parameters.yml`` pour rester aligné avec le projet Kedro.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from kedro.io import DataCatalog, MemoryDataset
from omegaconf import OmegaConf

from purchase_predict.pipelines.loading.nodes import load_csv_from_bucket
from purchase_predict.pipelines.processing.nodes import encode_features


def _project_root() -> Path:
    return Path(__file__).resolve().parents[3]


def _base_parameters():
    return OmegaConf.load(_project_root() / "conf" / "base" / "parameters.yml")


@pytest.fixture(scope="module")
def project_id() -> str:
    return str(_base_parameters().gcp_project_id)


@pytest.fixture(scope="module")
def primary_folder() -> str:
    """Chemin ``bucket/préfixe`` GCS (jeu brut avant ``encode_features``)."""
    cfg = _base_parameters()
    if OmegaConf.select(cfg, "gcs_test_data_folder"):
        return str(cfg.gcs_test_data_folder)
    return str(cfg.gcs_primary_folder)


@pytest.fixture(scope="module")
def dataset_not_encoded(project_id: str, primary_folder: str):
    return load_csv_from_bucket(project_id, primary_folder)


@pytest.fixture(scope="module")
def test_ratio() -> float:
    return 0.3


@pytest.fixture(scope="module")
def dataset_encoded(dataset_not_encoded):
    return encode_features(dataset_not_encoded)["features"]


@pytest.fixture(scope="module")
def catalog_test(dataset_not_encoded, test_ratio):
    catalog = DataCatalog(
        {
            "primary": MemoryDataset(dataset_not_encoded),
            "params:test_ratio": MemoryDataset(test_ratio),
        }
    )
    return catalog
