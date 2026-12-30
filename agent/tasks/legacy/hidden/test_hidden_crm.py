import unittest
import crm


class Hidden(unittest.TestCase):
    def test_phone_variants(self):
        for raw in ["8 (912) 345-67-89", "+7 912 345 67 89", "79123456789", "9123456789", "8-912-345-67-89"]:
            self.assertEqual(crm.normalize_phone(raw), "+79123456789", raw)

    def test_invalid(self):
        for raw in ["", None, "12345", "1 912 345 67 89"]:
            self.assertIsNone(crm.normalize_phone(raw), raw)

    def test_toll_free(self):
        self.assertEqual(crm.normalize_phone("8 800 123 45 67"), "+78001234567")
        self.assertEqual(crm.normalize_phone("800 123 45 67"), "+78001234567")

    def test_card(self):
        self.assertEqual(crm.format_contact({"name": "Ира", "phone": "8 (912) 345-67-89"}), "Ира +79123456789")

    def test_dedupe(self):
        cs = [{"name": "a", "phone": "8 912 345 67 89"}, {"name": "b", "phone": "+79123456789"}, {"name": "c", "email": "x@y.ru"}]
        self.assertEqual([c["name"] for c in crm.dedupe_contacts(cs)], ["a", "c"])
