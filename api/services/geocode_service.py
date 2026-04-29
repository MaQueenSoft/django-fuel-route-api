import requests
from django.conf import settings


class GeocodeService:
    @staticmethod
    def get_coordinates(location_name):
        url = "https://api.openrouteservice.org/geocode/search"

        headers = {
            "Authorization": settings.OPENROUTESERVICE_API_KEY
        }

        params = {
            "text": location_name,
            "size": 1,
            "boundary.country": "USA"
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        features = data.get("features", [])

        if not features:
            raise Exception(f"Location not found: {location_name}")

        coordinates = features[0]["geometry"]["coordinates"]

        return coordinates  # [lng, lat]