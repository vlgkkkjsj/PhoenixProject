from pathlib import Path

from modules.importer import import_file
from modules.cleaner import DataCleaner
from modules.data_profiler import DataProfiler
from modules.data_validator import DataValidator
from modules.data_auditor import DataAuditor
from modules.exporter import export_excel
from modules.data_type_converter import DataTypeConverter

class DataPipeline:

    def __init__(
        self,
        input_file,
        required_columns=None,
        numeric_columns=None,
        date_columns=None,
        sheet_name=0,
        header=0,
        separator=None,
        encoding="utf-8-sig"
    ):

        self.input_file = Path(input_file)

        self.required_columns = list(
            required_columns or []
        )

        self.numeric_columns = list(
            numeric_columns or []
        )

        self.date_columns = list(
            date_columns or []
        )

        self.sheet_name = sheet_name

        self.header = header

        self.separator = separator

        self.encoding = encoding

        self.results = None

    def _import_data(self):

        if not self.input_file.is_file():

            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.input_file}"
            )

        return import_file(
            str(self.input_file),
            sheet_name=self.sheet_name,
            header=self.header,
            separator=self.separator,
            encoding=self.encoding
        )


    def _profile_data(self,dataframe):

        profiler = DataProfiler(dataframe)

        return {
            "report":profiler.profile(),
            "columns_table": profiler.get_columns_dataframe(),
            "numeric_table": profiler.get_numeric_summary_dataframe()
        }

    def _validate_data(self,dataframe,column_mapping=None):

        column_mapping = column_mapping or {}

        required = [
            column_mapping.get(column,column)
            for column in self.required_columns
        ]
        numeric = [
            column_mapping.get(column,column)
            for column in self.numeric_columns
        ]
        dates = [
            column_mapping.get(column,column)
            for column in self.date_columns
        ]
        validator = DataValidator(
            dataframe,
            required_columns = required,
            numeric_columns=numeric,
            date_columns=dates
        )

        return validator.validate()

    def _clean_data(self,dataframe):

        cleaner = DataCleaner(
            dataframe.copy(deep=True)
        )
        return cleaner.clean()

    def _convert_data_types(self, dataframe):

        converter = DataTypeConverter(
            dataframe=dataframe,
            numeric_columns=self.numeric_columns,
            date_columns=self.date_columns
        )

        return converter.convert()


    def run(self):

        self.results = None

        original_data = self._import_data()

        original_profile = self._profile_data(
            original_data
        )

        cleaned_data, cleaning_report = self._clean_data(
            original_data
        )

        renamed_columns = cleaning_report.get(
            "columns_renamed", {}
        )

        reverse_mapping = {
            new_name: old_name
            for old_name, new_name in renamed_columns.items()
        }

        original_validation = self._validate_data(
            original_data,
            column_mapping=reverse_mapping
        )

        pre_conversion_validation = self._validate_data(
            cleaned_data
        )

        converted_data, conversion_report = (
            self._convert_data_types(
                cleaned_data
            )
        )

        final_profile = self._profile_data(
            converted_data
        )

        final_validation = self._validate_data(
            converted_data
        )

        auditor = DataAuditor(
            original_data=original_data,
            cleaned_data=converted_data,
            cleaning_report=cleaning_report,
            original_validation=original_validation,
            final_validation=final_validation
        )

        audit_report = auditor.audit()

        audit_report["type_conversion"] = (
            conversion_report
        )

        self.results = {
            "original_data": original_data,
            "cleaned_data": converted_data,
            "pre_conversion_data": cleaned_data,
            "original_profile": original_profile,
            "final_profile": final_profile,
            "cleaning_report": cleaning_report,
            "conversion_report": conversion_report,
            "original_validation": original_validation,
            "pre_conversion_validation": pre_conversion_validation,
            "final_validation": final_validation,
            "audit_report": audit_report,
            "audit_table": auditor.get_summary_dataframe()
        }

        return self.results


    def export(self,output_file):

        if self.results is None:
            raise RuntimeError(
                "Execute o pipeline antes de exportar."
            )
        output_path = Path(output_file)

        if output_path.resolve() == self.input_file.resolve():
            raise ValueError(
                "O arquivo de saída não pode sobrescrever"
                "o arquivo original."
            )
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )
        export_excel(
            self.results["cleaned_data"],
            str(output_path)
        )

        return str(output_path)

        