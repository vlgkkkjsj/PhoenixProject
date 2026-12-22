
import pytest

from modules.data_pipeline import DataPipeline


def test_pipeline_execution(sample_file):

    pipeline = DataPipeline(
        input_file=sample_file,
        required_columns=[
            "nome_do_cliente",
            "produto",
            "valor"
        ],
        numeric_columns=["valor"]
    )

    results = pipeline.run()

    assert len(results["original_data"]) == 6

    assert len(results["cleaned_data"]) == 4

    assert results["final_validation"]["warnings"] == 1

    assert results["audit_report"]["rows"]["removed_rows"] == 2


def test_pipeline_export(sample_file, tmp_path):

    pipeline = DataPipeline(sample_file)

    pipeline.run()

    output_file = tmp_path / "tratado.xlsx"

    pipeline.export(output_file)

    assert output_file.is_file()


def test_export_before_execution(sample_file, tmp_path):

    pipeline = DataPipeline(sample_file)

    with pytest.raises(RuntimeError):

        pipeline.export(
            tmp_path / "tratado.xlsx"
        )


def test_prevent_original_overwrite(sample_file):

    pipeline = DataPipeline(sample_file)

    pipeline.run()

    with pytest.raises(ValueError):

        pipeline.export(sample_file)
