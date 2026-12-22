from modules.data_pipeline import DataPipeline
from modules.report_generator import ReportGenerator

def print_section(title):
    print(f"\n{title}")
    print("-" * 45)


def print_dictionary(report):
    for key, value in report.items():
        print(f"{key}: {value}")


def print_validation_report(report):
    print(f"Registros analisados: {report['total_rows']}")
    print(f"Problemas encontrados: {report['total_issues']}")
    print(f"Problemas críticos: {report['critical']}")
    print(f"Erros: {report['errors']}")
    print(f"Avisos: {report['warnings']}")

    for issue in report["issues"]:
        print(f"\n[{issue['severity'].upper()}]")
        print(f"Categoria: {issue['category']}")
        print(f"Coluna: {issue['column']}")
        print(f"Descrição: {issue['message']}")
        print(f"Linhas: {issue['rows']}")


def main():

    print("=" * 45)
    print("             PhoenixProject")
    print("=" * 45)

    pipeline = DataPipeline(
        input_file="sample_data/vendas.xlsx",
        required_columns=[
            "nome_do_cliente",
            "produto",
            "valor"
        ],
        numeric_columns=["valor"]
    )

    results = pipeline.run()

    print(
        f"\nRegistros importados: "
        f"{len(results['original_data'])}"
    )

    print_section("DIAGNÓSTICO DOS DADOS ORIGINAIS")

    print_dictionary(
        results["original_profile"]["report"]["summary"]
    )

    print_section("VALIDAÇÃO INICIAL")

    print_validation_report(
        results["original_validation"]
    )

    print_section("RELATÓRIO DE LIMPEZA")

    print_dictionary(
        results["cleaning_report"]
    )

    print_section("DIAGNÓSTICO DOS DADOS TRATADOS")

    print_dictionary(
        results["final_profile"]["report"]["summary"]
    )

    print_section("ANÁLISE DAS COLUNAS")

    print(
        results["final_profile"]["columns_table"]
        .to_string(index=False)
    )

    print_section("ESTATÍSTICAS NUMÉRICAS")

    print(
        results["final_profile"]["numeric_table"]
        .to_string(index=False)
    )

    print_section("VALIDAÇÃO FINAL")

    print_validation_report(
        results["final_validation"]
    )

    print_section("RELATÓRIO DE AUDITORIA")

    metadata = results["audit_report"]["metadata"]

    print(f"ID: {metadata['audit_id']}")
    print(f"Data: {metadata['generated_at']}")

    print(
        results["audit_table"].to_string(index=False)
    )


    output_file = pipeline.export(
        "sample_data/vendas_tratadas.xlsx"
    )

    print_section("GERAÇÃO DO RELATÓRIO")

    report_generator = ReportGenerator(results)

    report_file = report_generator.generate(
        "sample_data/PhoenixProject_Report.xlsx",
        overwrite=True
    )

    print("\nPROCESSAMENTO CONCLUÍDO!")
    print(f"Dados tratados: {output_file}")
    print(f"Relatório completo: {report_file}")


if __name__ == "__main__":
    main()
