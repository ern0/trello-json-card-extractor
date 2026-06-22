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

def get_card_data_from_actions(json_file, list_id):
    """
    Get all card names and descriptions from updateCard actions.
    Also checks for description updates specifically.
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

    card_info = {}  # Store card info by card ID

    # First, get all cards from the 'cards' array if available
    if 'cards' in data:
        for card in data['cards']:
            card_id = card.get('id')
            if card_id:
                card_info[card_id] = {
                    'name': card.get('name', ''),
                    'desc': card.get('desc', '')
                }

    # Then scan through actions to find which cards are in the target list
    cards_in_list = set()

    for action in data['actions']:
        if action.get('type') != 'updateCard':
            continue

        if 'data' not in action:
            continue

        # Skip if missing listBefore or listAfter
        if 'listBefore' not in action['data'] or 'listAfter' not in action['data']:
            continue

        if 'card' not in action['data']:
            continue

        # Check if the card is currently in the specified list
        list_after = action['data']['listAfter']
        if 'id' in list_after and list_after['id'] == list_id:
            card_data = action['data']['card']
            card_id = card_data.get('id')

            if card_id:
                cards_in_list.add(card_id)

                # Update name if available in this action
                if 'name' in card_data and card_id in card_info:
                    card_info[card_id]['name'] = card_data['name']

                # Check if this action contains description
                if 'desc' in card_data and card_data['desc']:
                    if card_id in card_info:
                        card_info[card_id]['desc'] = card_data['desc']
                    else:
                        card_info[card_id] = {
                            'name': card_data.get('name', ''),
                            'desc': card_data['desc']
                        }

    # Get the card info for cards in the list
    result = []
    for card_id in cards_in_list:
        if card_id in card_info:
            result.append((card_info[card_id]['name'], card_info[card_id]['desc']))
        else:
            # Fallback: try to get info from actions
            for action in data['actions']:
                if action.get('type') == 'updateCard':
                    if 'data' in action and 'card' in action['data']:
                        if action['data']['card'].get('id') == card_id:
                            card_data = action['data']['card']
                            result.append((
                                card_data.get('name', ''),
                                card_data.get('desc', '')
                            ))
                            break

    # Remove duplicates while preserving order
    seen = set()
    unique_cards = []
    for name, desc in result:
        if name not in seen:
            seen.add(name)
            unique_cards.append((name, desc))

    return unique_cards

def main():
    # Set up command line argument parsing
    parser = argparse.ArgumentParser(description='Find list ID and get card names/descriptions from Trello JSON')
    parser.add_argument('--list', required=True, help='Specifies the list name to search for')
    parser.add_argument('--file', required=True, help='Specifies the JSON file to read')

    # Parse arguments
    args = parser.parse_args()

    # Find the list ID
    list_id = find_list_id(args.file, args.list)

    if not list_id:
        print("List not found", file=sys.stderr)
        sys.exit(1)

    # Get and print all card names and descriptions in this list
    cards = get_card_data_from_actions(args.file, list_id)

    if not cards:
        print("No cards found in this list", file=sys.stderr)
        sys.exit(1)

    for card_name, card_desc in cards:
        print(card_name)
        if card_desc:
            print(f"  {card_desc}")

if __name__ == "__main__":
    main()
