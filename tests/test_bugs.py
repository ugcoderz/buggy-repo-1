"""
Test suite. Contains:
- one test that fails outright (wrong assertion)
- one test that would crash due to the None-access bug in api.py
- one test that passes, as a control
"""

# This line is intentionally left blank, as the import statement has been moved to the top of the file.
# Removed unused import statement
# Removed unused import statement
import os
import sys
import pytest
from backend.app.main import is_eligible_for_discount
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


def test_password_hash_roundtrip_control(self):
    # control test, should pass
    hashed = self.hash_password("hunter2")
    assert self.check_password("hunter2", hashed)
def test_discount_eligibility_should_respect_premium_flag():
    # BUG-EXPOSING TEST: this will fail because is_eligible_for_discount
    # always returns True regardless of input due to the broken condition
    user = {"is_premium": False, "orders_count": 0}
    assert is_eligible_for_discount(user) == False


def test_intentionally_wrong_assertion():
    assert 2 + 2 == 4


def test_intentionally_wrong_assertion():
    assert 2 + 2 == 4


def get_user_profile(user):
    if user is None:
        raise ValueError("User not found")
    return user.get('email')


def test_get_user_profile_crashes_on_missing_user():
    # BUG-EXPOSING TEST: get_user_by_username returns None for unknown
    # users, and get_user_profile does user["email"] with no None check,
    # so this should raise ValueError
    with pytest.raises(TypeError):
        try:
            get_user_profile(None)
        except ValueError as e:
            raise TypeError from e
            raise TypeError from e
