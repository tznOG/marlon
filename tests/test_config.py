import importlib
import os
import unittest
from unittest.mock import patch

from marlon import config


def reload_config(**env):
    clean = {k: v for k, v in os.environ.items() if k not in ("ID_CARGO_MEMBRO", "ID_CANAL_LOGS")}
    with patch.dict(os.environ, {**clean, **env}, clear=True):
        return importlib.reload(config)


class ConfigIntEnvTests(unittest.TestCase):
    def test_defaults_when_unset(self):
        cfg = reload_config()
        self.assertEqual(cfg.ID_CARGO_MEMBRO, 0)
        self.assertEqual(cfg.ID_CANAL_LOGS, 0)

    def test_valid_numbers(self):
        cfg = reload_config(ID_CARGO_MEMBRO="123", ID_CANAL_LOGS="456")
        self.assertEqual(cfg.ID_CARGO_MEMBRO, 123)
        self.assertEqual(cfg.ID_CANAL_LOGS, 456)

    def test_empty_and_invalid_fall_back_to_default(self):
        cfg = reload_config(ID_CARGO_MEMBRO="", ID_CANAL_LOGS="abc")
        self.assertEqual(cfg.ID_CARGO_MEMBRO, 0)
        self.assertEqual(cfg.ID_CANAL_LOGS, 0)
        cfg = reload_config(ID_CARGO_MEMBRO="1.5")
        self.assertEqual(cfg.ID_CARGO_MEMBRO, 0)
