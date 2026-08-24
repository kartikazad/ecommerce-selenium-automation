# 🛒 E-Commerce Selenium Automation

![Selenium Tests](https://github.com/kartikazad/ecommerce-selenium-automation/actions/workflows/tests.yml/badge.svg)

A Python-based Selenium automation framework for testing a mini e-commerce web application using **Pytest**, **Selenium WebDriver**, and the **Page Object Model (POM)** design pattern.

The project automates UI scenarios such as homepage validation, product selection, cart functionality, and multiple-product workflows.

---

## 🚀 Tech Stack

- **Python**
- **Selenium WebDriver**
- **Pytest**
- **Chrome WebDriver**
- **Page Object Model (POM)**
- **Git & GitHub**
- **GitHub Actions**
- **Pytest HTML Reports**

---

## 🧪 Test Coverage

The current test suite contains **7 automated tests**.

| Test | Description |
|---|---|
| `test_homepage_loads` | Verifies that the homepage loads correctly |
| `test_cart_starts_empty` | Verifies that the cart starts with 0 items |
| `test_add_product_to_cart` | Verifies that a product can be added to the cart |
| `test_add_two_products` | Verifies that multiple products can be added |
| `test_product_is_marked_as_added` | Verifies the `Added ✓` state after adding a product |
| `test_add_specific_product` | Verifies that a specific product can be selected |
| `test_add_multiple_specific_products` | Verifies multiple specific products can be selected and added |

### Current Result

**7 tests passing ✅**

---

## 🏗️ Project Structure

```text
ecommerce-selenium-automation/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── pages/
│   ├── home_page.py
│   └── cart_page.py
│
├── tests/
│   └── test_home.py
│
├── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md