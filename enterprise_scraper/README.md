# Enterprise Asynchronous Web Crawler & ETL Pipeline 🕷️📊

## Overview
An enterprise-grade data extraction and processing pipeline built with the **Scrapy** framework. This project demonstrates high-performance asynchronous crawling across a 50-page domain, coupled with a robust ETL (Extract, Transform, Load) pipeline to generate formatted Business Intelligence reports.

## 🎯 System Architecture & Features
* **Tier 4 Extraction (Asynchronous):** Utilizes Scrapy's async engine to concurrently crawl hundreds of pages, bypassing the limitations of synchronous synchronous requests.
* **Robust Data Pipeline:** Implements OOP principles to define strict data schemas (`items.py`) and on-the-fly data cleaning.
* **Bulletproof Parsing (Pandas):** Employs Regular Expressions (Regex) within Pandas to forcefully extract clean numerical data (prices) from messy text strings, ensuring data integrity.
* **Automated BI Formatting:** Uses `openpyxl` to automatically convert the raw CSV output into a highly styled, client-ready Excel dashboard with custom themes and auto-adjusted columns.

## 🛠️ Tech Stack
* **Framework:** Scrapy (Python)
* **Data Processing:** Pandas, Regex (`re`)
* **Export & Styling:** Openpyxl

## 📈 Sample Output
*Extracted 1,000+ records in seconds and formatted them into this clean database:*
[Include a screenshot of the purple Excel sheet here]