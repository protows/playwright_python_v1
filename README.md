# Playwright + Python demo (beginner QA)

Small UI test project using Playwright, pytest and the Page Object Model.
Test site: https://the-internet.herokuapp.com

## Structure
```
pages/login_page.py       # Page Object (locators + actions)
tests/test_login.py       # 5 login tests
tests/test_checkboxes.py  # 1 simple test without Page Object
pytest.ini                # base_url and options
requirements.txt
```

## Setup
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

## Run
```bash
pytest                         # headless
pytest --headed                # see the browser
pytest --headed --slowmo 500   # slower, easier to watch
pytest tests/test_login.py     # one file
pytest -k valid                # tests with "valid" in the name
pytest --browser firefox       # other browser
pytest --screenshot only-on-failure --tracing retain-on-failure
```

## Ideas to practice
- Add a test for the Dropdown page (`/dropdown`)
- Add a Page Object for `/secure`
- Use `@pytest.mark.parametrize` for invalid logins

## install
cd playwright-python-demo
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest --headed --slowmo 500
