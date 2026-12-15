# Python Selenium Pytest Automation Framework

A highly scalable, robust, and reusable End-to-End (E2E) Web Automation Framework developed using **Python**, **Selenium WebDriver**, and **Pytest**. Built using the **Page Object Model (POM)** architecture, custom command-line hooks, cross-browser execution, parallel processing, and data-driven testing capabilities.

---

## 🌟 Key Framework Features

* **Page Object Model (POM):** Decouples web page locators and actions from test logic for improved maintainability and reusability.
* **Flexible Cross-Browser Support:** Defaults to **Firefox** for execution stability; easily switchable to **Chrome** or other browsers via command-line flags.
* **Parallel Execution:** Integrated with `pytest-xdist` to run test cases concurrently across multiple threads (`-n 2`), reducing build runtime.
* **Data-Driven Testing:** Test data and credentials are externalized into JSON/Excel files, allowing multienvironment testing without changing code.
* **CI/CD Ready:** Fully compatible with continuous integration tools like **Jenkins** (supports headed and headless modes).
* **Custom CLI Hooks:** Uses `conftest.py` to accept dynamic command-line options (`--browser_name`, report paths).
* **Automated HTML Reporting:** Generates clean, graphical execution reports using `pytest-html`.

---

## 📁 Framework Directory Structure

```text
auto-pytest-project/
│
├── pageObjects/                  # Page Class files containing locators & page actions (POM)
│   ├── LoginPage.py
│   └── ShopPage.py
│
├── utilities/                    # Base classes, custom logging, and helper tools
│   └── BaseClass.py
│
├── data/                         # Externalized test data files (JSON / Excel)
│   └── test_e2eTestFramework.json
│
├── reports/                      # Auto-generated HTML execution reports
│   └── report.html
│
├── tests/                        # Test scripts containing assertion logic
│   └── test_e2eTestFramework.py
│
├── conftest.py                   # Pytest fixtures, browser invocation hooks & CLI options
├── pytest.ini                    # Pytest markers and configuration settings
├── requirements.txt              # Dependencies & library versions
└── README.md                     # Framework documentation

 ```

## 🚀 Setup & Execution Guide

1. Install Dependencies
pip install -r requirements.txt

2. Basic Run (Default Browser: Firefox)
pytest

3. Cross-Browser Run (Selecting Chrome)
pytest --browser_name chrome

4. Advanced Parallel & Tagged Execution with HTML Report
pytest -n 2 -m smoke --browser_name firefox --html=reports/report.html

## ⚙️ Command-Line Flags Breakdown

| Flag | Function |
|---|---|
| -n 2 | Runs tests in parallel across 2 worker threads (pytest-xdist). |
| -m smoke | Filters and executes tests tagged with @pytest.mark.smoke. |
| --browser_name firefox | Selects browser runtime preference (firefox / chrome). |
| --html=reports/report.html | Saves a standalone HTML report at the specified location. |

## 🛠️ Tech Stack & Dependencies
 * Language: Python 3.x
 * Automation: Selenium WebDriver
 * Test Runner: Pytest
 * Parallel Execution: pytest-xdist
 * Reporting: pytest-html
 * Data Utility: JSON / OpenPyXL (Excel)

***
