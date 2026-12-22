import pandas as pd
import pytest

from modules.data_profiler import DataProfiler

def test_profile_summary():

    dataframe = pd.DataFrame({
        "produto": ["Camiseta","Boné"],
        "valor":[50,80]
    })
    profiler = DataProfiler(dataframe)

    report = profiler.profile()

    summary = report["summary"]

    assert summary["total_rows"] == 2

    assert summary["numeric_columns"]==1

    assert summary["categorical_columns"]==1

def test_numeric_statistics():

    dataframe = pd.DataFrame({
        "valor":[50,120,35,80]
    })

    profiler = DataProfiler(dataframe)

    profiler.profile()

    statistics = profiler.get_numeric_summary_dataframe()

    assert statistics.iloc[0]["minimum"]==35
    assert statistics.iloc[0]["maximum"] == 120

    assert statistics.iloc[0]["mean"] == pytest.approx(71.25)

    assert statistics.iloc[0]["median"] == 65


def test_invalid_dataframe():

    with pytest.raises(TypeError):

        DataProfiler("dados invalidos")
