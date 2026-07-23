import unittest

from config import BRAND_EMOJI
from mail_sender import build_empty_digest


class MailBrandingTests(unittest.TestCase):
    def test_email_header_uses_configured_brand_emoji(self) -> None:
        html = build_empty_digest("2026-07-23")

        self.assertIn(f">{BRAND_EMOJI} ", html)
