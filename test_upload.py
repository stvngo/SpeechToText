#!/usr/bin/env python3
"""Simple script to POST a WAV file to the /uploadAudio endpoint.

Usage:
  python test_upload.py --file recording.wav [--url http://localhost:8888/uploadAudio] [--multipart]

Defaults to sending raw bytes (the server expects raw request body). Use --multipart to send as multipart/form-data.
"""
import argparse
from pathlib import Path
import sys

import requests


def main():
    p = argparse.ArgumentParser(description='POST a WAV file to /uploadAudio')
    p.add_argument('--file', '-f', required=True, help='Path to WAV file to send')
    p.add_argument('--url', '-u', default='http://localhost:8888/uploadAudio', help='Endpoint URL')
    p.add_argument('--multipart', action='store_true', help='Send as multipart/form-data (server must accept files)')
    args = p.parse_args()

    path = Path(args.file)
    if not path.exists():
        print(f'File not found: {path}', file=sys.stderr)
        sys.exit(2)

    if args.multipart:
        with open(path, 'rb') as f:
            files = {'file': (path.name, f, 'audio/wav')}
            resp = requests.post(args.url, files=files)
    else:
        with open(path, 'rb') as f:
            resp = requests.post(args.url, data=f, headers={'Content-Type': 'audio/wav'})

    try:
        print('Status:', resp.status_code)
        print('Response JSON:')
        print(resp.json())
    except Exception:
        print('Status:', resp.status_code)
        print('Response text:')
        print(resp.text)


if __name__ == '__main__':
    main()
