
import DAL

def test_db_insert_and_read(tmp_path, monkeypatch):
    test_db = tmp_path / "projects.db"
    monkeypatch.setattr(DAL, "DB_PATH", test_db)
    DAL.init_db()
    DAL.add_project("T","D","i.png")
    rows = DAL.all_projects()
    assert rows and rows[0]["Title"] == "T"
