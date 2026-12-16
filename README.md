
# CodeAlpha Internship – Task 1: Web Scraping Using Python

## 1. Project Overview

This project is developed as part of the CodeAlpha Data Analytics Internship.

The main objective of this project is to collect data from a public website using Python Web Scraping techniques.

This project extracts quotes, author names, and tags from the Quotes to Scrape website and stores the collected information in a CSV file.

## 2. Website Used

https://quotes.toscrape.com/

## 3. Technologies Used

- Python 3.14
- Requests
- BeautifulSoup4
- Pandas
- Visual Studio Code

## 4. Project Features

- Connects to a website using Python Requests.
- Extracts HTML content using BeautifulSoup.
- Collects quotes and author names.
- Extracts associated tags.
- Automatically navigates through multiple pages.
- Converts extracted data into a Pandas DataFrame.
- Saves the collected information into a CSV file.
- Handles website connection errors.

## 5. Project Structure

```text
task_1/
│
├── data/
│   └── quotes.csv
│
├── scraper.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 6. Installation

Make sure Python is installed.

Install the required libraries using:

```bash
py -m pip install -r requirements.txt
```

## 7. How to Run the Project

Open the project folder in Visual Studio Code.

Open the terminal and execute:

```bash
py scraper.py
```

The program will automatically scrape the website and collect the data.

## 8. Output

The scraped data is saved in:

`data/quotes.csv`

The CSV file contains three columns:

1. Author
2. Quote
3. Tags

## 9. Learning Outcomes

Through this project, I learned:

- Basics of Web Scraping using Python.
- How to send HTTP requests.
- How to extract information from HTML pages.
- How to use BeautifulSoup for HTML parsing.
- How to organize data using Pandas.
- How to export data into CSV format.

## 10. Conclusion

This project demonstrates the practical implementation of Web Scraping using Python.

It helped me understand how to collect, extract, organize, and store data from a website.

## 11. Internship Details

**Internship:** CodeAlpha Data Analytics Internship

**Project:** Task 1 – Web Scraping Using Python

**Developed using:** Python, Requests, BeautifulSoup4 and Pandas.
