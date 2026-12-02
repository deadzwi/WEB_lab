"""Сравнить планы одного запроса в изолированной копии схемы."""
from pathlib import Path
from tempfile import TemporaryDirectory
from app.main import create_app
from app.db import database
from app.orders import LIST_SQL

if __name__ == "__main__":
    with TemporaryDirectory() as folder, create_app(str(Path(folder) / "plan.db")).app_context():
        db = database()
        for title in ["С индексом", "После удаления индекса во временной базе"]:
            print(title)
            for row in db.execute("EXPLAIN QUERY PLAN " + LIST_SQL + " -- " + title, (1,)):
                print(row["detail"])
            if title == "С индексом":
                db.execute("DROP INDEX orders_buyer_id")
