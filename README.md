# FileWatch – File Integrity Monitor

## Project Overview
FileWatch is a Python-based cybersecurity tool that monitors file integrity using SHA-256 cryptographic hashing.

It detects changes in files by comparing their current hash values with previously stored hash values.

## Features
- Calculates SHA-256 hashes.
- Reads files in binary mode.
- Processes files in 4096-byte chunks.
- Stores previous hashes in JSON format.
- Detects modified files.
- Identifies new and deleted files.
- Detects unchanged files.
- Handles missing and unreadable files.

## Technologies Used
- Python 3
- hashlib
- os
- json

## Project Structure
```text
FileWatch/
├── filewatch.py
├── file_hashes.json
├── README.md
└── test_folder/
    ├── file1.txt
    ├── file2.txt
    ├── file3.txt
    ├── file4.txt
    └── file5.txt
```

## How to Run
1. Clone the repository.
2. Open the project folder in VS Code.
3. Run:

```bash
python filewatch.py
```

## Testing
1. Run the script to create the initial hash baseline.
2. Run it again to check unchanged files.
3. Modify one character in a text file.
4. Run the script again.
5. Observe the MODIFIED status.

## Ethical and Legal Note
Scanning or attacking systems you do not own or have written permission to test is illegal.

This tool only monitors my own test folder and is intended for educational and authorised use.

## Learning Outcomes
- Understanding cryptographic hashing.
- Learning SHA-256 using Python.
- Understanding file integrity monitoring.
- Detecting file modifications through hash comparison.