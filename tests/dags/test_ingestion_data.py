import pytest
from unittest.mock import patch
from dags.ingestiondata import ingestion_data

# Fixtures para dados de teste
@pytest.fixture
def mock_top_series():
    return [
        {"title": "Stranger Things: Season 5"},
        {"title": "The Witcher: Season 3"},
    ]


@pytest.fixture
def mock_tmdb_series():
    return [
        {"id": 1, "name": "Stranger Things"},
        {"id": 2, "name": "The Witcher"},
    ]


@pytest.fixture
def mock_staging_data():
    return [{"id": 1, "name": "Stranger Things"}, {"id": 2, "name": "The Witcher"}]


@patch("dags.ingestion_dag.get_netflixtop10")
@patch("dags.ingestion_dag.get_tmdb")
@patch("dags.ingestion_dag.transform_data_for_staging")
@patch("dags.ingestion_dag.push_raw_data")
def test_ingestion_data(
        mock_push_raw,
        mock_transform,
        mock_tmdb,
        mock_netflix,
        mock_top_series,
        mock_tmdb_series,
        mock_staging_data,
):
    # Configurando os mocks
    mock_netflix.return_value = mock_top_series
    mock_tmdb.return_value = mock_tmdb_series
    mock_transform.return_value = mock_staging_data
    mock_push_raw.return_value = True

    # Instanciando a DAG
    dag = ingestion_data()

    # Chamando as tasks diretamente
    extract_task = dag.get_task("extract_netflix")
    push_task = dag.get_task("push_staging")

    # Simulando execução do extract
    extracted = extract_task.execute()
    assert extracted["series"] == mock_tmdb_series
    assert extracted["top_series"] == mock_top_series

    # Simulando execução do push
    result = push_task.execute({"top10": mock_top_series, "infoseries": mock_tmdb_series})
    assert result is True

    # Validando se todos os mocks foram chamados
    mock_netflix.assert_called_once()
    mock_tmdb.assert_called_once_with([s['title'].split(':')[0].strip() for s in mock_top_series])
    mock_transform.assert_called_once_with(mock_top_series, mock_tmdb_series)
    mock_push_raw.assert_called_once_with(mock_staging_data)
