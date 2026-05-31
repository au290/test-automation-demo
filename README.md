# Automation Testing - demo.automationtesting.in

Automated test suite for [Automation Demo Site](https://demo.automationtesting.in/) using **Python + Selenium + Pytest**.

## Structure

```
test_recon/
├── conftest.py                     # Pytest config & WebDriver fixtures
├── requirements.txt                # Dependencies
├── README.md                       # This file
├── tests/
│   ├── test_registration.py        # Scenarios 1-5: Registration form
│   ├── test_alerts.py              # Scenarios 6-8: Alert handling
│   ├── test_windows_frames.py      # Scenarios 9-11: Window & frame switching
│   ├── test_webtable.py            # Scenarios 12-13: WebTable edit/delete
│   └── test_widgets_interactions.py# Scenarios 14-20: Widgets & interactions
└── logs/
    └── test_run.log                # Test execution log
```

## Setup

```bash
pip install -r requirements.txt
```

## Run All Tests

```bash
pytest tests/ -v
```

## Run by Browser

```bash
pytest tests/ -v --browser=chrome
pytest tests/ -v --browser=firefox
```

## Run by Section

```bash
pytest tests/test_registration.py -v      # Scenarios 1-5
pytest tests/test_alerts.py -v            # Scenarios 6-8
pytest tests/test_windows_frames.py -v    # Scenarios 9-11
pytest tests/test_webtable.py -v          # Scenarios 12-13
pytest tests/test_widgets_interactions.py -v  # Scenarios 14-20
```

## Run Single Scenario

```bash
pytest tests/test_registration.py::TestScenario1EmailValidation -v
```

## Run with Headless

```bash
pytest tests/ -v --headless=true --browser=chrome
```

## Test Scenarios (20 total)

| # | Scenario | Positive | Negative |
|---|----------|----------|----------|
| 1 | Email Validation | Valid email format accepted | Invalid email shows error |
| 2 | Phone Number | Valid 10-digit phone accepted | Short/invalid phone shows error |
| 3 | Password Match | Matching passwords accepted | Mismatch passwords shows error |
| 4 | Gender Selection | Select gender, field accepted | Submit without gender shows error |
| 5 | Photo Upload | Valid image file uploaded | Invalid file type rejected |
| 6 | Simple Alert | Click OK, alert dismissed | Page blocked while alert pending |
| 7 | Confirm Alert | Accept OK, action executed | Dismiss Cancel, action cancelled |
| 8 | Prompt Alert | Enter text, OK, text shown | Cancel, no text inserted |
| 9 | New Tabbed Window | New tab opens correctly | Popup blocked |
| 10 | Single Iframe | Switch to iframe, interact | Access outside iframe fails |
| 11 | Nested Iframe | Parent then child switch | Wrong context fails |
| 12 | WebTable Edit | Double-click edit, modify row | Non-edit area click has no effect |
| 13 | WebTable Delete | Right-click delete, row removed | Dismiss context menu, no delete |
| 14 | AutoComplete | Type known value, suggestions appear | Unknown value, no suggestions |
| 15 | Datepicker | Select valid date from calendar | Select disabled date fails |
| 16 | Slider | Drag slider, position changes | Drag outside range, clamped |
| 17 | Drag & Drop | Drag to drop zone, element dropped | Drop outside, element returns |
| 18 | File Upload | Select file, submit successfully | Submit without file shows error |
| 19 | Accordion | Click collapsed header, panel expands | Click expanded header, stays open |
| 20 | Selectable | Click item, item selected | Double-click, single selection kept |

## Logs

Each test run generates `logs/test_run.log` with detailed step-by-step logging.

## Notes

- Tests use `webdriver-manager` to auto-download browser drivers
- All tests log actions with Python's standard `logging` module
- Each scenario has exactly 2 test functions: `_positive` and `_negative`
- Each scenario is a separate class in its own file (grouped by feature area)