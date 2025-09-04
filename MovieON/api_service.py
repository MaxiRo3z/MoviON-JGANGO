import requests

api_key = 'cc0bbbd7774ce2853272ceeb3db7db56'
base_url_api = 'https://api.themoviedb.org/3'

categorias_peliculas = {
    'populares': 'popular',
    'proximas': 'upcoming',
    'en_cartelera': 'now_playing',
    'mejor_puntuadas': 'top_rated'
}

categorias_series = {
    'populares': 'popular',
    'se_emiten_hoy': 'airing_today',
    'en_television': 'on_the_air',
    'mejor_puntuadas': 'top_rated'
}