import pandas as pd

from modules.data_validator import DataValidator

def test_missing_values():

    dataframe = pd.DataFrame({
        "produto": ["Camiseta", None, "Boné"]
    })

    validator = DataValidator(dataframe)

    report = validator.validate()

    assert report["warnings"] == 1

    assert report["total_issues"] == 1

def test_invalid_numeric_values():

    dataframe = pd.DataFrame({
        "produto":["Camiseta"]
    })

    validator = DataValidator(
        dataframe,
        required_columns=["valor"]
    )

    report = validator.validate()

    assert report["critical"]>=1

def test_invalid_numeric_values():

    dataframe = pd.DataFrame({
        "valor": [50,"invalido",80]
    })

    validator = DataValidator(
        dataframe,
        numeric_columns=["valor"]
    )

    report = validator.validate()

    assert report["errors"] >=1

def test_valid_dataframe():

    dataframe = pd.DataFrame({
        "produto": ["Camiseta","Boné"],
        "valor":[50,80]
    })
    validator = DataValidator(
        dataframe,
        required_columns=["produto","valor"],
        numeric_columns=["valor"]
    )

    report = validator.validate()

    assert report["total_issues"] == 0