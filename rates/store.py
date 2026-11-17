from dataclasses import dataclass


@dataclass(frozen=True)
class RateQuote:
    pair: str
    rate: float
    updated_at_ts: int


class RateStore:
    def __init__(self, max_age_sec: int = 60) -> None:
        self.max_age_sec = max_age_sec
        self._quotes: dict[str, RateQuote] = {}

    def put(self, pair: str, rate: float, updated_at_ts: int) -> None:
        if rate <= 0:
            raise ValueError("rate must be positive")
        key = pair.upper()
        self._quotes[key] = RateQuote(key, rate, updated_at_ts)

    def get_fresh(self, pair: str, now_ts: int) -> RateQuote:
        key = pair.upper()
        quote = self._quotes.get(key)
        if quote is None:
            raise KeyError(f"Unknown pair: {key}")
        if now_ts - quote.updated_at_ts > self.max_age_sec:
            raise RuntimeError(f"Stale quote for {key}")
        return quote
