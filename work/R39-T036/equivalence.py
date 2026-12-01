import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path("2-Working-With-Data/05-relational-databases/applied-labs/r39-t036").resolve()))
from example import create_items_table, get_items_by_category


def baseline_query(connection, category):
    cursor = connection.execute(
        "SELECT name FROM items WHERE category = ? ORDER BY name",
        (category,),
    )
    return [row[0] for row in cursor.fetchall()]


db = sqlite3.connect(":memory:")
create_items_table(db)

for category in ["drink", "food", "unknown", "drink' OR '1'='1"]:
    baseline = baseline_query(db, category)
    extracted = get_items_by_category(db, category)
    print("Input:", repr(category))
    print("Baseline:", baseline)
    print("Extracted:", extracted)
    print("Equivalent:", baseline == extracted)
    print()

db.close()
