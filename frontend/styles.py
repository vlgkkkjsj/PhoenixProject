
import streamlit as st


def apply_custom_styles():

    st.markdown(
        """
        <style>

        /* Aplicação */

        .stApp {
            background-color: #080808;
            color: #F5F5F5;
        }

        .block-container {
            padding-top: 2.5rem;
            padding-bottom: 3rem;
            max-width: 1600px;
        }

        /* Sidebar */

        [data-testid="stSidebar"] {
            background-color: #101010;
            border-right: 1px solid #292929;
        }

        [data-testid="stSidebar"] h1 {
            font-size: 1.5rem;
            letter-spacing: 1px;
            font-weight: 700;
        }

        [data-testid="stSidebar"] label {
            transition: background-color 0.15s ease;
            border-radius: 6px;
        }

        [data-testid="stSidebar"] label:hover {
            background-color: #1C1C1C;
        }

        /* Tipografia */

        h1 {
            font-weight: 700 !important;
            letter-spacing: -1px;
        }

        h2, h3 {
            font-weight: 600 !important;
            letter-spacing: -0.4px;
        }

        [data-testid="stCaptionContainer"] {
            color: #A3A3A3;
        }

        /* Indicadores */

        [data-testid="stMetric"] {
            background-color: #141414;
            border: 1px solid #292929;
            border-radius: 10px;
            padding: 20px;
            min-height: 110px;
            transition: border-color 0.15s ease;
        }

        [data-testid="stMetric"]:hover {
            border-color: #525252;
        }

        [data-testid="stMetricValue"] {
            font-weight: 600;
            color: #F5F5F5;
        }

        [data-testid="stMetricLabel"] {
            color: #A3A3A3;
        }

        /* Botões */

        .stButton button,
        .stDownloadButton button,
        .stFormSubmitButton button {
            border-radius: 8px;
            min-height: 42px;
            font-weight: 600;
            transition: all 0.15s ease;
        }

        .stButton button:hover,
        .stDownloadButton button:hover,
        .stFormSubmitButton button:hover {
            background-color: #262626;
            border-color: #737373;
            color: #FFFFFF;
        }

        /* Campos de entrada */

        [data-baseweb="input"],
        [data-baseweb="select"] {
            border-radius: 8px;
        }

        /* Multiselect */

        [data-baseweb="tag"] {
            background-color: #303030 !important;
            color: #F5F5F5 !important;
            border: 1px solid #525252;
        }

        [data-baseweb="tag"] span {
            color: #F5F5F5 !important;
        }

        /* Tabelas */

        [data-testid="stDataFrame"],
        [data-testid="stDataEditor"] {
            border-radius: 8px;
            overflow: hidden;
        }

        /* Upload */

        [data-testid="stFileUploaderDropzone"] {
            background-color: #141414;
            border: 1px dashed #525252;
            border-radius: 10px;
            padding: 24px;
        }

        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: #A3A3A3;
        }

        /* Divisores */

        hr {
            border-color: #292929 !important;
        }

        /* Formulários */

        [data-testid="stForm"] {
            border: 1px solid #292929;
            border-radius: 10px;
            padding: 20px;
        }

        /* Scrollbar */

        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }

        ::-webkit-scrollbar-track {
            background: #101010;
        }

        ::-webkit-scrollbar-thumb {
            background: #404040;
            border-radius: 10px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: #737373;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

