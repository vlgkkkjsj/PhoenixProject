from modules.cleaner import DataCleaner

def test_remove_duplicates(sample_dataframe):

    cleaner = DataCleaner(sample_dataframe)

    cleaned_data,report = cleaner.clean()

    assert report["duplicates_removed"] == 1

    assert cleaned_data.duplicated().sum() == 0

def test_remove_empty_rows(sample_dataframe):

    cleaner = DataCleaner(sample_dataframe)

    cleaned_data, report = cleaner.clean()

    assert report["empty_rows_removed"] == 1

    assert len(cleaned_data) == 4


def test_normalize_columns(sample_dataframe):

    cleaner = DataCleaner(sample_dataframe)

    cleaned_data,report = cleaner.clean()

    assert list(cleaned_data.columns) == [
        "nome_do_cliente",
        "produto",
        "valor"
    ]

    def test_preserve_original_data(sample_dataframe):

        original_copy = sample_dataframe.copy(deep=True)

        cleaner = DataCleaner(sample_dataframe)

        cleaner.clean()

        assert sample_dataframe.equals(original_copy)