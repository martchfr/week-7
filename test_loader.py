import unittest
import pandas as pd
from loader import *

class TestLoader(unittest.TestCase):
    def test_valid_locations(self):
        l = Loader()

        geolocator = l.get_geolocator()

        locations = ["Museum of Modern Art", "USS Alabama Battleship Memorial Park"]

        df = l.build_geo_dataframe(geolocator, locations)

        print(df.to_string(index=False))

        return None

    def test_invalid_location(self):
        l = Loader()

        geolocator = l.get_geolocator()
        result = l.fetch_location_data(geolocator, "asdfqwer1234")

        self.assertIsNotNone(result, 
                          "A nonexistent location should have an empty result.")

if __name__ == "__main__":
    unittest.main()
