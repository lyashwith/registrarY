#This is completely AI GENERATED code for automated tests,remaining all are HUMAN CODED and with some small helps from ai.
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parent.parent
APP_DIR = REPO_ROOT / "registrarY"

if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

# Ensure os.get_terminal_size() succeeds in non-TTY test runners during import
with patch("os.get_terminal_size", return_value=os.terminal_size((80, 24))):
    os.chdir(REPO_ROOT)
    import storage
    import registrarY


class RegistrarYTestBase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.orig_cwd = os.getcwd()
        os.chdir(self.temp_dir.name)
        registrarY.set_database_name("testdb")

    def tearDown(self):
        os.chdir(self.orig_cwd)
        self.temp_dir.cleanup()

    def write_schema(self, schema=None):
        if schema is None:
            schema = {"id": {"name": "str", "age": "int", "score": "float"}}
        with open("custom_schema-testdb.eLs", "w", encoding="utf-8") as f:
            json.dump(schema, f)

    def write_db(self, data=None):
        if data is None:
            data = {}
        with open("testdb.eL", "w", encoding="utf-8") as f:
            json.dump(data, f)


class TestStorageBridge(RegistrarYTestBase):
    def test_storage_dump_database_writes_json_via_engine(self):
        payload = {"101": {"name": "Arun", "age": 18}}
        status = storage.dump_database(payload, "bridge_test")
        self.assertEqual(status, 0)

        out_file = Path("bridge_test.eL")
        self.assertTrue(out_file.exists())
        with out_file.open("r", encoding="utf-8") as f:
            self.assertEqual(json.load(f), payload)


class TestLoadersAndSchema(RegistrarYTestBase):
    def test_load_database_valid_and_corrupted(self):
        self.write_db({"1": {"name": "A"}})
        self.assertEqual(registrarY.load_database(), {"1": {"name": "A"}})

        Path("testdb.eL").write_text("{bad json", encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(registrarY.load_database(), {})

    def test_load_custom_schema_valid_and_corrupted(self):
        self.write_schema({"id": {"name": "str"}})
        self.assertEqual(registrarY.load_custom_schema(), {"id": {"name": "str"}})

        Path("custom_schema-testdb.eLs").write_text("", encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(registrarY.load_custom_schema(), {})

    def test_custom_schema_creation(self):
        inputs = iter(["id", "name;str,age;int,score;float"])
        with patch("builtins.input", side_effect=inputs), redirect_stdout(io.StringIO()):
            registrarY.custom_schema()

        with open("custom_schema-testdb.eLs", "r", encoding="utf-8") as f:
            saved = json.load(f)
        self.assertEqual(saved, {"id": {"name": "str", "age": "int", "score": "float"}})


class TestCRUDOperations(RegistrarYTestBase):
    def test_add_custom_data_typed_and_duplicate_rejection(self):
        self.write_schema()
        self.write_db({"101": {"name": "Existing", "age": 20, "score": 88.5}})

        # Add 2 entries: first is duplicate "101", second is new "102"
        inputs = iter(["2", "101", "102", "Arun", "18", "93.17"])
        buf = io.StringIO()
        with patch("builtins.input", side_effect=inputs), redirect_stdout(buf):
            registrarY.add_custom_data()

        db = registrarY.load_database()
        self.assertEqual(db["101"]["name"], "Existing")
        self.assertEqual(db["102"], {"name": "Arun", "age": 18, "score": 93.17})
        self.assertIn("Primary key already exists", buf.getvalue())

    def test_add_custom_data_requires_non_empty_schema(self):
        self.write_schema({})
        self.write_db({})
        buf = io.StringIO()
        with redirect_stdout(buf):
            registrarY.add_custom_data()
        self.assertIn("No schema found", buf.getvalue())

    def test_table_loader_all_and_single(self):
        self.write_schema()
        db = {
            "101": {"name": "Arun", "age": 18, "score": 93.5},
            "102": {"name": "Bala", "age": 19, "score": 85.0},
        }
        headers, rows = registrarY.table_loader(db, "all", "")
        self.assertEqual(headers, ["id", "name", "age", "score"])
        self.assertEqual(len(rows), 2)

        headers_s, rows_s = registrarY.table_loader(db, "single", "102")
        self.assertEqual(headers_s, ["id", "name", "age", "score"])
        self.assertEqual(rows_s, [["102", "Bala", 19, 85.0]])

    def test_view_all_and_search_database(self):
        self.write_schema()
        self.write_db({"101": {"name": "Arun", "age": 18, "score": 93.5}})

        buf_all = io.StringIO()
        with redirect_stdout(buf_all):
            registrarY.view_all()
        self.assertIn("Arun", buf_all.getvalue())

        buf_found = io.StringIO()
        with redirect_stdout(buf_found):
            registrarY.search_database("101")
        self.assertIn("Arun", buf_found.getvalue())

        buf_missing = io.StringIO()
        with redirect_stdout(buf_missing):
            registrarY.search_database("999")
        self.assertIn("not found", buf_missing.getvalue())

    def test_update_database_keeps_blank_and_validates_types(self):
        self.write_schema()
        self.write_db({"101": {"name": "Arun", "age": 18, "score": 90.0}})

        # Search "101", keep name (""), invalid age "abc" then "19", update score "95.5"
        inputs = iter(["101", "", "abc", "19", "95.5"])
        buf = io.StringIO()
        with patch("builtins.input", side_effect=inputs), redirect_stdout(buf):
            registrarY.update_database()

        db = registrarY.load_database()
        self.assertEqual(db["101"], {"name": "Arun", "age": 19, "score": 95.5})
        self.assertIn("Invalid value!", buf.getvalue())

    def test_delete_data_database_confirm_and_cancel(self):
        self.write_schema()
        self.write_db({
            "101": {"name": "Arun", "age": 18, "score": 90.0},
            "102": {"name": "Bala", "age": 19, "score": 80.0},
        })

        with patch("builtins.input", side_effect=["101", "n"]), redirect_stdout(io.StringIO()):
            registrarY.delete_data_database()
        self.assertIn("101", registrarY.load_database())

        with patch("builtins.input", side_effect=["101", "y"]), redirect_stdout(io.StringIO()):
            registrarY.delete_data_database()
        self.assertNotIn("101", registrarY.load_database())
        self.assertIn("102", registrarY.load_database())

    @unittest.skipUnless(importlib.util.find_spec("openpyxl") is not None, "openpyxl not installed")
    def test_export_file_as_excel(self):
        import openpyxl

        self.write_schema()
        db = {"101": {"name": "Arun", "age": 18, "score": 93.5}}
        self.write_db(db)

        registrarY.export_file_as_excel(db)
        xlsx_path = Path("testdb.xlsx")
        self.assertTrue(xlsx_path.exists())

        wb = openpyxl.load_workbook(xlsx_path)
        ws = wb["testdb"]
        self.assertEqual([cell.value for cell in ws[1]], ["id", "name", "age", "score"])
        self.assertTrue(all(cell.font.bold for cell in ws[1]))
        self.assertEqual([cell.value for cell in ws[2]], ["101", "Arun", 18, 93.5])


if __name__ == "__main__":
    unittest.main()
