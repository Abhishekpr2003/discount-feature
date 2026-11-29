def calculate_order_total(price: float, quantity: int, promo_code: str = None) -> float:
   
    subtotal = price * quantity
    
 
    if subtotal >= 100.0:
        total = subtotal * 0.90
    else:
        total = subtotal
        
    #
    if promo_code:
        if promo_code.upper() == "HOLIDAY20":
            total = total * 0.80
        
    return round(total, 2)