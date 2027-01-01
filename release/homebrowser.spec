# Built by release/build.sh, which passes in `pkgversion` and `stage`
# (a finished file tree). There is nothing to compile or unpack here.
%global __os_install_post %{nil}
%global _buildhost localhost
%global _binary_payload w19.zstdio

Name:           homebrowser
Version:        %{pkgversion}
Release:        1
Summary:        Minimal island-styled web browser
License:        GPL-3.0-only
URL:            https://github.com/idkhowtonamemyselfasadev/browser
BuildArch:      noarch
Requires:       python3
# browser.py imports QWebEnginePermission, new in 6.8
Requires:       python3-pyqt6-webengine >= 6.8
Provides:       browser = %{version}-%{release}
Conflicts:      browser < 9999

%description
A minimal, themeable web browser built on PyQt6 WebEngine. The package is
named homebrowser so it never clashes with another distribution's "browser"
package. The Qt WebEngine dependency is resolved by the package manager.

%install
cp -a %{stage}/. %{buildroot}/

# Python cannot write bytecode under /usr as a normal user, so without this
# every start compiles the whole browser again.
%post
/usr/bin/python3 -m compileall -q -f /usr/share/browser >/dev/null 2>&1 || :

%preun
if [ "$1" = 0 ]; then rm -rf /usr/share/browser/__pycache__; fi

%files
/usr/bin/homebrowser
/usr/share/browser
/usr/share/applications/browser.desktop
/usr/share/icons/hicolor/scalable/apps/browser.svg
