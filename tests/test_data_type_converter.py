
import pandas as pd
import pytest

from modules.data_type_converter import (
    DataTypeConverter
)


def test_numeric_conversion():

    dataframe = pd.DataFrame({
        "valor": [100, "200", "invalido", 300]
    })

    converter = DataTypeConverter(
        dataframe,
        numeric_columns=["valor"]
    )

    result, report = converter.convert()

    assert pd.api.types.is_numeric_dtype(
        result["valor"]
    )

    assert result["valor"].mean() == 200

    assert pd.isna(
        result.loc[2, "valor"]
    )

    assert report["total_invalid_values"] == 1


def test_date_conversion():

    dataframe = pd.DataFrame({
        "data": [
            "2026-12-20",
            "21/12/2026",
            "invalido"
        ]
    })

    converter = DataTypeConverter(
        dataframe,
        date_columns=["data"]
    )

    result, report = converter.convert()

    assert pd.api.types.is_datetime64_any_dtype(
        result["data"]
    )

    assert result.loc[0, "data"] == pd.Timestamp(
        "2026-12-20"
    )

    assert result.loc[1, "data"] == pd.Timestamp(
        "2026-12-21"
    )

    assert pd.isna(
        result.loc[2, "data"]
    )

    assert report["total_invalid_values"] == 1


def test_preserve_original_dataframe():

    dataframe = pd.DataFrame({
        "valor": ["100", "invalido"]
    })

    original = dataframe.copy(deep=True)

    converter = DataTypeConverter(
        dataframe,
        numeric_columns=["valor"]
    )

    converter.convert()

    pd.testing.assert_frame_equal(
        dataframe,
        original
    )


def test_conversion_report():

    dataframe = pd.DataFrame({
        "valor": [100, "erro", 200]
    })

    converter = DataTypeConverter(
        dataframe,
        numeric_columns=["valor"]
    )

    _, report = converter.convert()

    issue = report["invalid_values"][0]

    assert issue["column"] == "valor"

    assert issue["original_value"] == "erro"

    assert issue["expected_type"] == "numeric"


def test_existing_missing_values():

    dataframe = pd.DataFrame({
        "valor": [100, None, 200]
    })

    converter = DataTypeConverter(
        dataframe,
        numeric_columns=["valor"]
    )

    _, report = converter.convert()

    assert report["total_invalid_values"] == 0


def test_conflicting_types():

    dataframe = pd.DataFrame({
        "valor": [100, 200]
    })

    converter = DataTypeConverter(
        dataframe,
        numeric_columns=["valor"],
        date_columns=["valor"]
    )

    with pytest.raises(ValueError):

        converter.convert()
