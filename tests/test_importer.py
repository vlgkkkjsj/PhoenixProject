
import pandas as pd
import pytest

from modules.importer import (
    import_file,
    get_excel_sheets
)


def test_import_excel(tmp_path):

    file_path = tmp_path / "test.xlsx"

    dataframe = pd.DataFrame({
        "Produto": ["Monitor", "Mouse"],
        "Valor": [850, 75]
    })

    dataframe.to_excel(
        file_path,
        index=False
    )

    result = import_file(file_path)

    pd.testing.assert_frame_equal(
        result,
        dataframe
    )


def test_import_multiple_sheets(tmp_path):

    file_path = tmp_path / "multiple.xlsx"

    with pd.ExcelWriter(
        file_path,
        engine="openpyxl"
    ) as writer:

        pd.DataFrame({
            "Produto": ["Monitor"]
        }).to_excel(
            writer,
            sheet_name="Estoque",
            index=False
        )

        pd.DataFrame({
            "Cliente": ["Maria"]
        }).to_excel(
            writer,
            sheet_name="Clientes",
            index=False
        )

    sheets = get_excel_sheets(file_path)

    assert sheets == [
        "Estoque",
        "Clientes"
    ]

    result = import_file(
        file_path,
        sheet_name="Clientes"
    )

    assert list(result.columns) == ["Cliente"]

    assert result.iloc[0]["Cliente"] == "Maria"


def test_import_custom_header(tmp_path):

    file_path = tmp_path / "header.xlsx"

    dataframe = pd.DataFrame({
        "Produto": ["Monitor"],
        "Valor": [850]
    })

    dataframe.to_excel(
        file_path,
        index=False,
        startrow=2
    )

    result = import_file(
        file_path,
        header=2
    )

    pd.testing.assert_frame_equal(
        result,
        dataframe
    )


def test_import_csv(tmp_path):

    file_path = tmp_path / "test.csv"

    file_path.write_text(
        "Produto;Valor\nMonitor;850\nMouse;75",
        encoding="utf-8"
    )

    result = import_file(
        file_path,
        separator=";"
    )

    assert len(result) == 2

    assert result.iloc[0]["Valor"] == 850


def test_missing_file(tmp_path):

    with pytest.raises(FileNotFoundError):

        import_file(
            tmp_path / "missing.xlsx"
        )


def test_unsupported_extension(tmp_path):

    file_path = tmp_path / "test.txt"

    file_path.write_text(
        "Arquivo inválido",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):

        import_file(file_path)
