import csv

rows = [
    ["name", "email", "phone", "signup_date", "city"],
    ["  john smith ", "JOHN@Example.com ", "0555-123-456", "2024-01-15", "new york"],
    ["JOHN SMITH", "john@example.com", "0555123456", "15/01/2024", "New York "],
    ["sara ahmed", "sara@example", "55 567 890", "Feb 3, 2024", "  london"],
    ["Omar Khan", "omar.khan@mail.com", "", "2024/03/10", "LONDON"],
    ["  lina  mohd ", "LINA@MAIL.COM", "5551112222", "not a date", "Paris"],
    ["Omar Khan", "omar.khan@mail.com", "", "2024/03/10", "LONDON"],
]

with open("messy_customers.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

print("Created messy_customers.csv")
