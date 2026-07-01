from bot.validators import validate_side, validate_order_type
import argparse
from bot.orders import place_market_order, place_limit_order

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)  # MARKET / LIMIT
    parser.add_argument("--qty", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()
    
    try:
        validate_side(args.side)
        validate_order_type(args.type)

    except Exception as e:
        print("Validation Error ", e)
        return

    print("Order Request ")
    print(args)

    if args.type.upper() == "MARKET":
        place_market_order(args.symbol, args.side, args.qty)

    elif args.type.upper() == "LIMIT":
        if not args.price:
            print("Price required for LIMIT order ")
            return
        place_limit_order(args.symbol, args.side, args.qty, args.price)

    else:
        print("Invalid order type ")

if __name__ == "__main__":
    main()