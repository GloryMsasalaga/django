from django.test import SimpleTestCase

def make_toast():
    return "toast"

class MakeToastTests(SimpleTestCase):
    def test_make_toast(self):
        self.assertEqual(make_toast(), "toast")