#!/usr/bin/env python3

import json
import argparse
import sys
import html
from openpyxl import Workbook


def load_json(json_file):
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def find_list_id(data, list_name):
    for lst in data.get("lists", []):
        if lst.get("name") == list_name:
            return lst.get("id")

    for action in data.get("actions", []):
        list_data = action.get("data", {}).get("list")
        if list_data and list_data.get("name") == list_name:
            return list_data.get("id")

    return None


def extract_checklists(data):
    result = {}

    for checklist in data.get("checklists", []):
        card_id = checklist.get("idCard")

        items = []
        for item in checklist.get("checkItems", []):
            mark = "☑" if item.get("state") == "complete" else "☐"
            items.append({
                "text": item.get("name", ""),
                "checked": mark
            })

        result.setdefault(card_id, []).append({
            "name": checklist.get("name", ""),
            "items": items
        })

    return result


def get_cards(data, list_id, reverse=False):
    """Get non-archived cards belonging to list_id, in board order."""
    cards_by_id = {}
    card_order = []

    for card in data.get("cards", []):
        card_id = card.get("id")

        cards_by_id[card_id] = {
            "id": card_id,
            "name": card.get("name", ""),
            "desc": card.get("desc", ""),
            "idList": card.get("idList")
        }

        if card.get("idList") == list_id and not card.get("closed", False):
            card_order.append(card_id)

    if reverse:
        card_order.reverse()

    return [cards_by_id[cid] for cid in card_order]


def backticks_to_code(text):

    parts = text.split("`")
    if len(parts) < 2:
        return text

    result = parts[0]
    for n, part in enumerate(parts[1:]):
        tag = "&nbsp;&nbsp;<code>" if n % 2 == 0 else "</code>"
        result += tag + part

    if len(parts) % 2 == 0:
        result += "</code>"

    return result


def export_html(cards, checklists, outfile):

    with open(outfile, "w", encoding="utf-8") as f:

        f.write("""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Trello export</title>
</head>
<body>
""")

        f.write("<hr/>")
        for card in cards:

            name = html.escape(card["name"])
            f.write(f"<h3>{name}</h3>")

            if card["desc"]:
                desc = html.escape(card["desc"]);
                desc = desc.replace("\n-", "\n&nbsp;•")
                desc = desc.replace("\n", "<br>")
                desc = backticks_to_code(desc)
                f.write(f"{desc}")

            for cl in checklists.get(card["id"], []):

                cl_name = html.escape(cl["name"])
                f.write(f"<br><b>{cl_name}</b>")
                f.write("<ul>")

                for item in cl["items"]:
                    text = html.escape(item["text"])
                    f.write(
                        f"<li>{item['checked']} {text}</li>"
                    )

                f.write("</ul>")

            f.write("<br/><hr/>\n")

        f.write("""
</body>
</html>
""")


def export_xlsx(cards, checklists, outfile):

    wb = Workbook()
    ws = wb.active
    ws.title = "Trello"

    ws.append([
        "Card",
        "Description",
        "Checklist",
        "Item",
        "Done"
    ])

    for card in cards:

        if card["id"] not in checklists:
            ws.append([
                card["name"],
                card["desc"],
                "",
                "",
                ""
            ])
            continue

        first_row = True

        for cl in checklists[card["id"]]:

            for item in cl["items"]:

                if first_row:
                    ws.append([
                        card["name"],
                        card["desc"],
                        cl["name"],
                        item["text"],
                        item["checked"]
                    ])
                    first_row = False
                else:
                    ws.append([
                        "",
                        "",
                        cl["name"],
                        item["text"],
                        item["checked"]
                    ])

    wb.save(outfile)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--list", required=True)
    parser.add_argument("--file", required=True)
    parser.add_argument(
        "--output",
        choices=["html", "xlsx"],
        default="html"
    )
    parser.add_argument("--outfile")
    parser.add_argument("--reverse", action="store_true")

    args = parser.parse_args()

    data = load_json(args.file)

    list_id = find_list_id(data, args.list)

    if not list_id:
        print("List not found", file=sys.stderr)
        sys.exit(1)

    cards = get_cards(data, list_id, args.reverse)

    if not cards:
        print("No cards found", file=sys.stderr)
        sys.exit(1)

    checklists = extract_checklists(data)

    if args.outfile:
        outfile = args.outfile
    else:
        outfile = "report.html" if args.output == "html" else "report.xlsx"

    if args.output == "html":
        export_html(cards, checklists, outfile)
    else:
        export_xlsx(cards, checklists, outfile)


if __name__ == "__main__":
    main()
