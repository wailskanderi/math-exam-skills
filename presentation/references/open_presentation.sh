#!/bin/bash
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "Opening Presentation Webapp in default browser..."
xdg-open "$DIR/index.html" || sensible-browser "$DIR/index.html" || firefox "$DIR/index.html" || google-chrome "$DIR/index.html"
