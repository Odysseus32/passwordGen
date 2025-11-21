# passwordGen

Generates passwords & pwpush links quickly for ROC use

## Description

This Python script generates secure passwords in the format `word-WORD-word-##` and automatically creates a PwPush link with a specified expiry date. Perfect for quickly generating and sharing temporary passwords.

## Password Format

- `word`: lowercase word from wordlist
- `WORD`: uppercase word from wordlist
- `word`: lowercase word from wordlist
- `##`: two-digit random number (10-99)

Example: `apple-MOUNTAIN-basket-42`

## Features

- Generates random passwords using a curated wordlist
- Creates PwPush links with custom expiry dates
- Supports both absolute and relative date formats
- Easy to use command-line interface

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Odysseus32/passwordGen.git
cd passwordGen
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Make the script executable (optional):
```bash
chmod +x password_generator.py
```

## Usage

### Basic Usage

```bash
python password_generator.py --date 2025-12-31
```

### Using Relative Dates

```bash
# 7 days from now
python password_generator.py --date +7d

# 30 days from now
python password_generator.py --date +30d
```

### Command-Line Options

- `-d, --date`: Expiry date (required)
  - Format: `YYYY-MM-DD` or `+Nd` (N days from now)
  - Examples: `2025-12-31`, `+7d`

- `--wordlist-url`: Custom wordlist URL (optional)
  - Default: GitHub gist wordlist

### Examples

```bash
# Expire on a specific date
python password_generator.py --date 2025-12-25

# Expire in 14 days
python password_generator.py -d +14d

# Use custom wordlist
python password_generator.py --date +7d --wordlist-url https://example.com/wordlist.txt
```

## Output

The script outputs:
1. The plaintext password
2. The PwPush link
3. The expiry date

Example output:
```
============================================================
PASSWORD GENERATED SUCCESSFULLY
============================================================

Plaintext Password: apple-MOUNTAIN-basket-42

PwPush Link: https://pwpush.com/p/abc123xyz

Expiry Date: 2025-12-31

============================================================
```

## Requirements

- Python 3.6+
- requests library

## License

See LICENSE file for details.
