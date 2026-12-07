#!/bin/sh
# Operation Phoenix 1.0 builder - run this file (macOS: double-click; Linux: ./build_mac_linux.command)
cd "$(dirname "$0")" && python3 phoenix_build.py
printf '\nPress Enter to close.'; read _
