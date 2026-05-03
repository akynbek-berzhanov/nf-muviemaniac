import os
from typing import List

import requests
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()

OMDB_API_KEY = os.getenv("OMDB_API_KEY", "OMDB_API_KEY")
OMDB_BASE_URL = "http://www.omdbapi.com/"


def _call_omdb(params: dict) -> dict:
    if not OMDB_API_KEY:
        return {"Response": "False", "Error": "OMDB_API_KEY не найден в .env"}

    payload = {"apikey": OMDB_API_KEY, **params}
    try:
        response = requests.get(OMDB_BASE_URL, params=payload, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        return {"Response": "False", "Error": "Таймаут при обращении к OMDb API"}
    except requests.exceptions.RequestException as exc:
        return {"Response": "False", "Error": f"Ошибка запроса к OMDb API: {exc}"}
    except ValueError:
        return {"Response": "False", "Error": "OMDb вернул некорректный JSON"}


@tool
def get_movie_by_title(title: str, full_plot: bool = False) -> str:
    """Получить подробную информацию о фильме по точному названию."""
    plot = "full" if full_plot else "short"
    data = _call_omdb({"t": title, "plot": plot})

    if data.get("Response") == "False":
        return f"Не удалось найти фильм '{title}': {data.get('Error', 'Неизвестная ошибка')}"

    return (
        f"Фильм: {data.get('Title', 'N/A')} ({data.get('Year', 'N/A')})\n"
        f"Жанр: {data.get('Genre', 'N/A')}\n"
        f"Режиссер: {data.get('Director', 'N/A')}\n"
        f"Актеры: {data.get('Actors', 'N/A')}\n"
        f"IMDb рейтинг: {data.get('imdbRating', 'N/A')}\n"
        f"Сюжет: {data.get('Plot', 'N/A')}"
    )


@tool
def search_movies(search_query: str) -> str:
    """Найти несколько фильмов по ключевому слову в названии."""
    data = _call_omdb({"s": search_query})

    if data.get("Response") == "False":
        return (
            f"Не удалось выполнить поиск по запросу '{search_query}': "
            f"{data.get('Error', 'Неизвестная ошибка')}"
        )

    movies: List[dict] = data.get("Search", [])
    if not movies:
        return f"По запросу '{search_query}' ничего не найдено."

    lines = [f"Найдено фильмов по запросу '{search_query}':"]
    for idx, movie in enumerate(movies, start=1):
        lines.append(
            f"{idx}. {movie.get('Title', 'N/A')} ({movie.get('Year', 'N/A')}) "
            f"- тип: {movie.get('Type', 'N/A')}"
        )
    return "\n".join(lines)


@tool
def get_movie_rating(title: str) -> str:
    """Получить рейтинги фильма (IMDb и другие источники) по названию."""
    data = _call_omdb({"t": title})

    if data.get("Response") == "False":
        return f"Не удалось найти рейтинг для '{title}': {data.get('Error', 'Неизвестная ошибка')}"

    ratings = data.get("Ratings", [])
    if ratings:
        ratings_text = "; ".join([f"{item.get('Source')}: {item.get('Value')}" for item in ratings])
    else:
        ratings_text = "Дополнительные рейтинги отсутствуют."

    return (
        f"Рейтинг фильма '{data.get('Title', title)}':\n"
        f"IMDb: {data.get('imdbRating', 'N/A')} ({data.get('imdbVotes', 'N/A')} голосов)\n"
        f"Другие источники: {ratings_text}"
    )
