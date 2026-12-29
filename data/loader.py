import pandas as pd
import streamlit as st
from datetime import date

from database.connection import get_connection


@st.cache_data(ttl=300)
def carregar_vendas_hora(ano: int, mes: int) -> pd.DataFrame:
    """Carrega as vendas por hora do mês selecionado."""
    data_inicio = date(ano, mes, 1)
    if mes == 12:
        data_fim = date(ano + 1, 1, 1)
    else:
        data_fim = date(ano, mes + 1, 1)

    consulta = """
        SELECT data, hora, faturamento, cupons, ticket
        FROM vendas_hora
        WHERE data >= %s AND data < %s
        ORDER BY data, hora
    """

    conn = get_connection()
    try:
        df = pd.read_sql_query(
            consulta,
            conn,
            params=(data_inicio, data_fim),
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

    # psycopg2 pode devolver NUMERIC como Decimal/object. Converter para
    # tipos numéricos nativos garante compatibilidade com Pandas e Plotly.
    if not df.empty:
        df["hora"] = pd.to_numeric(df["hora"], errors="raise").astype("int64")
        df["faturamento"] = pd.to_numeric(
            df["faturamento"], errors="raise"
        ).astype("float64")
        df["cupons"] = pd.to_numeric(df["cupons"], errors="raise").astype("int64")
        df["ticket"] = pd.to_numeric(df["ticket"], errors="raise").astype("float64")

    return df


def carregar_tabela(conn, nome_tabela):
    """
    Carrega uma tabela do banco de forma segura.
    """
    try:
        df = pd.read_sql(f"SELECT * FROM {nome_tabela}", conn)
        #print(f"✅ Tabela '{nome_tabela}' carregada ({len(df)} registros)")
        return df

    except Exception as e:
        print(f"⚠️ Erro ao carregar tabela '{nome_tabela}': {e}")
        return pd.DataFrame()

@st.cache_data(ttl=300)
def carregar_dados():
    """
    Carrega todas as tabelas do banco e retorna um dicionário de DataFrames.
    """

    tabelas = {
        "base_fat": "base_fat",
        "base_comissao": "comissao_colaborador",
        "base_perdas": "perdas",
        "base_produtos": "venda_produtos",
        "base_colaboradores": "colaboradores",
    }

    dados = {}

    # 🔥 conexão segura
    with get_connection() as conn:

        for chave, tabela in tabelas.items():
            dados[chave] = carregar_tabela(conn, tabela)

    # 🔥 GARANTIA DE CHAVES (EVITA KeyError)
    for chave in tabelas.keys():
        if chave not in dados:
            dados[chave] = pd.DataFrame()

    # 🔍 DEBUG FINAL
    #print("\n📦 DADOS CARREGADOS:")
    for chave, df in dados.items():
        print(f"{chave}: {df.shape}")

    return dados
