import pytest

from _pass import Validator, check_password, encrypt_password


# ---------- encrypt_password / check_password ----------

def test_encrypt_password_is_deterministic():
    assert encrypt_password("Test@1234") == encrypt_password("Test@1234")


def test_encrypt_password_gives_128_char_hex():
    result = encrypt_password("Test@1234")
    assert len(result) == 128
    assert all(c in "0123456789abcdef" for c in result)


def test_encrypt_password_hides_original():
    assert encrypt_password("Test@1234") != "Test@1234"


def test_check_password_matches_same_hash():
    stored = encrypt_password("Test@1234")
    assert check_password(stored, encrypt_password("Test@1234")) is True


def test_check_password_rejects_different_password():
    stored = encrypt_password("Test@1234")
    assert check_password(stored, encrypt_password("Wrong@1234")) is False


def test_check_password_rejects_empty_entry():
    stored = encrypt_password("Test@1234")
    assert check_password(stored, encrypt_password("")) is False


# ---------- Validator.validate_name ----------

@pytest.mark.parametrize("name", ["Sam", "Zainab", "aniruddh", "ABC"])
def test_validate_name_accepts_letters_only(name):
    assert Validator.validate_name(name) is True


@pytest.mark.parametrize("name", ["Sam1", "Sam Tester", "Sam@", "123", "Sam-Lee"])
def test_validate_name_rejects_non_letters(name):
    assert Validator.validate_name(name) is False


# ---------- Validator.validate_id ----------

@pytest.mark.parametrize("uid", ["aniruddh@07", "user1@t", "a1_", "abc9$x", "a1-"])
def test_validate_id_accepts_valid_ids(uid):
    assert Validator.validate_id(uid) is True


@pytest.mark.parametrize(
    "uid",
    [
        "nospecial1",   # no special character
        "abc@",         # no digit
        "123@",         # no lowercase letter
        "ABC1@",        # uppercase only, no lowercase
        "abc1@A",       # contains an uppercase letter
        "abc 1@",       # contains a space
        "",             # empty
    ],
)
def test_validate_id_rejects_invalid_ids(uid):
    assert Validator.validate_id(uid) is False


# ---------- Validator.validate_pwd ----------

@pytest.mark.parametrize("pwd", ["Test@1234", "Aniruddh@07", "aA1_", "Zz9@abc"])
def test_validate_pwd_accepts_strong_passwords(pwd):
    assert Validator.validate_pwd(pwd) is True


@pytest.mark.parametrize(
    "pwd",
    [
        "test@1234",    # no uppercase
        "TEST@1234",    # no lowercase
        "Test@abcd",    # no digit
        "Test1234",     # no special character
        "Test@1234!",   # disallowed character
        "Test@ 1234",   # contains a space
        "",             # empty
    ],
)
def test_validate_pwd_rejects_weak_passwords(pwd):
    assert Validator.validate_pwd(pwd) is False