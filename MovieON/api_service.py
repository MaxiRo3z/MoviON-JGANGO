import asyncio
import aiohttp
from MovieON.api_config import api_key, base_url_api, image_base_url


async def fetch_data(session, endpoint, fields_map, default_image=None):
    """
    Obtiene datos desde una URL y devuelve solo los campos indicados en fields_map.
    
    :param session: ClientSession (aiohttp)
    :param url: str (URL completa de la API)
    :param fields_map: dict {campo_api: campo_final} o list con nombres
    :param image_base_url: str (URL base para imágenes, opcional)
    :param default_image: str (Imagen por defecto si no hay poster)
    :return: lista con diccionarios filtrados
    """
    url = f"{base_url_api}{endpoint}?api_key={api_key}&language=es-ES"

    async with session.get(url) as response:
        if response.status == 200:
            data = await response.json()
            results = data.get("results", [])

            filtered_results = []
            for item in results:
                new_item = {}
                for api_field, final_field in fields_map.items():
                    value = item.get(api_field)

                    # Si el campo es una imagen y hay base_url, la formamos
                    if api_field == "poster_path" and value:
                        value = f"{image_base_url}{value}"
                    elif api_field == "poster_path" and not value and default_image:
                        value = default_image

                    new_item[final_field] = value
                filtered_results.append(new_item)

            return filtered_results
        return []
    
