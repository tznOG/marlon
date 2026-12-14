import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from marlon import database
from marlon.helpers import emblema_autocomplete_admin, formatar_moeda, numero_para_ordinal


class PureHelpersTests(unittest.TestCase):
    def test_ordinal_first_ten(self):
        expected = ["primeiro", "segundo", "terceiro", "quarto", "quinto",
                    "sexto", "sétimo", "oitavo", "nono", "décimo"]
        for n, label in enumerate(expected, start=1):
            self.assertEqual(numero_para_ordinal(n), label)

    def test_ordinal_beyond_ten_uses_number(self):
        self.assertEqual(numero_para_ordinal(0), "0º")
        self.assertEqual(numero_para_ordinal(11), "11º")
        self.assertEqual(numero_para_ordinal(42), "42º")

    def test_formatar_moeda_groups_thousands_with_dots(self):
        self.assertEqual(formatar_moeda(0), "0")
        self.assertEqual(formatar_moeda(999), "999")
        self.assertEqual(formatar_moeda(1234567), "1.234.567")
        self.assertEqual(formatar_moeda(-1500), "-1.500")


class AutocompleteAdminTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="marlon-helpers-")
        self.addCleanup(self.temp.cleanup)
        self.setting = patch.object(database, "DATABASE_PATH", str(Path(self.temp.name) / "test.db"))
        self.setting.start()
        self.addCleanup(self.setting.stop)
        database.init_db()
        with closing(database.connect()) as db, db:
            db.executemany("INSERT INTO emblemas (nome) VALUES (?)", [("Lenda",), ("Boss",)])

    async def test_todos_comes_first_for_to_prefix(self):
        choices = await emblema_autocomplete_admin(SimpleNamespace(), "to")
        self.assertEqual([c.value for c in choices], ["TODOS"])   # neither seeded name contains "to"
        choices = await emblema_autocomplete_admin(SimpleNamespace(), "")
        self.assertEqual([c.value for c in choices], ["TODOS", "Boss", "Lenda"])

    async def test_no_todos_prefix_for_other_text(self):
        choices = await emblema_autocomplete_admin(SimpleNamespace(), "xyz")
        self.assertEqual(choices, [])
