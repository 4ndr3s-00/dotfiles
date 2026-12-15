#!/usr/bin/env fish
# Wrapper para usuarios de Fish shell que delega al instalador portable
set -l SCRIPT_DIR (dirname (status -f))
exec bash "$SCRIPT_DIR/install.sh" $argv
