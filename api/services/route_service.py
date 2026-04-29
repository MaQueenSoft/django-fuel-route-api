import requests
from django.conf import settings


class RouteService:
    @staticmethod
    def get_route(start_coords, end_coords):
        url = "https://api.openrouteservice.org/v2/directions/driving-car"

        headers = {
            "Authorization": settings.OPENROUTESERVICE_API_KEY,
            "Content-Type": "application/json"
        }

        payload = {
            "coordinates": [
                start_coords,
                end_coords
            ]
        }

        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()

        return response.json()