from weather import sanitize_city_name, interpret_comfort

def test_sanitize_city_name_valid():
    assert sanitize_city_name("  Paris ") == "Paris"

def test_sanitize_city_name_empty():
    try:
        sanitize_city_name("   ")
        assert False  # Should not reach this line
    except ValueError:
        assert True

def test_sanitize_city_name_wrong_type():
    try:
        sanitize_city_name(123)
        assert False
    except ValueError:
        assert True

def test_interpret_comfort_rainy():
    assert interpret_comfort(20, 80) == "Rainy"

def test_interpret_comfort_hot():
    assert interpret_comfort(32, 10) == "Hot"

def test_interpret_comfort_cold():
    assert interpret_comfort(5, 20) == "Cold"

def test_interpret_comfort_mild():
    assert interpret_comfort(21, 30) == "Mild"
