import aiohttp
import asyncio
from MovieON.api_service import fetch_data
from MovieON.api_config import movie_endpoints

async def obtener_peliculas_index(session):
    fields = {
            "id": "id",
            "title": "titulo",
            "poster_path": "poster",
        }

    url_popular_movies = movie_endpoints["popular"]
    url_upcoming_movies = movie_endpoints["upcoming"]


    movie_popular, movie_upcoming= await asyncio.gather(
        fetch_data(session, url_popular_movies, fields, "/static/img/default_image.png"),
        fetch_data(session, url_upcoming_movies, fields, "/static/img/default_image.png"),
    )
    
    return {
        "popular": movie_popular,
        "upcoming": movie_upcoming,
    }