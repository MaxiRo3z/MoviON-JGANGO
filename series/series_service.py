import aiohttp
import asyncio
from MovieON.api_service import fetch_data
from MovieON.api_config import serie_endpoints

async def obtener_series_index(session):
    fields = {
            "id": "id",
            "title": "titulo",
            "poster_path": "poster",
        }

    url_popular_series = serie_endpoints["popular"]
    url_airing_today_series = serie_endpoints["airing_today"]

    serie_popular, serie_air= await asyncio.gather(
        fetch_data(session, url_popular_series, fields, "/static/img/default_image.png"),
        fetch_data(session, url_airing_today_series, fields, "/static/img/default_image.png")
    )

    return {
        "popular": serie_popular,
        "airing": serie_air
    }