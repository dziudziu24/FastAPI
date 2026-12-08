# FastAPI Users MVP

Proste, minimalistyczne API stworzone w ramach nauki frameworka **FastAPI**. Projekt realizuje walidację danych użytkownika, automatyczną dokumentację oraz testy jednostkowe/integracyjne.

## Funkcjonalności
- Endpoint `POST /users` przyjmujący dane rejestracyjne (`first_name`, `last_name`, `email`, `phone`).
- Walidacja danych przy użyciu **Pydantic v2** (sprawdzanie poprawności adresu e-mail oraz 9-cyfrowego polskiego numeru telefonu).
- Kod napisany zgodnie ze standardem **PEP 8** oraz udokumentowany w stylu **Google Style Python Docstrings**.
- Zestaw testów napisany w **pytest**.

## Jak uruchomić projekt lokalnie

1. Sklonuj repozytorium i przejdź do folderu:
   ```bash
   git clone <TWÓJ_LINK_DO_REPOZYTORIUM>
   cd fastapi-mvp
   ```

2. Utwórz i aktywuj wirtualne środowisko:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. Zainstaluj wymagane biblioteki:
   ```bash
   pip install -r requirements.txt
   ```
   Folder `.venv` jest pomijany przez Git celowo. Jeśli go usuniesz, odtwórz
   środowisko poleceniami z punktów 2–3.

4. Uruchom serwer deweloperski:
   ```bash
   fastapi dev main.py
   ```
   Interaktywna dokumentacja (Swagger UI) będzie dostępna pod adresem: `http://127.0.0.1:8000/docs`

## Uruchamianie testów

Aby uruchomić testy automatyczne, wpisz w terminalu:
```bash
pytest
```
