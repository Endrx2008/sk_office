#!/bin/sh
# Copyright (C) 2026 Enrico Miot (EndrX)
# Licensed under GNU GPL v3 or later — see the LICENSE file or <https://www.gnu.org/licenses/>
# SPDX-License-Identifier: GPL-3.0-or-later
# Build dist/sk-office_<version>_all.deb (Skorpion OS / Debian 13).
set -eu
umask 022
cd "$(dirname "$0")/.."
PKG=sk-office
VERSION=$(sed -n 's/.*<version value="\(.*\)".*/\1/p' writer/description.xml)
STAGE="$PWD/build/deb/${PKG}_${VERSION}_all"
rm -rf "$STAGE"
EXT="$STAGE/usr/lib/libreoffice/share/extensions"
for app in writer calc math; do
    mkdir -p "$EXT/skai-$app"
    tar -C "$app" --exclude=__pycache__ -cf - . | tar -C "$EXT/skai-$app" -xf -
done
find "$EXT" -type f -exec chmod 644 {} +

install -D -m 644 README.md "$STAGE/usr/share/doc/$PKG/README.md"
cat > "$STAGE/usr/share/doc/$PKG/copyright" <<TXT
Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
Upstream-Name: sk_office
Upstream-Contact: Enrico Miot (EndrX)

Files: *
Copyright: 2026 Enrico Miot
License: GPL-3.0-or-later
 On Debian systems the full text is in /usr/share/common-licenses/GPL-3.
TXT
mkdir -p "$STAGE/DEBIAN"
cat > "$STAGE/DEBIAN/control" <<CTL
Package: $PKG
Version: $VERSION
Section: editors
Priority: optional
Architecture: all
Installed-Size: $(du -sk "$STAGE/usr" | cut -f1)
Depends: libreoffice-core, python3-uno
Recommends: libreoffice-writer, libreoffice-calc, libreoffice-math, skai-manager
Suggests: sk-notes
Maintainer: Enrico Miot (EndrX) <maintainer@localhost>
Homepage: https://github.com/Endrx2008/sk_office
Description: SKAI for LibreOffice
 The local AI of Skorpion OS in the sidebar of Writer, Calc and Math: a chat
 that edits the document after asking, summaries, explanations and formulas.
 The three extensions are available to every user.
CTL
find "$STAGE" -type d -exec chmod 755 {} +
mkdir -p dist
fakeroot dpkg-deb --build -Zxz "$STAGE" "dist/${PKG}_${VERSION}_all.deb" >/dev/null
echo "built dist/${PKG}_${VERSION}_all.deb"
