import json
import unittest
from io import BytesIO

from tweetclaw_import import parse_tweetclaw_upload


class NamedBytesIO(BytesIO):
    def __init__(self, name, content):
        super().__init__(content)
        self.name = name


class TweetClawImportTest(unittest.TestCase):
    def test_extracts_nested_json_text(self):
        upload = NamedBytesIO(
            "tweetclaw.json",
            json.dumps(
                {
                    "tweets": [
                        {"tweet": {"text": "Apple announced a new product."}},
                        {"tweet": {"full_text": "Tesla opened a new office."}},
                    ]
                }
            ).encode("utf-8"),
        )

        texts = parse_tweetclaw_upload(upload)

        self.assertEqual(
            texts,
            ["Apple announced a new product.", "Tesla opened a new office."],
        )

    def test_extracts_jsonl_text(self):
        upload = NamedBytesIO(
            "tweetclaw.jsonl",
            b'{"text":"Nvidia is trending today."}\n{"content":"Google launched search features."}\n',
        )

        texts = parse_tweetclaw_upload(upload)

        self.assertEqual(
            texts,
            ["Nvidia is trending today.", "Google launched search features."],
        )

    def test_extracts_csv_text(self):
        upload = NamedBytesIO(
            "tweetclaw.csv",
            b"id,tweet_text\n1,Microsoft Copilot made the demo easier.\n",
        )

        texts = parse_tweetclaw_upload(upload)

        self.assertEqual(texts, ["Microsoft Copilot made the demo easier."])


if __name__ == "__main__":
    unittest.main()
