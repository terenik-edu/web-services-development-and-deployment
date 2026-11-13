# ЛР5 – ізоляція та відтворюваність середовища у Docker

`dependencies.py` – логічні запити kanren до залежностей компонентів (варіант 2).
Середовище описують `requirements.txt` і `Dockerfile`.

```bash
# локально
python3.11 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python dependencies.py

# у контейнері
docker build -t tmio-lab5 .
docker run --name tmio-lab5-run tmio-lab5
```
