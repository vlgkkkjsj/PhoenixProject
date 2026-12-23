import pandas as pd
import numpy as np

class DataTypeConverter:
    def __init__(
            self,
            dataframe,
            numeric_columns=None,
            date_columns=None
    ):
        if not isinstance(dataframe,pd.DataFrame):
            raise TypeError(
                "O objeto deve ser um Dataframe."
            )
        self.dataframe = dataframe.copy(deep=True)
        self.numeric_columns = list(
            numeric_columns or []
        )
        self.date_columns = list(
            date_columns or []
        )
        self.report = {
            "numeric_columns": [],
            "date_columns": [],
            "invalid_values": [],
            "total_invalid_values":0
        }
    def _register_invalid_values(
        self,
        column,
        original,
        converted,
        expected_type
    ):
        invalid_mask = (
            original.notna()
            & converted.isna()
        )
        for index,value in original[
            invalid_mask
        ].items():
            self.report["invalid_values"].append({
                "column":column,
                "row_index":str(index),
                "original_value": str(value),
                "expected_type": expected_type
            })
        invalid_count = int(
            invalid_mask.sum()
        )
        self.report["total_invalid_values"]+=(
            invalid_count
        )
        return invalid_count
    def _convert_numeric_column(self, column):

        original = self.dataframe[column].copy()

        converted = pd.to_numeric(
            original,
            errors="coerce"
        )

        converted = converted.replace(
            [np.inf, -np.inf],
            np.nan
        )
        invalid_count = self._register_invalid_values(
            column,
            original,
            converted,
            "numeric"
        )

        self.dataframe[column]=converted

        self.report["numeric_columns"].append({
            "column": column,
            "original_type": str(original.dtype),
            "converted_type":str(converted.dtype),
            "valid_values": int(converted.notna().sum()),
            "invalid_values":invalid_count
        })

    def _convert_date_column(self, column):

        original = self.dataframe[column].copy()

        date_values = original.map(
            lambda value: str(value)
            if pd.notna(value)
            else None
        )

        converted = pd.to_datetime(
            date_values,
            errors="coerce",
            format="mixed",
            dayfirst=True
        )

        invalid_count = self._register_invalid_values(
            column,
            original,
            converted,
            "date"
        )

        self.dataframe[column] = converted

        self.report["date_columns"].append({
            "column": column,
            "original_type": str(original.dtype),
            "converted_type": str(converted.dtype),
            "valid_values": int(converted.notna().sum()),
            "invalid_values": invalid_count
        })



    def convert(self):

        conflicts = (
            set(self.numeric_columns)
            & set(self.date_columns)
        )

        if conflicts:

            raise ValueError(
                "Colunas com tipos conflitantes: "
                + ", ".join(sorted(conflicts))
            )

        for column in self.numeric_columns:

            if column in self.dataframe.columns:

                self._convert_numeric_column(
                    column
                )

        for column in self.date_columns:

            if column in self.dataframe.columns:

                self._convert_date_column(
                    column
                )

        return self.dataframe, self.report
