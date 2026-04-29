from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import RouteRequestSerializer
from .services.route_service import RouteService
from .services.geocode_service import GeocodeService
from .services.fuel_service import FuelService
from .services.map_service import MapService


class FuelRouteAPIView(APIView):
    def post(self, request):
        serializer = RouteRequestSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                {
                    "success": False,
                    "errors": serializer.errors
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        start_location = serializer.validated_data["start_location"]
        finish_location = serializer.validated_data["finish_location"]

        start_coords = GeocodeService.get_coordinates(start_location)
        end_coords = GeocodeService.get_coordinates(finish_location)

        try:
            route_data = RouteService.get_route(
                start_coords,
                end_coords
            )

            summary = route_data["routes"][0]["summary"]

            total_distance_meters = summary["distance"]
            total_duration_seconds = summary["duration"]

            total_distance_miles = round(
                total_distance_meters * 0.000621371,
                2
            )

            total_duration_hours = round(
                total_duration_seconds / 3600,
                2
            )

            fuel_data = FuelService.calculate_fuel_stops(
                total_distance_miles
            )

            map_url = MapService.generate_map_url(
                start_location,
                finish_location
            )

            return Response(
                {
                    "success": True,
                    "message": "Route fetched successfully",
                    "data": {
                        # "total_distance_miles": total_distance_miles,
                        # "estimated_duration_hours": total_duration_hours,
                        # "fuel_stops": fuel_data["fuel_stops"],
                        # "total_fuel_cost": fuel_data["total_fuel_cost"]
                        "start_location": start_location,
                        "finish_location": finish_location,
                        "total_distance_miles": total_distance_miles,
                        "estimated_duration_hours": total_duration_hours,
                        "route_map_url": map_url,
                        "fuel_stops": fuel_data["fuel_stops"],
                        "total_fuel_cost": fuel_data["total_fuel_cost"]
                    }
                }
            )

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )