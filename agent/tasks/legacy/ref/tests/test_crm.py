import unittest
import crm


class CrmTest(unittest.TestCase):
    def test_card(self):
        self.assertEqual(crm.format_contact({"name": "Олег", "email": "O@x.ru"}), "Олег <o@x.ru>")
