
def sanitize_workbook(workbook):

    sanitized_cells = 0

    for worksheet in workbook.worksheets:

        for row in worksheet.iter_rows():

            for cell in row:

                if cell.data_type == "f":

                    cell.data_type = "s"

                    sanitized_cells += 1

    return sanitized_cells
