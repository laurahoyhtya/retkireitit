import sqlite3

from werkzeug.security import generate_password_hash


USER_COUNT = 1000
ROUTE_COUNT = 10**5
REPORT_COUNT = 10**6
TEST_PASSWORD = "salasana123"
REPORT_CONDITIONS = ("Hyvä", "Tyydyttävä", "Huono")


def clear_database(db):
    db.execute("DELETE FROM trip_reports")
    db.execute("DELETE FROM route_classes")
    db.execute("DELETE FROM routes")
    db.execute("DELETE FROM users")


def user_rows(password_hash):
    for user_id in range(1, USER_COUNT + 1):
        yield "test_user_" + str(user_id), password_hash


def route_rows():
    for route_id in range(1, ROUTE_COUNT + 1):
        user_id = (route_id - 1) % USER_COUNT + 1
        area_number = (route_id - 1) % 20 + 1
        length_km = (route_id - 1) % 1000 / 10 + 0.1
        yield (
            "Testireitti " + str(route_id),
            "Testialue " + str(area_number),
            "Lähtöpaikka " + str(route_id),
            length_km,
            "Suuren tietomäärän testireitti " + str(route_id),
            user_id
        )


def get_class_options(db):
    result = db.execute(
        "SELECT id, title FROM classes ORDER BY id"
    ).fetchall()
    class_options = {}
    for class_id, class_title in result:
        if class_title not in class_options:
            class_options[class_title] = []
        class_options[class_title].append(class_id)
    if not class_options or any(not options
                                for options in class_options.values()):
        raise RuntimeError("Initialize route classes before running seed.py")
    return class_options.values()


def route_class_rows(class_options):
    for route_id in range(1, ROUTE_COUNT + 1):
        for options in class_options:
            option_index = (route_id - 1) % len(options)
            yield route_id, options[option_index]


def report_rows():
    for report_id in range(1, REPORT_COUNT + 1):
        route_id = (report_id - 1) % ROUTE_COUNT + 1
        user_id = (report_id * 17 - 1) % USER_COUNT + 1
        rating = (report_id - 1) % 5 + 1
        condition = REPORT_CONDITIONS[(report_id - 1) % 3]
        content = "Testiraportin havainto " + str(report_id)
        yield route_id, user_id, rating, condition, content


def main():
    db = sqlite3.connect("database.db")
    db.execute("PRAGMA foreign_keys = ON")

    try:
        clear_database(db)

        print("Creating users...")
        password_hash = generate_password_hash(TEST_PASSWORD)
        db.executemany(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            user_rows(password_hash)
        )

        print("Creating routes...")
        db.executemany(
            """INSERT INTO routes
               (name, area, start_point, length_km, description, user_id)
               VALUES (?, ?, ?, ?, ?, ?)""",
            route_rows()
        )

        print("Adding route classifications...")
        class_options = list(get_class_options(db))
        db.executemany(
            """INSERT INTO route_classes (route_id, class_id)
               VALUES (?, ?)""",
            route_class_rows(class_options)
        )

        print("Creating trip reports...")
        db.executemany(
            """INSERT INTO trip_reports
               (route_id, user_id, rating, trail_condition, content)
               VALUES (?, ?, ?, ?, ?)""",
            report_rows()
        )

        db.commit()
    finally:
        db.close()

    print("Test data created.")
    print("Test account: test_user_1 / " + TEST_PASSWORD)


if __name__ == "__main__":
    main()
