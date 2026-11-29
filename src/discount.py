def calculate_order_total(price: float, quantity: int) -> float:
    
    subtotal = price * quantity
    
    
    if subtotal >= 100.0:
        total = subtotal * 0.90  # 0.90 represents 90% (taking 10% off)
    else:
        total = subtotal
        
    
    return round(total, 2)