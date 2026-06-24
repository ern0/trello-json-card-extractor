#!/usr/bin/env python3
import json
import argparse
import sys

def find_list_id(json_file, list_name):
    """Find list ID by scanning actions."""
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    for action in data.get('actions', []):
        if action.get('data', {}).get('list', {}).get('name') == list_name:
            list_id = action['data']['list'].get('id')
            if list_id:
                return list_id

    return None

def get_cards_in_list(json_file, list_id):
    """Get all non-archived cards in specified list."""
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    return [
        {'name': card.get('name', ''), 'desc': card.get('desc', '')}
        for card in data.get('cards', [])
        if card.get('idList') == list_id and not card.get('closed', False)
    ]

def main():
    parser = argparse.ArgumentParser(description='List cards in a Trello list')
    parser.add_argument('--list', required=True, help='List name to search for')
    parser.add_argument('--file', required=True, help='JSON file to read')
    parser.add_argument('--reverse', action='store_true', help='Reverse card order')

    args = parser.parse_args()

    list_id = find_list_id(args.file, args.list)
    if not list_id:
        print("List not found", file=sys.stderr)
        sys.exit(1)

    cards = get_cards_in_list(args.file, list_id)

    if not cards:
        print("No cards found in this list", file=sys.stderr)
        sys.exit(1)

    if args.reverse:
        cards.reverse()

    print("<html><body><ul>")
    for card in cards:
        print(f" <li> {card['name']}")
        if card['desc']:
            print(f" <br/> <i> {card['desc']} </i>")
        print("</li>")
    print("</ul></body></html>")

if __name__ == "__main__":
    main()
