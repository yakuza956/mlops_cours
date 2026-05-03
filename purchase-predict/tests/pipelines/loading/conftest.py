"""
Fixtures partagées pour le pipeline *loading* (TP8, sections 5 et 6).

Le cours indique que les paramètres ``project_id`` et ``primary_folder`` doivent être
des fixtures (noms identiques aux arguments de ``test_load_csv_from_bucket``), et
qu’on les centralise dans ``conftest.py`` pour éviter de dupliquer les définitions
entre le test du *node* et le test du *pipeline* — voir la doc pytest sur
``conftest.py`` et le partage des fixtures.

``scope="module"`` : les valeurs sont calculées une fois par module de test
(usage préconisé dans le TP pour ces paramètres).

Les placeholders du TP (``<PROJECT_GCP>``, ``<NOM_DU_BUCKET>/data-test.csv``) sont
remplacés ici par les entrées de ``conf/base/parameters.yml`` : ``gcp_project_id``,
et pour les données de test le dossier GCS ``gcs_test_data_folder`` (équivalent du
dossier ``data-test.csv/`` créé sur le bucket dans le TP).
"""

from __future__ import annotations

from pathlib import Path

import pytest
from kedro.io import DataCatalog, MemoryDataset
from omegaconf import OmegaConf


def _project_root() -> Path:
    return Path(__file__).resolve().parents[3]


def _base_parameters():
    return OmegaConf.load(_project_root() / "conf" / "base" / "parameters.yml")


@pytest.fixture(scope="module")
def project_id() -> str:
    return str(_base_parameters().gcp_project_id)


@pytest.fixture(scope="module")
def primary_folder() -> str:
    """Chemin ``bucket/dossier`` vers les CSV de test (dossier ``data-test.csv/``)."""
    cfg = _base_parameters()
    if OmegaConf.select(cfg, "gcs_test_data_folder"):
        return str(cfg.gcs_test_data_folder)
    return str(cfg.gcs_primary_folder)


@pytest.fixture(scope="module")
def catalog_test(project_id: str, primary_folder: str) -> DataCatalog:
    """Catalogue minimal pour ``SequentialRunner`` : noms identiques au pipeline loading."""
    return DataCatalog(
        {
            "params:gcp_project_id": MemoryDataset(project_id),
            "params:gcs_primary_folder": MemoryDataset(primary_folder),
        }
    )
