import json
import random


def load_papers(path: str) -> list[dict]:
    # Завантажити структуру json у list[dict] - [{ ‘doi’: …, ‘title’: …, ‘keywords’: [..., ...] }]
    pass


def get_all_keywords(papers: list[dict]) -> set[str]:
    # Отримати множину усіх ключових слів
    pass


def select_random(papers: list[dict], k: int) -> list[dict]:
    # реалізувати випадковий відбір джерел. Return type - це обрані papers із вхідного параметру
    pass


def select_static(papers: list[dict], k: int) -> list[dict]:
    # реалізувати відбір за фіксованою оцінкою
    pass


def select_greedy(papers: list[dict], k: int) -> list[dict]:
    # реалізувати послідовний відбір за приростом покриття
    pass


def coverage(selected_papers: list[dict], all_keywords: set[str]) -> tuple[int, float]:
    covered = get_all_keywords(selected_papers)
    return len(covered), len(covered) / len(all_keywords)


papers = load_papers("keywords.json")
all_keywords = get_all_keywords(papers)

selected_papers = select_greedy(papers, 5) # чи інший алгоритм, можна це обирати окремим аргументом до скрипта
covered, ratio = coverage(selected_papers, all_keywords)

print(f"Статей у пулі: {len(papers)}")
print(f"Термінів: {len(all_keywords)}")
print(f"Покриття: {covered}/{len(all_keywords)} ({ratio:.0%})")
