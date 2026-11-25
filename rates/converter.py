from rates.store import RateStore


def convert_path(store: RateStore, amount: float, pairs: list[str], now_ts: int) -> float:
    if amount <= 0:
        raise ValueError("amount must be positive")
    if not pairs:
        raise ValueError("pairs must not be empty")
    current = amount
    for p in pairs:
        current *= store.get_fresh(p, now_ts).rate
    return round(current, 4)
