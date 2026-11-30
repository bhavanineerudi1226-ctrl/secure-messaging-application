from crypto_utils import encrypt_text,decrypt_text
def test_round_trip():
    token=encrypt_text("hello","test-secret")
    assert decrypt_text(token,"test-secret")=="hello"
def test_wrong_key_fails():
    token=encrypt_text("hello","first")
    try:
        decrypt_text(token,"second")
        assert False, "Expected authentication failure"
    except Exception:
        pass
