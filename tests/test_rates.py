import unittest
from rates.converter import convert_path
from rates.store import RateStore


class TestRates(unittest.TestCase):
    def test_fresh_and_stale(self):
        store = RateStore(max_age_sec=60)
        store.put("USDC/VND", 25000.0, updated_at_ts=1000)
        self.assertEqual(store.get_fresh("usdc/vnd", now_ts=1050).rate, 25000.0)
        with self.assertRaises(RuntimeError):
            store.get_fresh("USDC/VND", now_ts=1070)

    def test_convert_path(self):
        store = RateStore(max_age_sec=60)
        store.put("USD/XLM", 10.0, updated_at_ts=100)
        store.put("XLM/VND", 2500.0, updated_at_ts=100)
        self.assertEqual(convert_path(store, 2.0, ["USD/XLM", "XLM/VND"], now_ts=110), 50000.0)


if __name__ == "__main__":
    unittest.main()
