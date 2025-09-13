import unittest
from sniffer.parser_utils import mac_format, ipv4_format

class TestParserUtils(unittest.TestCase):

    def test_mac_format(self):
        self.assertEqual(mac_format(b'\xaa\xbb\xcc\xdd\xee\xff'), 'aa:bb:cc:dd:ee:ff')

    def test_ipv4_format(self):
        self.assertEqual(ipv4_format(b'\xC0\xA8\x00\x01'), '192.168.0.1')

if __name__ == '__main__':
    unittest.main()
