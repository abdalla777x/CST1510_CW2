import pytest

from app_model.country import Country
from app_model.db import connect_database
from app_model.records import add_record, count_records, delete_record, load_csv, search_records, update_record
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user


@pytest.fixture
def conn(tmp_path):
    """A temporary database with one user and one country."""
    db = connect_database(tmp_path / "test.db")
    create_user_table(db)
    register_user(db, "anna", "longenough1")
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("country,cases\nKenya,10\n")
    load_csv(db, csv_file)
    yield db
    db.close()


def test_short_password_refused(conn):
    assert register_user(conn, "ben", "short")[0] is False


def test_duplicate_username_refused(conn):
    assert register_user(conn, "Anna", "longenough1")[0] is False


def test_right_password_logs_in(conn):
    assert login_user(conn, "anna", "longenough1")[0] is True


def test_wrong_password_refused(conn):
    assert login_user(conn, "anna", "wrongpassword")[0] is False


def test_password_is_hashed(conn):
    assert get_user(conn, "anna")[2] != "longenough1"


def test_add_update_delete(conn):
    add_record(conn, {"country": "Testland", "cases": 5})
    assert update_record(conn, 2, "cases", 100) == 1
    assert delete_record(conn, 2) == 1
    assert count_records(conn) == 1


def test_unknown_column_refused(conn):
    with pytest.raises(ValueError):
        search_records(conn, "bad_column", "x")


def test_country_calculations():
    country = Country("Testland", "Africa", 200, 4, 10000)
    assert country.death_rate() == 2.0
    assert country.cases_per_1000() == 20.0


def test_zero_does_not_crash():
    country = Country("Empty", "Africa", 0, 0, 0)
    assert country.death_rate() == 0
    assert country.cases_per_1000() == 0