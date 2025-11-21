#!/usr/bin/env python3
"""
Password Generator with PwPush Integration

Generates passwords in the format: word-WORD-word-##
Creates a pwpush link with expiry date
"""

import random
import requests
import argparse
from datetime import datetime, timedelta
import sys


def fetch_wordlist(url):
    """Fetch wordlist from GitHub gist."""
    try:
        response = requests.get(url)
        response.raise_for_status()
        words = [word.strip() for word in response.text.splitlines()]
        return [w for w in words if w]  # Filter out empty strings
    except Exception as e:
        print(f"Error fetching wordlist: {e}", file=sys.stderr)
        sys.exit(1)


def generate_password(wordlist):
    """
    Generate a password in the format: word-WORD-word-##

    Args:
        wordlist: List of words to choose from

    Returns:
        str: Generated password
    """
    # Select 3 random words
    words = random.sample(wordlist, 3)

    # Format: lowercase-UPPERCASE-lowercase-##
    password = f"{words[0].lower()}-{words[1].upper()}-{words[2].lower()}-{random.randint(10, 99)}"

    return password


def create_pwpush(password, expiry_date):
    """
    Create a pwpush link with the password and expiry date.

    Args:
        password: The password to push
        expiry_date: Expiry date as datetime object

    Returns:
        str: The pwpush URL
    """
    url = "https://pwpush.com/p.json"

    # Calculate days until expiry
    days_until_expiry = (expiry_date - datetime.now()).days

    # Ensure at least 1 day
    if days_until_expiry < 1:
        days_until_expiry = 1

    payload = {
        "password": {
            "payload": password,
            "expire_after_days": days_until_expiry,
            "expire_after_views": 5,  # Default to 5 views
            "deletable_by_viewer": False
        }
    }

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()

        # Extract the URL token
        url_token = data.get('url_token')
        if url_token:
            return f"https://pwpush.com/p/{url_token}"
        else:
            print("Error: No URL token received from pwpush", file=sys.stderr)
            return None
    except Exception as e:
        print(f"Error creating pwpush: {e}", file=sys.stderr)
        return None


def parse_date(date_string):
    """
    Parse date string in various formats.

    Args:
        date_string: Date string (YYYY-MM-DD or +Nd for N days from now)

    Returns:
        datetime: Parsed datetime object
    """
    # Check if it's relative format like "+7d" for 7 days from now
    if date_string.startswith('+') and date_string.endswith('d'):
        try:
            days = int(date_string[1:-1])
            return datetime.now() + timedelta(days=days)
        except ValueError:
            print(f"Invalid relative date format: {date_string}", file=sys.stderr)
            sys.exit(1)

    # Try parsing as absolute date
    try:
        return datetime.strptime(date_string, "%Y-%m-%d")
    except ValueError:
        try:
            return datetime.strptime(date_string, "%Y/%m/%d")
        except ValueError:
            print(f"Invalid date format: {date_string}. Use YYYY-MM-DD or +Nd", file=sys.stderr)
            sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a random password and create a pwpush link with expiry date",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --date 2025-12-31
  %(prog)s --date +7d  (7 days from now)
  %(prog)s -d 2025/12/25
        """
    )

    parser.add_argument(
        '-d', '--date',
        required=True,
        help='Expiry date (YYYY-MM-DD or +Nd for N days from now)'
    )

    parser.add_argument(
        '--wordlist-url',
        default='https://gist.githubusercontent.com/Odysseus32/057560ec14261ded0d5338566ec8e1a7/raw',
        help='URL to wordlist (default: GitHub gist)'
    )

    args = parser.parse_args()

    # Parse the expiry date
    expiry_date = parse_date(args.date)

    # Fetch wordlist
    print("Fetching wordlist...")
    wordlist = fetch_wordlist(args.wordlist_url)
    print(f"Loaded {len(wordlist)} words")

    # Generate password
    password = generate_password(wordlist)

    # Create pwpush link
    print("Creating pwpush link...")
    pwpush_url = create_pwpush(password, expiry_date)

    # Output results
    print("\n" + "="*60)
    print("PASSWORD GENERATED SUCCESSFULLY")
    print("="*60)
    print(f"\nPlaintext Password: {password}")
    print(f"\nPwPush Link: {pwpush_url}")
    print(f"Expiry Date: {expiry_date.strftime('%Y-%m-%d')}")
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
