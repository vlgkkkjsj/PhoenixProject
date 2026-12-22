
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from modules.excel_security import sanitize_workbook

def export_excel(df, output_path):

    output_path = Path(output_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)


    df.to_excel(output_path, index=False, engine="openpyxl")

    workbook = load_workbook(output_path)
    sheet = workbook.active

    for cell in sheet[1]:
        cell.font = Font(
            bold=True,
            color="FFFFFF"
        )

        cell.fill = PatternFill(
            start_color="2563EB",
            end_color="2563EB",
            fill_type="solid"
        )

        cell.alignment = Alignment(
            horizontal="center"
        )
    for column in sheet.columns:

        max_length = 0
        column_index = column[0].column
        column_letter = get_column_letter(column_index)

        for cell in column:
            cell_length = len(str(cell.value or ""))
            max_length = max(max_length, cell_length)

        sheet.column_dimensions[column_letter].width = min(
            max_length + 3,
            40
        )

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    sanitize_workbook(workbook)
    
    workbook.save(output_path)
    workbook.save(output_path)

    return output_path
