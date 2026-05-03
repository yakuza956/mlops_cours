"""
Tests Kedro : le template inclut un exemple qui suppose un projet sans pipelines.
Ce projet en définit — on vérifie que le registre expose un pipeline par défaut non vide.
"""

from pathlib import Path

from kedro.framework.startup import bootstrap_project

from purchase_predict.pipeline_registry import register_pipelines


def test_default_pipeline_has_nodes():
    bootstrap_project(Path.cwd())
    pipelines = register_pipelines()
    assert "__default__" in pipelines
    assert len(pipelines["__default__"].nodes) > 0
