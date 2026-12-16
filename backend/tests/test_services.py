from app.services.prediction_service import weighted_moving_average

def test_weighted_moving_average():
    assert weighted_moving_average([1, 2, 3]) == 14 / 6

def test_empty_weighted_moving_average():
    assert weighted_moving_average([]) == 0
