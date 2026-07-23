from datetime import datetime, time
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from delivery_policy import (
    load_last_sent_date,
    record_successful_delivery,
    should_send_today,
)


class DeliveryPolicyTests(unittest.TestCase):
    def test_startup_before_scheduled_time_does_not_send(self) -> None:
        self.assertFalse(
            should_send_today(
                now=datetime(2026, 7, 23, 7, 42),
                scheduled_time=time(12, 0),
                last_sent_date=None,
            )
        )

    def test_startup_after_missed_scheduled_time_sends(self) -> None:
        self.assertTrue(
            should_send_today(
                now=datetime(2026, 7, 23, 13, 0),
                scheduled_time=time(12, 0),
                last_sent_date=None,
            )
        )

    def test_same_day_successful_delivery_is_not_sent_twice(self) -> None:
        self.assertFalse(
            should_send_today(
                now=datetime(2026, 7, 23, 13, 0),
                scheduled_time=time(12, 0),
                last_sent_date="2026-07-23",
            )
        )

    def test_successful_delivery_is_persisted_for_future_starts(self) -> None:
        with TemporaryDirectory() as directory:
            state_file = Path(directory) / "state.json"
            record_successful_delivery(state_file, datetime(2026, 7, 23, 12, 0))

            self.assertEqual(load_last_sent_date(state_file), "2026-07-23")
