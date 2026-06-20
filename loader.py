'''
Script to load geographical data into a pandas DataFrame, and save it as a CSV file.
'''

from geopy.geocoders import Nominatim
import pandas as pd

class Loader:
    def get_geolocator(self, agent='h501-student'):
        """
        Initiate a Nominatim geolocator instance given an `agent`.

        Parameters
        ----------
        agent : str, optional
            Agent name for Nominatim, by default 'h501-student'
        """
        return Nominatim(user_agent=agent)

    def fetch_location_data(self, geolocator, loc):
        """
        Takes the list of locations and fetches location data for each
        """
        try:
            location = geolocator.geocode(loc)

        except Exception as e:
            print(f"-- {e} --:\n\t-->", loc)
            return None
        
        if location is None:
            print("Location is None:\n\t-->", loc)
            return {"location": loc, "latitude" : pd.NA, "longitude" : pd.NA, "type" : pd.NA}
        
        return {"location": loc, "latitude": location.latitude, "longitude": location.longitude, "type": type(loc)}

    def build_geo_dataframe(self, geolocator, locations):
        geo_data = [self.fetch_location_data(geolocator, loc) for loc in locations]
        
        return pd.DataFrame([geo_data])


if __name__ == "__main__":
    l = Loader()

    geo = l.get_geolocator()

    locations = ["Museum of Modern Art", "iuyt8765(*&)", "Alaska", "Franklin's Barbecue", "Burj Khalifa"]

    df = l.build_geo_dataframe(geo, locations)

    df.to_csv("./geo_data.csv")
