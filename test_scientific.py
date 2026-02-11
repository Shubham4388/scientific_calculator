from scientific import circle_area

def test_circle_area():
    result = circle_area(2)
    assert round(result, 2) == 12.57
