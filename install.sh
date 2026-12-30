#!/bin/sh
# Installs Drunk for this user: ./install.sh, and ./install.sh --remove takes everything away again.
set -e
here=$(cd "$(dirname "$0")" && pwd)
data="${XDG_DATA_HOME:-$HOME/.local/share}"
bin="$HOME/.local/bin"
icons="$data/icons/hicolor/scalable/apps"
if [ "$1" = --remove ]; then
    rm -f "$bin/drunk" "$bin/drunk-terminal" "$icons/drunk.svg" "$data/applications/drunk.desktop" "${XDG_CONFIG_HOME:-$HOME/.config}/drunk"
    echo "Drunk is gone"
    exit
fi
[ -x "$here/drunk" ] || { echo "there is no program here yet, run ./build.sh first"; exit 1; }
mkdir -p "$bin" "$icons" "$data/applications"
install -m 755 "$here/drunk" "$bin/drunk"
install -m 755 "$here/drunk-terminal" "$bin/drunk-terminal"
install -m 644 "$here/drunk.svg" "$icons/drunk.svg"
cat > "$data/applications/drunk.desktop" <<END
[Desktop Entry]
Type=Application
Name=Drunk
GenericName=Roblox launcher
Comment=Roblox at a lower resolution, stretched over the screen
Exec="$bin/drunk"
Icon=drunk
Terminal=false
Categories=Game;
Keywords=roblox;sober;fps;stretched;
END
echo "Drunk is in the app menu"
