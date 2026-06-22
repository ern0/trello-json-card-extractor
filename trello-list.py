#!/usr/bin/env python3
import json
import argparse
import sys

def find_list_id(json_file, list_name):
    """
    Find the ID of a list by scanning the 'actions' array in the JSON file.
    Returns the list ID if found, None otherwise.
    """
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File '{json_file}' not found.", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in file '{json_file}'.", file=sys.stderr)
        sys.exit(1)

    if 'actions' not in data:
        print("Error: 'actions' key not found in JSON.", file=sys.stderr)
        sys.exit(1)

    # Find the list ID by matching list name
    for action in data['actions']:
        if 'data' in action and 'list' in action['data']:
            list_data = action['data']['list']
            if 'name' in list_data and list_data['name'] == list_name:
                if 'id' in list_data:
                    return list_data['id']

    return None

def get_card_names(json_file, list_id):
    """
    Get all card names from updateCard actions where the card is in the specified list.
    Skips items that don't have both 'listBefore' and 'listAfter'.
    """
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File '{json_file}' not found.", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in file '{json_file}'.", file=sys.stderr)
        sys.exit(1)

    if 'actions' not in data:
        print("Error: 'actions' key not found in JSON.", file=sys.stderr)
        sys.exit(1)

    card_names = []

    # Scan through all actions for card updates
    for action in data['actions']:
        # Only process updateCard actions
        if action.get('type') != 'updateCard':
            continue

        if 'data' not in action:
            continue

        if 'listBefore' not in action['data'] and 'listAfter' not in action['data']:
            continue

        if 'card' not in action['data']:
            continue

        card_names.append(action['data']['card']['name'])

    # Remove duplicates while preserving order
    seen = set()
    unique_card_names = []
    for name in card_names:
        if name not in seen:
            seen.add(name)
            unique_card_names.append(name)

    return unique_card_names

def main():
    # Set up command line argument parsing
    parser = argparse.ArgumentParser(description='Find list ID and get card names from Trello JSON actions')
    parser.add_argument('--list', required=True, help='Specifies the list name to search for')
    parser.add_argument('--file', required=True, help='Specifies the JSON file to read')

    # Parse arguments
    args = parser.parse_args()

    # Find the list ID
    list_id = find_list_id(args.file, args.list)

    if not list_id:
        print("List not found", file=sys.stderr)
        sys.exit(1)

    # Print the list ID
    print(list_id)

    # Get and print all card names in this list
    card_names = get_card_names(args.file, list_id)

    for card_name in card_names:
        print("CARD:", card_name)

if __name__ == "__main__":
    main()
