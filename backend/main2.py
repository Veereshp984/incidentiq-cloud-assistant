import requests
from bs4 import BeautifulSoup
import re

document_url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"

def decode_message(document_url):
    page = requests.get(document_url)
    page.raise_for_status()

    parsed_page = BeautifulSoup(page.text,"html.parser")
    points = []

    for data_table in parsed_page.find_all("table"):
        table_rows = data_table.find_all("tr")

        if not table_rows:
            continue

        column_names = [
            re.sub(r"[^a-z]", "", item.get_text().lower())
            for item in table_rows[0].find_all(["td","th"])
        ]

        required_columns = [
            "xcoordinate","character","ycoordinate"
        ]

        if not all(name in column_names for name in required_columns):
            continue

        x_col = column_names.index("xcoordinate")
        symbol_col = column_names.index("character")
        y_col = column_names.index("ycoordinate")

        for table_row in table_rows[1:]:
            values = table_row.find_all(["td","th"])

            if len(values) <= max(x_col, symbol_col, y_col):
                continue

            horizontal = int(values[x_col].get_text(strip=True))
            symbol = values[symbol_col].get_text(strip=True)
            vertical = int(values[y_col].get_text(strip=True))

            points.append((horizontal, vertical, symbol))

        break

    if not points:
        raise ValueError("Unable to find coordinate information")

    width = max(point[0] for point in points)
    height = max(point[1] for point in points)

    character_position = {
        (horizontal, vertical): symbol
        for horizontal, vertical, symbol in points
    }

    for row_num in range(height, -1, -1):
        output_line = "".join(
            character_position.get((col_num, row_num), " ")
            for col_num in range(width + 1)
        )

        print(output_line)


decode_message(document_url)