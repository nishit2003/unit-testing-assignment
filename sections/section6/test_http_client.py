import unittest
from unittest.mock import patch, MagicMock
from http_client import fetch_json


class TestHttpClient(unittest.TestCase):
    @patch("http_client.request.urlopen")
    def test_fetch_json(self, mock_urlopen):
        mock_resp = MagicMock()
        mock_resp.read.return_value = b'{"status": "ok"}'
        mock_urlopen.return_value.__enter__.return_value = mock_resp

        data = fetch_json("https://example.com/api")
        self.assertEqual(data, {"status": "ok"})


if __name__ == "__main__":
    unittest.main(verbosity=2)


