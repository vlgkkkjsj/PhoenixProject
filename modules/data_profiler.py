
import pandas as pd


class DataProfiler:

    def __init__(self, dataframe):
        if not isinstance(dataframe, pd.DataFrame):
            raise TypeError(
                "O objeto informado precisa ser um DataFrame."
            )

        self.df = dataframe.copy(deep=True)
        self.report = None

    def _profile_numeric_column(self, series):

        values = series.dropna()

        if values.empty:
            return {
                "minimum": None,
                "maximum": None,
                "mean": None,
                "median": None,
                "std": None
            }

        return {
            "minimum": float(values.min()),
            "maximum": float(values.max()),
            "mean": float(values.mean()),
            "median": float(values.median()),
            "std": (
                float(values.std())
                if len(values) > 1
                else None
            )
        }

    def _profile_top_values(self, series, limit=5):

        frequencies = series.value_counts(
            dropna=True
        ).head(limit)

        total = int(series.notna().sum())

        result = []

        for value, quantity in frequencies.items():
            percentage = (
                (int(quantity) / total) * 100
                if total > 0
                else 0
            )

            result.append({
                "value": str(value),
                "quantity": int(quantity),
                "percentage": round(percentage, 2)
            })

        return result

    def _profile_column(self, column):

        series = self.df[column]

        total = len(series)
        missing = int(series.isna().sum())
        filled = total - missing

        missing_percentage = (
            (missing / total) * 100
            if total > 0
            else 0
        )

        unique_values = int(series.nunique(dropna=True))

        profile = {
            "column": str(column),
            "data_type": str(series.dtype),
            "total_values": total,
            "filled_values": filled,
            "missing_values": missing,
            "missing_percentage": round(
                missing_percentage, 2
            ),
            "unique_values": unique_values,
            "memory_bytes": int(
                series.memory_usage(deep=True)
            ),
            "sample_values": [
                str(value)
                for value in series.dropna().head(3).tolist()
            ]
        }

        if pd.api.types.is_numeric_dtype(series):
            profile["type_category"] = "numeric"
            profile["statistics"] = (
                self._profile_numeric_column(series)
            )
            profile["top_values"] = []
        else:
            profile["type_category"] = "categorical"
            profile["statistics"] = None
            profile["top_values"] = (
                self._profile_top_values(series)
            )

        return profile

    def profile(self):

        columns_profile = [
            self._profile_column(column)
            for column in self.df.columns
        ]

        numeric_columns = [
            column["column"]
            for column in columns_profile
            if column["type_category"] == "numeric"
        ]

        categorical_columns = [
            column["column"]
            for column in columns_profile
            if column["type_category"] == "categorical"
        ]

        total_rows = len(self.df)
        total_columns = len(self.df.columns)

        duplicated_rows = int(
            self.df.duplicated().sum()
        )

        memory_usage = int(
            self.df.memory_usage(
                index=True,
                deep=True
            ).sum()
        )

        self.report = {
            "summary": {
                "total_rows": total_rows,
                "total_columns": total_columns,
                "duplicated_rows": duplicated_rows,
                "memory_bytes": memory_usage,
                "numeric_columns": len(numeric_columns),
                "categorical_columns": len(categorical_columns)
            },
            "numeric_columns": numeric_columns,
            "categorical_columns": categorical_columns,
            "columns": columns_profile
        }

        return self.report

    def get_columns_dataframe(self):


        if self.report is None:
            self.profile()

        return pd.DataFrame(
            self.report["columns"]
        )


    def get_numeric_summary_dataframe(self):
        """
        Retorna uma tabela com estatísticas numéricas.
        """
    
        if self.report is None:
            self.profile()
    
        rows = []
    
        for column in self.report["columns"]:
            if column["type_category"] != "numeric":
                continue
            
            statistics = column["statistics"]
    
            rows.append({
                "column": column["column"],
                "minimum": statistics["minimum"],
                "maximum": statistics["maximum"],
                "mean": statistics["mean"],
                "median": statistics["median"],
                "std": statistics["std"]
            })
    
        return pd.DataFrame(rows)
