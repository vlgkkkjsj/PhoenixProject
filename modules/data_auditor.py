import pandas as pd
from datetime import datetime,timezone
from uuid import uuid4

class DataAuditor:
    def __init__(self,
                 original_data,
                 cleaned_data,
                 cleaning_report,
                 original_validation,
                 final_validation
            ):
        if not isinstance(original_data,pd.DataFrame):
            raise TypeError(
                "Os dados originais precisam ser um Dataframe"
            )
        if not isinstance(cleaned_data,pd.DataFrame):
            raise TypeError(
                "Os dados tratados precisam de um Dataframe."
            )

        self.original_data = original_data.copy(deep=True)
        self.cleaned_data = cleaned_data.copy(deep=True)
        self.cleaning_report = cleaning_report
        self.original_validation = original_validation
        self.final_validation = final_validation

        self.audit_id = str(uuid4())
        self.report = None

    @staticmethod
    def _calculate_percentage(value,total):
        if total ==0:
            return None
        return round((value/total)*100,2)

    def _compare_rows(self):

        original_rows = len(self.original_data)
        final_rows = len(self.cleaned_data)

        removed_rows = original_rows - final_rows

        return{
            "original_rows": original_rows,
            "final_rows": final_rows,
            "removed_rows": removed_rows,
            "retention_percentage":self._calculate_percentage(
                final_rows,
                original_rows
            ),
            "reduction_percentage":self._calculate_percentage(
                removed_rows,
                original_rows
            )
        }

    def _compare_columns(self):
        return {
            "original_columns": len(
                self.original_data.columns
            ),
            "final_columns": len(
                self.cleaned_data.columns
            ),
            "removed_columns": self.cleaning_report.get(
                "empty_columns_removed", 0
            ),
            "renamed_columns": self.cleaning_report.get(
                "columns_renamed", {}
            )
        }

    def _compare_missing_values(self):

        original_missing = int(
            self.original_data.isna().sum().sum()
        )
        final_missing = int(
            self.cleaned_data.isna().sum().sum()
        )

        reduced_missing = original_missing - final_missing

        return{
            "original_missing_values": original_missing,
            "final_missing_values": final_missing,
            "missing_values_reduced": reduced_missing,
            "reduction_percentage": self._calculate_percentage(
                reduced_missing,
                original_missing
            )
        }

    def _compare_duplicates(self):
        return{
            "original_exact_duplicates":int(
                self.original_data.duplicated().sum()
            ),
            "duplicates_removed": self.cleaning_report.get(
                "duplicates_removed",0
            ),
            "final_exact_duplicates": int(
                self.cleaned_data.duplicated().sum()
            )
        }

    def _compare_validation(self):
        original_issues = self.original_validation["total_issues"]
        final_issues = self.final_validation["total_issues"]

        return{
            "original_issues":original_issues,
            "final_issues":final_issues,
            "issues_reduced":original_issues - final_issues,
            "final_critical":self.final_validation["critical"],
            "final_errors":self.final_validation["errors"],
            "final_warning":self.final_validation["warnings"]
        }
    def audit(self):
        self.report = {
            "metadata":{
                "audit_id":self.audit_id,
                "generated_at": datetime.now(
                    timezone.utc
                ).isoformat()
            },
            "rows":self._compare_rows(),
            "columns":self._compare_columns(),
            "missing_values":self._compare_missing_values(),
            "duplicates":self._compare_duplicates(),
            "validation":self._compare_validation(),
            "cleaning":self.cleaning_report
        }

        return self.report

    def get_summary_dataframe(self):

        if self.report is None:
            self.audit()

        rows= []

        for category , indicators in self.report.items():
            if category in ["metadata","cleaning"]:
                continue

            for indicator,value in indicators.items():
                rows.append({
                    "category":category,
                    "indicator":indicator,
                    "value":value
                })
        return pd.DataFrame(rows)

        
        