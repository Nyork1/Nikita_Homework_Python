import os
from dotenv import load_dotenv
from lesson_09.subject_table import SubjectTable


load_dotenv()
db_url = os.getenv("DB_URL")
db = SubjectTable(db_url)


def test_add_subject():
    db.add(9991, "Математика")
    title = db.get_by_id(9991)
    db.delete(9991)

    assert title == "Математика"


def test_update_subject():
    db.add(9992, "Чтение")
    db.update(9992, "Литература")
    title = db.get_by_id(9992)
    db.delete(9992)

    assert title == "Литература"


def test_delete_subject():
    db.add(9993, "Физкультура")
    db.delete(9993)
    title = db.get_by_id(9993)

    assert title is None
