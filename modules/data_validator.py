
import pandas as pd


class DataValidator:

    def __init__(
        self,
        dataframe,
        required_columns=None,
        numeric_columns=None,
        date_columns=None
    ):
        if not isinstance(dataframe, pd.DataFrame):
            raise TypeError("O objeto informado precisa ser um DataFrame.")

        self.df = dataframe.copy(deep=True)

        self.required_columns = required_columns or []
        self.numeric_columns = numeric_columns or []
        self.date_columns = date_columns or []

        self.issues = []

    def add_issue(
        self,
        severity,
        category,
        column,
        message,
        rows=None
    ):
        self.issues.append({
            "severity": severity,
            "category": category,
            "column": column,
            "message": message,
            "rows": rows or []
        })

    def validate_required_columns(self):
        for column in self.required_columns:
            if column not in self.df.columns:
                self.add_issue(
                    "critical",
                    "missing_column",
                    column,
                    f"A coluna obrigatória '{column}' não existe."
                )

    def validate_missing_values(self):
        for column in self.df.columns:
            missing = self.df[column].isna()
            quantity = int(missing.sum())

            if quantity > 0:
                rows = [
                    int(index) + 2
                    for index in self.df.index[missing][:10]
                ]

                self.add_issue(
                    "warning",
                    "missing_value",
                    column,
                    f"Foram encontrados {quantity} valores vazios.",
                    rows
                )

    def validate_duplicates(self):
        duplicated = self.df.duplicated()
        quantity = int(duplicated.sum())

        if quantity > 0:
            rows = [
                int(index) + 2
                for index in self.df.index[duplicated][:10]
            ]

            self.add_issue(
                "warning",
                "duplicate",
                None,
                f"Foram encontrados {quantity} registros duplicados.",
                rows
            )

    def validate_numeric_columns(self):
        for column in self.numeric_columns:
            if column not in self.df.columns:
                continue

            values = self.df[column]
            filled = values.notna()

            converted = pd.to_numeric(
                values,
                errors="coerce"
            )

            invalid = filled & converted.isna()
            quantity = int(invalid.sum())

            if quantity > 0:
                rows = [
                    int(index) + 2
                    for index in self.df.index[invalid][:10]
                ]

                self.add_issue(
                    "error",
                    "invalid_numeric",
                    column,
                    f"Foram encontrados {quantity} valores não numéricos.",
                    rows
                )

    def validate_date_columns(self):
        for column in self.date_columns:
            if column not in self.df.columns:
                continue

            values = self.df[column]
            filled = values.notna()

            converted = pd.to_datetime(
                values,
                errors="coerce",
                dayfirst=True
            )

            invalid = filled & converted.isna()
            quantity = int(invalid.sum())

            if quantity > 0:
                rows = [
                    int(index) + 2
                    for index in self.df.index[invalid][:10]
                ]

                self.add_issue(
                    "error",
                    "invalid_date",
                    column,
                    f"Foram encontrados {quantity} valores com datas inválidas.",
                    rows
                )

    def validate(self):
        self.issues = []

        self.validate_required_columns()
        self.validate_missing_values()
        self.validate_duplicates()
        self.validate_numeric_columns()
        self.validate_date_columns()

        return {
            "total_rows": len(self.df),
            "total_columns": len(self.df.columns),
            "total_issues": len(self.issues),
            "critical": sum(
                issue["severity"] == "critical"
                for issue in self.issues
            ),
            "errors": sum(
                issue["severity"] == "error"
                for issue in self.issues
            ),
            "warnings": sum(
                issue["severity"] == "warning"
                for issue in self.issues
            ),
            "issues": self.issues
        }

    def get_issues_dataframe(self):
        return pd.DataFrame(self.issues)
            