import json
import pandas as pd

from pathlib import Path

from openpyxl.styles import(
    Font,
    PatternFill,
    Alignment
)
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart,Reference

class ReportGenerator:
    HEADER_COLOR = "17365D"
    HEADER_FONT_COLOR = "FFFFFF"
    ALTERNATE_ROW_COLOR = "F0F4F8"
    SUCCESS_COLOR = "DCFCE7"
    WARNING_COLOR = "FEF3C7"
    ERROR_COLOR = "FEE2E2"

    def __init__(self,results):
        if not isinstance(results,dict):
            raise TypeError(
                "Os resultados precisam ser um dicionário."
            )

        self.results = results

    @staticmethod
    def _serialize_value(value):
        if isinstance(value,(dict,list,tuple)):
            return json.dumps(
                value,
                ensure_ascii=False,
                default=str
            )
        return value

    def _prepare_dataframe(self,dataframe):

        prepared = dataframe.copy(deep=True)

        for column in prepared.columns:
            prepared[column] = prepared[column].map(
                self._serialize_value
            )

        return prepared

    def _create_summary(self):

        audit = self.results["audit_report"]
        cleaning = self.results["cleaning_report"]

        rows = audit["rows"]
        missing = audit["missing_values"]        
        validation = audit["validation"]

        indicators = [
            ("ID da auditoria",
             audit["metadata"]["audit_id"]),

            ("Data de processamento (UTC)",
             audit["metadata"]["generated_at"]),

            ("Registros originais",
             rows["original_rows"]),

            ("Registros Tratados",
             rows["final_rows"]),

            ("Registros Removidos",
             rows["removed_rows"]),

            ("Taxa de retenção (%)",
             rows["retention_percentage"]),

            ("Duplicatas removidas",
             cleaning["duplicates_removed"]),

            ("Linhas vazias removidas",
             cleaning["empty_rows_removed"]),

            ("Colunas renomeadas",
             len(cleaning["columns_renamed"])),

            ("Células vazias originais",
             missing["original_missing_values"]),

            ("Células vazias finais",
             missing["final_missing_values"]),

            ("Redução de células vazias (%)",
             missing["reduction_percentage"]),

            ("Problemas iniciais",
             validation["original_issues"]),

            ("Problemas finais",
             validation["final_issues"]),

            ("Erros fatais",
             self.results["final_validation"]["errors"]),

            ("Avisos finais",
             self.results["final_validation"]["warnings"])
        ]
    
        conversion = self.results.get(
            "conversion_report", {}
        )

        numeric_columns = conversion.get(
            "numeric_columns", []
        )

        date_columns = conversion.get(
            "date_columns", []
        )

        indicators.extend([
            (
                "Colunas submetidas à conversão",
                len(numeric_columns) + len(date_columns)
            ),
            (
                "Conversões numéricas",
                len(numeric_columns)
            ),
            (
                "Conversões de datas",
                len(date_columns)
            ),
            (
                "Valores não convertidos",
                conversion.get(
                    "total_invalid_values", 0
                )
            )
        ])

        conversion = self.results.get(
            "conversion_report", {}
        )

        numeric_columns = conversion.get(
            "numeric_columns", []
        )

        date_columns = conversion.get(
            "date_columns", []
        )

        indicators.extend([
            (
                "Colunas submetidas à conversão",
                len(numeric_columns) + len(date_columns)
            ),
            (
                "Conversões numéricas",
                len(numeric_columns)
            ),
            (
                "Conversões de datas",
                len(date_columns)
            ),
            (
                "Valores não convertidos",
                conversion.get(
                    "total_invalid_values", 0
                )
            )
        ])

        return pd.DataFrame(
            indicators,
            columns=["Indicador","Valor"]
        )

    def _create_cleaning_table(self):

        report = self.results["cleaning_report"]

        rows = []

        for indicator, value in report.items():

            rows.append({
                "Indicador": indicator,
                "Valor": self._serialize_value(value)
            })

        return pd.DataFrame(rows)


    def _create_validation_table(self):

        rows = []

        validation_reports = [
            (
                "Original",
                self.results["original_validation"]
            ),
            (
                "Pré-conversão",
                self.results.get(
                    "pre_conversion_validation"
                )
            ),
            (
                "Tratado",
                self.results["final_validation"]
            )
        ]

        for stage, report in validation_reports:

            if report is None:

                continue

            for issue in report["issues"]:

                rows.append({
                    "Etapa": stage,
                    "Severidade": issue["severity"],
                    "Categoria": issue["category"],
                    "Coluna": issue["column"],
                    "Descrição": issue["message"],
                    "Linhas": self._serialize_value(
                        issue["rows"]
                    )
                })

        return pd.DataFrame(
            rows,
            columns=[
                "Etapa",
                "Severidade",
                "Categoria",
                "Coluna",
                "Descrição",
                "Linhas"
            ]
        )


    def _create_conversion_table(self):
        conversion = self.results.get(
            "conversion_report",{}
        )
        rows=[]
        for conversion_type,columns in[
            (
                "Numérico",
                conversion.get("numeric_coluns",[])
            ),
            (
                "Data",
                conversion.get("date_columns",[])
            )    
        ]:
            for column in columns:
                rows.append({
                    "Coluna":column["column"],
                    "Conversão":conversion_type,
                    "Tipo original": column["original_type"],
                    "Tipo final": column["converted_type"],
                    "Valores válidos": column["valid_values"],
                    "Valores inválidos": column["invalid_values"]
                })
        return pd.DataFrame(
            rows,
            columns=[
                "Coluna",
                "Conversão",
                "Tipo original",
                "Tipo final",
                "Valores válidos",
                "Valores inválidos"
            ]
        )


    def _create_invalid_values_table(self):

        conversion = self.results.get(
            "conversion_report", {}
        )

        invalid_values = conversion.get(
            "invalid_values", []
        )

        type_labels = {
            "numeric": "Numérico",
            "date": "Data"
        }

        rows = []

        for issue in invalid_values:

            expected_type = issue["expected_type"]

            rows.append({
                "Coluna": issue["column"],
                "Índice do registro": issue["row_index"],
                "Valor original": issue["original_value"],
                "Tipo esperado": type_labels.get(
                    expected_type,
                    expected_type
                ),
                "Tratamento aplicado": (
                    "Substituído por valor ausente"
                )
            })

        return pd.DataFrame(
            rows,
            columns=[
                "Coluna",
                "Índice do registro",
                "Valor original",
                "Tipo esperado",
                "Tratamento aplicado"
            ]
        )


    def _format_worksheet(self,worksheet):

        worksheet.freeze_panes = "A2"

        worksheet.auto_filter.ref = (
            worksheet.dimensions
        )

        worksheet.sheet_view.showGridLines = False

        for cell in worksheet[1]:

            cell.fill = PatternFill(
                fill_type="solid",
                fgColor=self.HEADER_COLOR
            )

            cell.font = Font(
                bold=True,
                color=self.HEADER_FONT_COLOR
            )

            cell.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

        worksheet.row_dimensions[1].height = 26

        for row in worksheet.iter_rows(min_row=2):

            for cell in row:

                cell.alignment = Alignment(
                    vertical="center",
                    wrap_text=True
                )

                if cell.row % 2 == 0:

                    cell.fill = PatternFill(
                        fill_type="solid",
                        fgColor=self.ALTERNATE_ROW_COLOR
                    )

        for column in worksheet.columns:

            max_length = 0

            column_letter = get_column_letter(
                column[0].column
            )

            for cell in column:

                if cell.value is not None:

                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            worksheet.column_dimensions[
                column_letter
            ].width = min(
                max(max_length + 3, 14),
                60
            )

    def _format_validation(self,worksheet):

        severity_colors = {
            "warning":self.WARNING_COLOR,
            "error":self.ERROR_COLOR,
            "critical":self.ERROR_COLOR
        }

        for row in worksheet.iter_rows(min_row=2):

            severity_cell = row[1]

            severity = str(
                severity_cell.value
            ).lower()

            color = severity_colors.get(severity)

            if color:
                severity_cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor=color
                )

                severity_cell.font = Font(
                    bold = True
                )

    def _add_summary_chart(self,worksheet):

        audit = self.results["audit_report"]


        comparison = [
            ["Indicador", "Antes", "Depois"],

            [
                "Registros",
                audit["rows"]["original_rows"],
                audit["rows"]["final_rows"]
            ],

            [
                "Células vazias",
                audit["missing_values"][
                    "original_missing_values"
                ],
                audit["missing_values"][
                    "final_missing_values"
                ]
            ],

            [
                "Problemas",
                audit["validation"]["original_issues"],
                audit["validation"]["final_issues"]
            ]
        ]

        for row_index , row in enumerate(
            comparison,
            start = 2
        ):

            for column_index,value in enumerate(
                row,
                start=4
            ):

                worksheet.cell(
                    row=row_index,
                    column=column_index,
                    value=value
                )

        chart = BarChart()
        chart.title = "Comparativo de qualidade"
        chart.y_axis.title = "Quantidade"
        chart.x_axis.title = "Indicadores"

        chart.type = "col"
        chart.grouping = "clustered"
        chart.overlap = 0
        chart.style = 10

        chart.width = 22
        chart.height = 12           

        data = Reference(
            worksheet,
            min_col=5,
            max_col=6,
            min_row=2,
            max_row=5
        )

        categories = Reference(
            worksheet,
            min_col=4,
            min_row=3,
            max_row=5
        )

        chart.add_data(
            data,
            titles_from_data=True
        )

        chart.set_categories(categories)

        worksheet.add_chart(chart,"D8")


    def generate(self, output_file, overwrite=False):

        output_path = Path(output_file)

        if output_path.suffix.lower() != ".xlsx":

            raise ValueError(
                "O relatório precisa ter extensão .xlsx."
            )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if output_path.exists() and not overwrite:

            raise FileExistsError(
                f"O arquivo já existe: {output_path}"
            )

        sheets = {
            "Resumo Executivo":
                self._create_summary(),

            "Dados Originais":
                self.results["original_data"],

            "Dados Tratados":
                self.results["cleaned_data"],

            "Limpeza":
                self._create_cleaning_table(),

            "Conversões":
                self._create_conversion_table(),

            "Valores Inválidos":
                self._create_invalid_values_table(),

            "Perfil dos Dados":
                self.results["final_profile"][
                    "columns_table"
                ],

            "Estatísticas":
                self.results["final_profile"][
                    "numeric_table"
                ],

            "Validação":
                self._create_validation_table(),

            "Auditoria":
                self.results["audit_table"]
        }

        with pd.ExcelWriter(
            output_path,
            engine="openpyxl"
        ) as writer:

            for sheet_name, dataframe in sheets.items():

                prepared = self._prepare_dataframe(
                    dataframe
                )

                prepared.to_excel(
                    writer,
                    sheet_name=sheet_name,
                    index=False
                )

                worksheet = writer.sheets[sheet_name]

                for row in worksheet.iter_rows():

                    for cell in row:

                        if cell.data_type == "f":

                            cell.data_type = "s"

                self._format_worksheet(
                    worksheet
                )

            self._format_validation(
                writer.sheets["Validação"]
            )

            self._add_summary_chart(
                writer.sheets["Resumo Executivo"]
            )

        return str(output_path)
