import ast
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path
from unittest.mock import MagicMock, patch

import pandas as pd

import data.loader as loader


class CarregarVendasHoraTests(unittest.TestCase):
    def setUp(self):
        loader.carregar_vendas_hora.clear()

    def tearDown(self):
        loader.carregar_vendas_hora.clear()

    @patch("data.loader.pd.read_sql_query")
    @patch("data.loader.get_connection")
    def test_consulta_parametrizada_e_converte_tipos(self, get_connection, read_sql):
        conn = MagicMock()
        get_connection.return_value = conn
        read_sql.return_value = pd.DataFrame(
            {
                "data": [date(2026, 2, 1)],
                "hora": [Decimal("11")],
                "faturamento": [Decimal("123.45")],
                "cupons": [Decimal("3")],
                "ticket": [Decimal("41.15")],
            }
        )

        resultado = loader.carregar_vendas_hora(2026, 2)

        sql, received_conn = read_sql.call_args.args
        self.assertIn("FROM vendas_hora", sql)
        self.assertIn("data >= %s AND data < %s", sql)
        self.assertIs(received_conn, conn)
        self.assertEqual(
            read_sql.call_args.kwargs["params"],
            (date(2026, 2, 1), date(2026, 3, 1)),
        )
        self.assertEqual(str(resultado["hora"].dtype), "int64")
        self.assertEqual(str(resultado["faturamento"].dtype), "float64")
        self.assertEqual(str(resultado["cupons"].dtype), "int64")
        self.assertEqual(str(resultado["ticket"].dtype), "float64")
        conn.commit.assert_called_once_with()
        conn.rollback.assert_not_called()
        conn.close.assert_called_once_with()

    @patch("data.loader.pd.read_sql_query")
    @patch("data.loader.get_connection")
    def test_dezembro_usa_janeiro_do_ano_seguinte(self, get_connection, read_sql):
        conn = MagicMock()
        get_connection.return_value = conn
        read_sql.return_value = pd.DataFrame(
            columns=["data", "hora", "faturamento", "cupons", "ticket"]
        )

        resultado = loader.carregar_vendas_hora(2026, 12)

        self.assertTrue(resultado.empty)
        self.assertEqual(
            read_sql.call_args.kwargs["params"],
            (date(2026, 12, 1), date(2027, 1, 1)),
        )
        conn.commit.assert_called_once_with()
        conn.close.assert_called_once_with()

    @patch("data.loader.pd.read_sql_query")
    @patch("data.loader.get_connection")
    def test_falha_reverte_transacao_fecha_conexao_e_propaga(self, get_connection, read_sql):
        conn = MagicMock()
        get_connection.return_value = conn
        read_sql.side_effect = RuntimeError("falha simulada")

        with self.assertRaisesRegex(RuntimeError, "falha simulada"):
            loader.carregar_vendas_hora(2026, 1)

        conn.rollback.assert_called_once_with()
        conn.commit.assert_not_called()
        conn.close.assert_called_once_with()

    @patch("data.loader.pd.read_sql_query")
    @patch("data.loader.get_connection")
    def test_cache_reutiliza_resultado_e_clear_invalida(self, get_connection, read_sql):
        conn = MagicMock()
        get_connection.return_value = conn
        read_sql.return_value = pd.DataFrame(
            columns=["data", "hora", "faturamento", "cupons", "ticket"]
        )

        loader.carregar_vendas_hora(2026, 4)
        loader.carregar_vendas_hora(2026, 4)
        self.assertEqual(read_sql.call_count, 1)

        pd.testing.assert_frame_equal(
            loader.carregar_vendas_hora(2026, 4),
            pd.DataFrame(columns=["data", "hora", "faturamento", "cupons", "ticket"]),
        )
        loader.st.cache_data.clear()
        loader.carregar_vendas_hora(2026, 4)
        self.assertEqual(read_sql.call_count, 2)


class DashboardVendasHoraTests(unittest.TestCase):
    def test_dashboard_preserva_media_e_dependencias_drive_externas_ao_indicador(self):
        dashboard_path = Path(__file__).parents[1] / "dashboard.py"
        source = dashboard_path.read_text(encoding="utf-8")
        indicador = source.split("VENDAS POR HORA (MÉDIA DO MÊS)", 1)[1].split(
            "📌 PROJEÇÕES", 1
        )[0]

        self.assertIn("carregar_vendas_hora(int(ano), int(mes))", indicador)
        self.assertIn('"faturamento": "mean"', indicador)
        self.assertIn('"cupons": "mean"', indicador)
        self.assertIn('"ticket": "mean"', indicador)
        self.assertNotIn("listar_arquivos(", indicador)
        self.assertNotIn("baixar_arquivo(", indicador)
        self.assertIn("listar_arquivos(", source)
        self.assertIn("baixar_arquivo(", source)

        dias = pd.DataFrame(
            {
                "hora": [11, 11],
                "faturamento": [100.0, 200.0],
                "cupons": [2, 4],
                "ticket": [50.0, 50.0],
            }
        )
        medias = dias.groupby("hora").agg(
            {"faturamento": "mean", "cupons": "mean", "ticket": "mean"}
        )
        self.assertEqual(medias.loc[11, "faturamento"], 150.0)
        self.assertEqual(medias.loc[11, "cupons"], 3.0)
        self.assertEqual(medias.loc[11, "ticket"], 50.0)

        # Parse the file too, so this focused integration check catches syntax errors.
        ast.parse(source)


if __name__ == "__main__":
    unittest.main()
