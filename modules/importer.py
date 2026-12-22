
from pathlib import Path

import pandas as pd


EXCEL_EXTENSIONS = (
    ".xlsx",
    ".xls",
    ".xlsm"
)

SUPPORTED_EXTENSIONS = (
    *EXCEL_EXTENSIONS,
    ".csv"
)


def validate_file(file_path):

    path = Path(file_path)

    if not path.is_file():

        raise FileNotFoundError(
            f"Arquivo não encontrado: {path}"
        )

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:

        raise ValueError(
            f"Formato não suportado: {path.suffix}"
        )

    return path


def get_excel_engine(file_path):

    extension = Path(file_path).suffix.lower()

    if extension == ".xls":

        return "xlrd"

    return "openpyxl"


def get_excel_sheets(file_path):

    path = validate_file(file_path)

    if path.suffix.lower() not in EXCEL_EXTENSIONS:

        return []

    with pd.ExcelFile(
        path,
        engine=get_excel_engine(path)
    ) as workbook:

        return workbook.sheet_names


def import_file(
    file_path,
    sheet_name=0,
    header=0,
    separator=None,
    encoding="utf-8-sig"
):

    path = validate_file(file_path)

    extension = path.suffix.lower()

    if extension in EXCEL_EXTENSIONS:

        dataframe = pd.read_excel(
            path,
            sheet_name=sheet_name,
            header=header,
            engine=get_excel_engine(path)
        )

    else:

        dataframe = pd.read_csv(
            path,
            sep=separator,
            header=header,
            encoding=encoding,
            engine="python"
        )

    if not isinstance(dataframe, pd.DataFrame):

        raise ValueError(
            "Selecione apenas uma aba."
        )

    if len(dataframe.columns) == 0:

        raise ValueError(
            "Nenhuma coluna foi identificada."
        )

    return dataframe
