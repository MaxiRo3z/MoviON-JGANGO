api_key = 'cc0bbbd7774ce2853272ceeb3db7db56'
base_url_api = 'https://api.themoviedb.org/3'
image_base_url = "https://image.tmdb.org/t/p/w500"

movie_endpoints = {
    'popular': '/movie/popular',
    'upcoming': '/movie/upcoming',
    'now_playing': '/movie/now_playing',
    'top_rated': '/movie/top_rated'
}

serie_endpoints = {
    'popular': '/tv/popular',
    'airing_today': '/tv/airing_today',
    'on_the_air': '/tv/on_the_air',
    'top_rated': '/tv/top_rated'
}

search_endpoints = {
    'multi': '/search/multi',
    'movie': '/search/movie',
    'tv': '/search/tv',
    'person': '/search/person'
}

def get_details_movies(movie_id):
    endpoints = {
        "movie": f"{base_url_api}/movie/{movie_id}?api_key={api_key}&language=en-US",
        "credits": f"{base_url_api}/movie/{movie_id}/credits?api_key={api_key}&language=en-US",
        "videos": f"{base_url_api}/movie/{movie_id}/videos?api_key={api_key}&language=en-US",
        "providers": f"{base_url_api}/movie/{movie_id}/watch/providers?api_key={api_key}",
    }
    return endpoints

def get_details_serie(serie_id):
    endpoints = {
        "serie": f"{base_url_api}/tv/{serie_id}?api_key={api_key}&language=en-US",
        "credits": f"{base_url_api}/tv/{serie_id}/credits?api_key={api_key}&language=en-US",
        "videos": f"{base_url_api}/tv/{serie_id}/videos?api_key={api_key}&language=en-US",
        "providers": f"{base_url_api}/tv/{serie_id}/watch/providers?api_key={api_key}",
    }
    return endpoints

