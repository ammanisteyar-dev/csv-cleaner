# CSV Cleaner

Cleans messy customer CSV files in seconds. Fixes spacing, capitalization, phone numbers and date formats, blanks invalid emails, and removes duplicate customers.

## Before

    name,email,phone,signup_date,city
      john smith ,JOHN@Example.com ,0555-123-456,2024-01-15,new york
    JOHN SMITH,john@example.com,0555123456,15/01/2024,New York 
    sara ahmed,sara@example,55 567 890,"Feb 3, 2024",  london
    Omar Khan,omar.khan@mail.com,,2024/03/10,LONDON
      lina  mohd ,LINA@MAIL.COM,5551112222,not a date,Paris
    Omar Khan,omar.khan@mail.com,,2024/03/10,LONDON

## After

    name,email,phone,signup_date,city
    John Smith,john@example.com,0555123456,2024-01-15,New York
    Sara Ahmed,,55567890,2024-02-03,London
    Omar Khan,omar.khan@mail.com,,2024-03-10,London
    Lina Mohd,lina@mail.com,5551112222,,Paris

## What it does
- Trims extra spaces and fixes capitalization
- Converts all dates to YYYY-MM-DD
- Keeps only digits in phone numbers
- Blanks invalid emails and unreadable dates
- Removes duplicate customers
- Prints a summary of what changed

## How to run

    pip install -r requirements.txt
    python cleaner.py messy_customers.csv clean_customers.csv

## Built with
Python, pandas

## Need this for your own data?
I clean and automate spreadsheets for small businesses. Contact me through my Fiverr or Upwork profile.
