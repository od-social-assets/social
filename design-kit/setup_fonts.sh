#!/bin/sh
# Install the kit's Roboto weights so rsvg-convert renders the masters correctly.
mkdir -p "$HOME/.fonts" && cp "$(dirname "$0")"/fonts/*.ttf "$HOME/.fonts/" && fc-cache -f >/dev/null 2>&1 || true
