class MapService:
    @staticmethod
    def generate_map_url(start_location, finish_location):
        start = start_location.replace(" ", "+")
        finish = finish_location.replace(" ", "+")

        return f"https://www.google.com/maps/dir/{start}/{finish}"