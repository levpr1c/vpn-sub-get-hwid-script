#!/usr/bin/env python3
# This script was created with the help of AI (opencode)
import requests
import base64
import argparse

try:
    import pyperclip
    HAS_CLIPBOARD = True
except ImportError:
    HAS_CLIPBOARD = False

HWID = "device-1"
DEVICE_OS = "Windows"
VER_OS = "11"
DEVICE_MODEL = "PC"
USER_AGENT = "v2rayNG/6.0"

def fetch_sub(url, custom_user_agent=None):
    headers = {
        "x-hwid": HWID,
        "x-device-os": DEVICE_OS,
        "x-ver-os": VER_OS,
        "x-device-model": DEVICE_MODEL,
        "user-agent": custom_user_agent or USER_AGENT,
    }
    r = requests.get(url, headers=headers)
    r.raise_for_status()
    return r.text

def decode_sub(content):
    try:
        return base64.b64decode(content).decode("utf-8")
    except Exception:
        return content

def main():
    parser = argparse.ArgumentParser(description="Fetch VPN configs from subscription URL")
    parser.add_argument("url", help="Subscription URL")
    parser.add_argument("--ua", "--user-agent", dest="user_agent", help="Custom User-Agent")
    parser.add_argument("--hwid", help="Custom HWID", default=HWID)
    parser.add_argument("--os", help="Device OS", default=DEVICE_OS)
    parser.add_argument("--ver-os", help="OS Version", default=VER_OS)
    parser.add_argument("--model", help="Device Model", default=DEVICE_MODEL)
    parser.add_argument("-c", "--copy", action="store_true", help="Copy configs to clipboard")
    parser.add_argument("-o", "--output", help="Save to file")
    args = parser.parse_args()

    device_os = args.os
    ver_os = args.ver_os
    device_model = args.model
    user_agent = args.user_agent or USER_AGENT

    headers = {
        "x-hwid": args.hwid,
        "x-device-os": device_os,
        "x-ver-os": ver_os,
        "x-device-model": device_model,
        "user-agent": user_agent,
    }

    r = requests.get(args.url, headers=headers)
    r.raise_for_status()
    content = r.text

    try:
        configs = base64.b64decode(content).decode("utf-8")
    except Exception:
        configs = content

    if args.output:
        with open(args.output, "w") as f:
            f.write(configs)
        print(f"Saved to {args.output}")

    if args.copy:
        if HAS_CLIPBOARD:
            pyperclip.copy(configs)
            print("Copied to clipboard")
        else:
            print("pip install pyperclip for clipboard support")

    print(configs)

if __name__ == "__main__":
    main()