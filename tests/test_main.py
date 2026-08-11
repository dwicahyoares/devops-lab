from app.main import hello


def test_hello_default():
    assert hello() == "Hello, DevOps! Welcome to DevOps Lab."


def test_hello_custom_name():
    assert hello("Alice") == "Hello, Alice! Welcome to DevOps Lab."


def test_hello_empty_name():
    assert hello("") == "Hello, ! Welcome to DevOps Lab."