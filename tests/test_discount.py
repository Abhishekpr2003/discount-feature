from src.discount import calculate_order_total

def test_no_discount_applied():
    
    assert calculate_order_total(10.0, 2) == 20.00

def test_discount_applied_at_threshold():
    
    assert calculate_order_total(20.0, 5) == 90.00