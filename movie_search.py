"""
Movie search agent using OMDb API and local JSON storage.
"""

import json
from pathlib import Path
import requests


class MovieAgent:
    """Handles movie search and persistence."""

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.api_key = "c463aad5"
        self.movies = self._load_movies()

    def _load_movies(self):
        if not self.file_path.exists():
            return []
        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def _save_movies(self):
        self.file_path.parent.mkdir(exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(self.movies, file, indent=2)

    #Find in local json without web calling
    def _find_local(self, title: str):
        for movie in self.movies:
            if movie["title"].lower() == title.lower():
                return movie
        return None

    #Search from web
    def fetch_movie(self, title: str):
        local = self._find_local(title)
        if local:
            return local

        url = f"http://www.omdbapi.com/?t={title}&apikey={self.api_key}"
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get("Response") != "True":
            return None

        year_str = data.get("Year", "N/A")
        year = year_str[:4] if year_str[:4].isdigit() else "N/A"

        movie = {
            "title": data.get("Title"),
            "year": year,
            "genre": data.get("Genre"),
            "director": data.get("Director"),
            "rating": data.get("imdbRating")
        }

        self.movies.append(movie)
        self._save_movies()

        return movie
