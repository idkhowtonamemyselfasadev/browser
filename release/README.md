# Packages

`release/build.sh` makes the rpm (Fedora), the deb (Debian, Ubuntu) and the
Arch package from the current commit. Nothing it does leaves this machine.

On Ubuntu or Debian it needs
`sudo apt install git python3 dpkg-dev apt-utils rpm createrepo-c zstd`.

The engine has to be PyQt6-WebEngine 6.8 or newer, and both packages say so.
Ubuntu 24.04 and Mint 22 have 6.6, so apt refuses the package there.

## Publishing a version

People who added the repository get a published version with their next
`dnf upgrade` or `apt upgrade`. On Fedora the browser's automatic update can
install it without asking. So test it first.

1. Raise `release/VERSION` in a pull request and merge it. A version that has
   been published is never reused.
2. On an up-to-date `main`, refresh a checkout of the `gh-pages` branch:

   ```sh
   git fetch origin main gh-pages
   git switch main && git merge --ff-only origin/main
   git worktree add -B gh-pages ../browser-pages origin/gh-pages
   release/build.sh --site ../browser-pages
   ```

   This adds the new packages, keeps the newest three versions and rebuilds
   the indexes for dnf and apt.
3. Install the package from `release/out/` and start the browser.
4. Publish:

   ```sh
   cd ../browser-pages
   git add -A
   git commit -m "publish $(git -C ../browser show HEAD:release/VERSION)"
   git push origin gh-pages
   ```

5. After a few minutes, `dnf upgrade --refresh` or `apt update` should offer
   the new version.

To take a version back, revert that commit on `gh-pages` and push. Anyone who
already installed it keeps it until a higher version is published.

The packages are not signed: `browser.repo` has `gpgcheck=0` and the apt line
has `[trusted=yes]`. Signing them needs a key that only the owner should hold.

The macOS download (`browser-mac.tar`) is not built here.
