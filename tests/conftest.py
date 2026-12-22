import pytest
import pandas as pd

@pytest.fixture
def sample_dataframe():

    return pd.DataFrame({
        "Nome do cliente ":[
            " João ",
            "Maria",
            "João",
            "Pedro",
            None,
            "Ana"
        ],
        "Produto":[
            "Camiseta",
            "Calça",
            "Camiseta",
            "Boné",
            None,
            None
        ],

        "Valor":[
            50,
            120,
            50,
            35,
            None,
            80
        ]
    })

@pytest.fixture

def sample_file(tmp_path,sample_dataframe):

    file_path = tmp_path / "vendas.xlsx"

    sample_dataframe.to_excel(
        file_path,
        index=False
    )

    return file_path