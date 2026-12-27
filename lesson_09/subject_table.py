from sqlalchemy import create_engine, text


class SubjectTable:
    def __init__(self, db_url):
        engine = create_engine(db_url)
        self.db = engine.connect().execution_options(
            isolation_level="AUTOCOMMIT"
        )

    def add(self, subject_id, title):
        sql = text(
            "insert into subject (subject_id, subject_title) "
            "values (:id, :title)"
        )
        self.db.execute(sql, dict(id=subject_id, title=title))

    def update(self, subject_id, new_title):
        sql = text(
            "update subject set subject_title = :title "
            "where subject_id = :id"
        )
        self.db.execute(sql, dict(title=new_title, id=subject_id))

    def get_by_id(self, subject_id):
        sql = text(
            "select subject_title from subject where subject_id = :id"
        )
        row = self.db.execute(sql, dict(id=subject_id)).fetchone()
        if row is None:
            return None
        return row[0]

    def delete(self, subject_id):
        sql = text("delete from subject where subject_id = :id")
        self.db.execute(sql, dict(id=subject_id))
