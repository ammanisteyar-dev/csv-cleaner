import sys
import pandas as pd
from dateutil import parser


def parse_date(value):
    if value is None or pd.isna(value):
        return None
    try:
        if value[:4].isdigit():
            parsed = parser.parse(value, yearfirst=True, dayfirst=False)
        else:
            parsed = parser.parse(value, dayfirst=True)
        return parsed.strftime("%Y-%m-%d")
    except (ValueError, OverflowError):
        return None


def clean(path_in, path_out):
    df = pd.read_csv(path_in, dtype=str)
    rows_in = len(df)

    # trim and collapse extra spaces in every column
    for col in df.columns:
        df[col] = df[col].str.strip().str.replace(r"\s+", " ", regex=True)

    # standardize formats
    df["name"] = df["name"].str.title()
    df["city"] = df["city"].str.title()
    df["email"] = df["email"].str.lower()
    df["phone"] = df["phone"].str.replace(r"\D", "", regex=True)
    df["signup_date"] = df["signup_date"].apply(parse_date)

    # blank out invalid emails
    valid = df["email"].fillna("").str.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    bad_emails = int((~valid & df["email"].notna()).sum())
    df.loc[~valid, "email"] = None

    bad_dates = int(df["signup_date"].isna().sum())

    # remove duplicates
    df = df.drop_duplicates(subset=["name", "email"])
    dupes = rows_in - len(df)

    df.to_csv(path_out, index=False)

    print(f"Rows in: {rows_in}")
    print(f"Rows out: {len(df)}")
    print(f"Duplicates removed: {dupes}")
    print(f"Invalid emails blanked: {bad_emails}")
    print(f"Unreadable dates blanked: {bad_dates}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python cleaner.py input.csv output.csv")
        sys.exit(1)
    clean(sys.argv[1], sys.argv[2])
