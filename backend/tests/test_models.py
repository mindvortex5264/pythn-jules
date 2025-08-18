import pytest
from backend.models import User

def test_user_table_exists(db_session):
    """
    Tests that a query can be executed against the 'users' table
    without raising an exception, which implies the table exists.
    """
    try:
        db_session.query(User).first()
        assert True
    except Exception as e:
        pytest.fail(f"Querying the User table failed, suggesting it might not exist. Error: {e}")
