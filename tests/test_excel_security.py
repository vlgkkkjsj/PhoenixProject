
from openpyxl import Workbook, load_workbook

from modules.excel_security import (
    sanitize_workbook
)


def test_sanitize_formula(tmp_path):

    workbook = Workbook()

    worksheet = workbook.active

    worksheet["A1"] = "=1+1"

    worksheet["A2"] = "Monitor"

    worksheet["A3"] = 850

    sanitized = sanitize_workbook(
        workbook
    )

    assert sanitized == 1

    file_path = tmp_path / "safe.xlsx"

    workbook.save(file_path)

    workbook.close()

    result = load_workbook(file_path)

    try:

        worksheet = result.active

        assert worksheet["A1"].data_type == "s"

        assert worksheet["A1"].value == "=1+1"

        assert worksheet["A2"].value == "Monitor"

        assert worksheet["A3"].value == 850

    finally:

        result.close()


def test_safe_workbook():

    workbook = Workbook()

    worksheet = workbook.active

    worksheet["A1"] = "Produto"

    worksheet["A2"] = 100

    assert sanitize_workbook(workbook) == 0

    workbook.close()
