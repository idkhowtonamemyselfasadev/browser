#!/usr/bin/env bash
# Build the rpm, deb and Arch packages, and optionally refresh a checkout of
# the gh-pages branch with them. It never commits, pushes or publishes.
#
#   release/build.sh              packages into release/out/
#   release/build.sh --site DIR   the same, then update the package
#                                 repositories in DIR (a gh-pages checkout)
#
# The version is the one in release/VERSION. Only files that git tracks are
# packaged, as they are in HEAD, so nothing private lying next to the code
# can end up in a package.
#
# Needs: git, python3, dpkg-deb, rpmbuild; for --site also createrepo_c,
# dpkg-scanpackages and apt-ftparchive.
# Ubuntu: apt install dpkg-dev apt-utils rpm createrepo-c zstd
set -euo pipefail
umask 022
export LC_ALL=C

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(git -C "$HERE" rev-parse --show-toplevel)"
SITE_URL="${SITE_URL:-https://idkhowtonamemyselfasadev.github.io/browser}"
KEEP=3      # how many versions stay downloadable in the repositories
OUT="$HERE/out"

die() { echo "build.sh: $*" >&2; exit 1; }

SITE=""
case "${1:-}" in
    "") ;;
    --site) [ -d "${2:-}" ] || die "--site needs an existing directory"
            SITE="$(cd "$2" && pwd)"
            [ -f "$SITE/browser.repo" ] || die "$SITE is not a gh-pages checkout" ;;
    *) die "unknown option $1" ;;
esac

need="git python3 dpkg-deb rpmbuild"
[ -z "$SITE" ] || need="$need createrepo_c dpkg-scanpackages apt-ftparchive"
for tool in $need; do
    command -v "$tool" >/dev/null || die "$tool is missing"
done

# packages are made from HEAD; a forgotten commit should not go unnoticed
[ -z "$(git -C "$ROOT" status --porcelain --untracked-files=no)" ] \
    || die "there are uncommitted changes"

VERSION="$(git -C "$ROOT" show HEAD:release/VERSION)"
[[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || die "bad version '$VERSION'"
if [ -n "$SITE" ] && [ -e "$SITE/apt/homebrowser_${VERSION}_all.deb" ]; then
    die "$VERSION is already in $SITE: raise release/VERSION"
fi

# the commit's own date, so the same commit gives the same packages
SOURCE_DATE_EPOCH="$(git -C "$ROOT" log -1 --format=%ct)"
export SOURCE_DATE_EPOCH

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
rm -rf "$OUT"
mkdir -p "$OUT"

# --- the file tree all three packages share -------------------------------
STAGE="$WORK/stage"
APP="$STAGE/usr/share/browser"
mkdir -p "$APP" "$WORK/src"
git -C "$ROOT" archive HEAD | tar x -C "$WORK/src"
cd "$WORK/src"
for file in *.py *.html words-*.txt icon.svg LICENSE; do
    case "$file" in
        _*|test_*) continue ;;      # development tools and tests
        browser.py|agent.py|launch.py) mode=755 ;;
        *) mode=644 ;;
    esac
    install -m "$mode" "$file" "$APP/$file"
done
cp -r backgrounds "$APP/"
install -Dm755 release/homebrowser.in "$STAGE/usr/bin/homebrowser"
install -Dm644 release/browser.desktop "$STAGE/usr/share/applications/browser.desktop"
install -Dm644 icon.svg "$STAGE/usr/share/icons/hicolor/scalable/apps/browser.svg"
find "$STAGE" -exec touch -h -d "@$SOURCE_DATE_EPOCH" {} +
cd "$ROOT"

# --- rpm ------------------------------------------------------------------
rpmbuild -bb --quiet \
    --define "_topdir $WORK/rpm" --define "_rpmdir $OUT" \
    --define "_build_name_fmt %%{NAME}-%%{VERSION}-%%{RELEASE}.%%{ARCH}.rpm" \
    --define "use_source_date_epoch_as_buildtime 1" \
    --define "pkgversion $VERSION" --define "stage $STAGE" \
    "$WORK/src/release/homebrowser.spec"

# --- deb ------------------------------------------------------------------
# 6.8 is the first engine with QWebEnginePermission, which browser.py imports.
# Ubuntu 24.04 has 6.6: apt refuses there instead of installing a browser
# that cannot start.
DEB="$WORK/deb"
cp -a "$STAGE" "$DEB"
mkdir "$DEB/DEBIAN"
cat > "$DEB/DEBIAN/control" <<EOF
Package: homebrowser
Version: $VERSION
Section: web
Priority: optional
Architecture: all
Depends: python3, python3-pyqt6.qtwebengine (>= 6.8)
Provides: browser
Conflicts: browser
Replaces: browser
Installed-Size: $(du -sk --apparent-size "$STAGE" | cut -f1)
Maintainer: Browser <noreply@users.noreply.github.com>
Description: Minimal island-styled web browser
 A minimal, themeable web browser built on PyQt6 WebEngine. The Qt
 WebEngine dependency is resolved by apt.
EOF
# bytecode: see the same step in homebrowser.spec
cat > "$DEB/DEBIAN/postinst" <<'EOF'
#!/bin/sh
if [ "$1" = configure ]; then
    /usr/bin/python3 -m compileall -q -f /usr/share/browser >/dev/null 2>&1 || :
fi
EOF
cat > "$DEB/DEBIAN/prerm" <<'EOF'
#!/bin/sh
rm -rf /usr/share/browser/__pycache__
EOF
chmod 755 "$DEB/DEBIAN/postinst" "$DEB/DEBIAN/prerm"
# xz rather than zstd: every Debian and Ubuntu release still in use reads it
dpkg-deb -Zxz --root-owner-group --build "$DEB" \
    "$OUT/homebrowser_${VERSION}_all.deb" >/dev/null

# --- Arch: a tar of the tree and the PKGBUILD that unpacks it -------------
tar cf "$OUT/browser-$VERSION.tar" -C "$STAGE" --sort=name \
    --owner=0 --group=0 --numeric-owner --mtime="@$SOURCE_DATE_EPOCH" \
    --transform "s,^\.,browser-$VERSION," .
SHA="$(sha256sum "$OUT/browser-$VERSION.tar" | cut -d' ' -f1)"
sed -e "s,@VERSION@,$VERSION," -e "s,@SHA256@,$SHA," \
    -e "s,@SITE_URL@,$SITE_URL," "$WORK/src/release/PKGBUILD.in" > "$OUT/PKGBUILD"

echo "Built $VERSION:"
ls -l "$OUT"
[ -n "$SITE" ] || exit 0

# --- the package repositories ---------------------------------------------
mkdir -p "$SITE/apt" "$SITE/arch"
cp "$OUT"/*.rpm "$SITE/"
cp "$OUT"/*.deb "$SITE/apt/"
cp "$OUT"/*.tar "$OUT/PKGBUILD" "$SITE/arch/"

prune() {   # all but the newest $KEEP of the files given
    printf '%s\n' "$@" | sort -V | head -n "-$KEEP" | while read -r old; do
        rm -- "$old"
    done
}
prune "$SITE"/homebrowser-*.rpm
prune "$SITE"/apt/homebrowser_*.deb
prune "$SITE"/arch/browser-*.tar

rm -rf "$SITE/repodata"
createrepo_c --quiet --no-database --revision "$SOURCE_DATE_EPOCH" \
    --set-timestamp-to-revision "$SITE"

cd "$SITE/apt"
rm -f Packages Packages.gz Release
dpkg-scanpackages --multiversion . 2>/dev/null > Packages
gzip -9nk Packages
apt-ftparchive release . > "$WORK/Release"
mv "$WORK/Release" Release
chmod 644 Release

echo "Updated $SITE. Nothing is published until that checkout is pushed."
