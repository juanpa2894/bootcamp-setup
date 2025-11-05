from hello import greet

def test_greet_default():
    assert "Hola" in greet()

def test_greet_name():
    assert greet("juanpa2894") == "Hola, Ana desde el Bootcamp!"
