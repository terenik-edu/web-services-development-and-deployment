BASE_URL = "https://api.openalex.org"


def save_json(papers: list[dict], path: str):
    # Реалізувати
    pass


def get_paper_by_doi(doi: str) -> dict:
    url = f"{BASE_URL}/works/https://doi.org/{doi}"
    # Зробити GET запит і перетворити json у dict
    pass


def get_work_by_id(work_id) -> dict:
    # work_id містить значення виду: https://openalex.org/W2741809807. Потрібен лише W2741809807
    openalex_id = work_id.rsplit("/", 1)[-1]
    url = f"{BASE_URL}/works/{openalex_id}"
    # Зробити GET запит і перетворити json у dict
    pass


def harvest(doi: str, out_path="keywords.json"):
    paper = get_paper_by_doi(doi)

    # OpenAlex повертає (однаково для get_paper_by_doi та get_work_by_id), зокрема:
    # {
    #   "id": "https://openalex.org/W...", # work_id
    #   "doi": "https://doi.org/...",
    #   "title": "...",
    #   "referenced_works": [
    #       "https://openalex.org/W...",
    #       ...
    #   ],
    #   "keywords": [
    #       {"display_name": "Digital twin", ...},
    #       {"display_name": "Predictive maintenance", ...},
    #       ...
    #   ]
    # }
    # keywords.display_name - це і є актуальне значення keyword

    referenced_list = paper.get("referenced_works", [])
    rows = []

    # TODO Для кожного referenced з referenced_list:
    # 1. Отримати метадані referenced_works через OpenAlex API - get_work_by_id(referenced).
    # 2. Пропустити записи без DOI або keywords.
    # 3. Для кожного доступного джерела сформувати row:
    #    {"doi": ..., "title": ..., "keywords": [“Digital twin”, “Predictive maintenance”, ...]}
    save_json(rows, out_path)
