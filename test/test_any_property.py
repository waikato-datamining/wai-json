import unittest

from wai.json.object import JSONObject
from wai.json.object.property import AnyProperty


class _SampleAnyObject(JSONObject['_SampleAnyObject']):
    value = AnyProperty()
    optional_value = AnyProperty(optional=True, default={"k": 1})


class AnyPropertyTest(unittest.TestCase):
    def test_accepts_all_json_types(self):
        for payload in (
            None,
            True,
            False,
            42,
            3.14,
            "hello",
            [1, "two", {"three": [3]}],
            {"nested": {"a": True, "b": None}},
        ):
            obj = _SampleAnyObject(value=payload)
            self.assertEqual(obj.optional_value, {"k": 1})
            raw = obj.to_raw_json()
            self.assertEqual(raw["value"], payload)
            roundtripped = _SampleAnyObject.from_raw_json(raw)
            self.assertEqual(roundtripped.value, payload)
            self.assertEqual(roundtripped.optional_value, {"k": 1})


if __name__ == "__main__":
    unittest.main()
