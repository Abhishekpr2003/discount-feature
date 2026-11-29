from src.discount import calculate_order_total

def test_no_discount_applied():
    assert calculate_order_total(10.0, 2) == 20.00

def test_discount_applied_at_threshold():
    assert calculate_order_total(20.0, 5) == 90.00

def test_holiday_promo_discount():
    
    assert calculate_order_total(50.0, 1, "HOLIDAY20") == 40.00
    
    assert calculate_order_total(50.0, 1, "holiday20") == 40.00