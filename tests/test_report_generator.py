
import pytest

from openpyxl import load_workbook

from modules.data_pipeline import DataPipeline
from modules.report_generator import ReportGenerator


@pytest.fixture
def report_generator(sample_file):

    pipeline = DataPipeline(sample_file)

    results = pipeline.run()

    return ReportGenerator(results)


def test_generate_report(report_generator, tmp_path):

    output_file = tmp_path / "relatorio.xlsx"

    report_generator.generate(output_file)

    assert output_file.is_file()


def test_report_sheets(report_generator, tmp_path):

    output_file = tmp_path / "relatorio.xlsx"

    report_generator.generate(output_file)

    workbook = load_workbook(output_file)

    try:

        expected_sheets = [
            "Resumo Executivo",
            "Dados Originais",
            "Dados Tratados",
            "Limpeza",
            "Conversões",
            "Valores Inválidos",
            "Perfil dos Dados",
            "Estatísticas",
            "Validação",
            "Auditoria"
        ]

        assert workbook.sheetnames == expected_sheets

        assert workbook["Dados Originais"].max_row == 7

        assert workbook["Dados Tratados"].max_row == 5

        assert workbook["Validação"].max_row == 6

        summary = workbook["Resumo Executivo"]

        assert summary["E4"].value == 4

        assert summary["F4"].value == 1

        assert len(summary._charts) == 1

    finally:

        workbook.close()


def test_prevent_overwrite(report_generator, tmp_path):

    output_file = tmp_path / "relatorio.xlsx"

    report_generator.generate(output_file)

    with pytest.raises(FileExistsError):

        report_generator.generate(output_file)


def test_allow_overwrite(report_generator, tmp_path):

    output_file = tmp_path / "relatorio.xlsx"

    report_generator.generate(output_file)

    report_generator.generate(
        output_file,
        overwrite=True
    )

    assert output_file.is_file()


def test_invalid_extension(report_generator, tmp_path):

    with pytest.raises(ValueError):

        report_generator.generate(
            tmp_path / "relatorio.csv"
        )
