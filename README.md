# COVID-19 Data App

A Streamlit web app showing COVID-19 figures by country, using the disease.sh API.

## Features

- Register and log in (bcrypt hashing)
- Search and sort data
- Dashboard with charts
- Add, edit and delete rows

## Install

```
python -m pip install -r requirements.txt
```

## Run

```
python load_data.py
python -m streamlit run main.py
```

## Project structure

- `main.py`: login and register
- `pages/`: Data, Dashboard, Manage
- `app_model/`: database, users, records, session, Country class
- `fetch_data.py`: downloads the data
- `load_data.py`: fills the database
- `tests/`: 9 pytest tests
- `auth.py`: old Week 9 login, not used

## Tests

```
python -m pytest
```s