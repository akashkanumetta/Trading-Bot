VALID_SIDES = ['BUY', 'SELL']
VALID_TYPES = ['LIMIT', 'MARKET']

def val_side(side):
    upper_side = side.upper()
    if upper_side not in VALID_SIDES:
        raise ValueError(f"Invalid side: {side}. Valid sides are: {VALID_SIDES}")
    return upper_side

def val_type(order_type):
    upper_type = order_type.upper()
    if upper_type not in VALID_TYPES:
        raise ValueError(f"Invalid order type: {order_type}. Valid types are: {VALID_TYPES}")
    return upper_type
    
def val_quantity(quantity):
    if quantity <= 0:
        raise ValueError(f"Quantity must be greater than 0. Given: {quantity}")
    return quantity
    
def val_price(price, order_type):
    if order_type == 'LIMIT':
        if price is None or price <= 0:
            raise ValueError(f"Price must be greater than 0 for LIMIT orders. Given: {price}")
    return price