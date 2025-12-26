import MetaTrader5 as mt5
import time
import datetime

SYMBOL = "GOLD-T"
BASE_LOT = 0.01
THRESHOLD = 0.05

current_heavy_side = None   
current_lot = BASE_LOT      


    

def get_price():
    tick = mt5.symbol_info_tick(SYMBOL)
    return (tick.bid + tick.ask) / 2

def open_order(order_type, lot):
    price = mt5.symbol_info_tick(SYMBOL).ask if order_type == mt5.ORDER_TYPE_BUY else mt5.symbol_info_tick(SYMBOL).bid
    
    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": SYMBOL,
        "volume": lot,
        "type": order_type,
        "price": price,
        "deviation": 20,
        "magic": 12345,
    }
    
    return mt5.order_send(request)

def close_position(pos):
    close_type = mt5.ORDER_TYPE_SELL if pos.type == 0 else mt5.ORDER_TYPE_BUY
    price = mt5.symbol_info_tick(SYMBOL).bid if close_type == mt5.ORDER_TYPE_BUY else mt5.symbol_info_tick(SYMBOL).ask

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": SYMBOL,
        "volume": pos.volume,
        "type": close_type,
        "position": pos.ticket,
        "price": price,
        "deviation": 20,
        "magic": 12345,
    }
    return mt5.order_send(request)

def get_positions():
    return mt5.positions_get(symbol=SYMBOL)

def initialize_positions():
    global current_heavy_side, current_lot , entry_price
    current_heavy_side = None
    current_lot = BASE_LOT
    entry_price = get_price()
    
    open_order(mt5.ORDER_TYPE_BUY, BASE_LOT)
    open_order(mt5.ORDER_TYPE_SELL, BASE_LOT)
    print("Başlangıç pozisyonları açıldı.")

def monitor():
    global current_heavy_side, current_lot , entry_price
    
    price_now = get_price()
    changeUp =  entry_price + ((entry_price / 100) * THRESHOLD) 
    changeDown = entry_price - ((entry_price / 100) * THRESHOLD)
    
    
    if price_now >= changeUp or price_now <= changeDown:
        print("Eşik kırıldı, yön değişimi kontrol ediliyor...")
        direction = "UP" if price_now >= changeUp else "DOWN"
        entry_price = get_price()
        
        # Mevcut pozisyonları çek
        positions = get_positions()
        for p in positions:
            close_position(p)

       
        if direction == "UP":
            new_heavy = "SELL"
        else:
            new_heavy = "BUY"

        
        
        if current_heavy_side is None:
            current_heavy_side = new_heavy
            current_lot = BASE_LOT

        elif current_heavy_side == new_heavy:
            current_lot *= 2

        else:
            current_heavy_side = new_heavy
            current_lot = BASE_LOT * 2


        
        if new_heavy == "BUY":
            open_order(mt5.ORDER_TYPE_BUY, current_lot)
            open_order(mt5.ORDER_TYPE_SELL, BASE_LOT)
        else:
            open_order(mt5.ORDER_TYPE_SELL, current_lot)
            open_order(mt5.ORDER_TYPE_BUY, BASE_LOT)

        print(f"Yeni ağır yön: {new_heavy}, Lot: {current_lot}")

        return True  
    return False


def main_loop():
    initialize_positions()
    

    while True:
        try:
            monitored = monitor()
            time.sleep(10)
        except Exception as e:
            print("Hata oluştu:", e)
            break


if __name__ == "__main__":
    mt5.initialize()
    main_loop()
