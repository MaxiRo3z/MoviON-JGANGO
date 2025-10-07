from django.views import View
from django.shortcuts import render
from aiohttp import ClientSession
import asyncio
from series.series_service import obtener_series_index
from movies.movie_service import obtener_peliculas_index


class IndexView(View):
    async def get(self, request):
        async with ClientSession() as session:
            # Ejecutar en paralelo (películas y series)
            peliculas_task = obtener_peliculas_index(session)
            series_task = obtener_series_index(session)

            peliculas, series = await asyncio.gather(peliculas_task, series_task)

        context = {
            "peliculas_populares": peliculas["popular"],
            "peliculas_estrenos": peliculas["upcoming"],
            "series_populares": series["popular"],
            "series_estrenos": series["airing"],
        }
        return render(request, "index.html", context)
    
