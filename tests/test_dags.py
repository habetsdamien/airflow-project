from pathlib import Path

from airflow.dag_processing.dagbag import DagBag

DAGS_DIR = Path(__file__).parents[1] / "dags"


def test_dags_load_without_errors():
    dagbag = DagBag(dag_folder=DAGS_DIR)

    assert dagbag.import_errors == {}
    assert "example_etl" in dagbag.dags
