import csv
from pprint import pprint

csv_file = r"D:\PROJET_METIER\CV_parser_claidia\src\parsed_resumes.csv"

with open(csv_file, mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        pprint(row)