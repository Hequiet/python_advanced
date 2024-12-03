import sqlite3
import csv


def delete_wrong_fees(
        cursor: sqlite3.Cursor,
        wrong_fees_file: str
) -> None:
    with open(wrong_fees_file) as file:
        reader_object = csv.reader(file, delimiter=',')
        count = 0
        for row in reader_object:
            if count == 0:
                count += 1
                continue
            else:
                cursor.execute(f"""
                DELETE FROM table_fees WHERE truck_number = '{row[0]}' AND timestamp = '{row[1]}'
                """)


if __name__ == "__main__":
    with sqlite3.connect("../homework.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        delete_wrong_fees(cursor, "../wrong_fees.csv")
        conn.commit()
