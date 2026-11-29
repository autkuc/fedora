%global modules_commit e83d0efc6ba1af756eb82e8d199c9c34e4ebc96b
%global vmime_commit 5551fec2ff6db6fd87542bcffb7c968f21a739bb

Name:           gpgfrontend
Version:        2.2.5
Release:        %autorelease
Summary:        Modern, cross-platform OpenPGP tool with a dual GnuPG and rPGP core

License:        GPL-3.0-or-later AND OFL-1.1
URL:            https://gpgfrontend.bktus.com
Source0:        https://github.com/saturneric/GpgFrontend/archive/refs/tags/v%{version}.tar.gz#/gpgfrontend-%{version}.tar.gz
Source1:        https://github.com/saturneric/GpgFrontend-Modules/archive/%{modules_commit}.tar.gz#/gpgfrontend-modules-%{modules_commit}.tar.gz

Patch0:         gpgfrontend-2.2.5-unbundle-deps.patch
Patch1:         vmime-openssl4.patch

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  cmake >= 3.24
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  git-core
BuildRequires:  cargo
BuildRequires:  rustc
BuildRequires:  corrosion
BuildRequires:  gpgme-devel >= 1.24.2
BuildRequires:  libassuan-devel
BuildRequires:  libgpg-error-devel
BuildRequires:  libarchive-devel >= 3.6.2
BuildRequires:  libsodium-devel
BuildRequires:  lua-devel
BuildRequires:  openssl-devel
BuildRequires:  qt6-qtbase-devel >= 6.5
BuildRequires:  qt6-qttools-devel >= 6.5
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib

Requires:       gnupg2
Requires:       hicolor-icon-theme
Requires:       shared-mime-info
Requires:       desktop-file-utils
Requires:       qt6-qttranslations
Suggests:       libsecret

%description
GpgFrontend is a free, open-source, robust yet user-friendly, compact and
cross-platform tool for OpenPGP encryption with a dual GnuPG and rPGP engine.

%prep
%autosetup -N -n GpgFrontend-%{version}
%patch -P0 -p1

rm -rf modules
mkdir -p modules
tar -xzf %{SOURCE1} --strip-components=1 -C modules

rm -rf modules/src/m_email/vmime
mkdir -p modules/src/m_email/vmime
git -C modules/src/m_email/vmime init -q
git -C modules/src/m_email/vmime remote add origin https://git.bktus.com/GpgFrontend/vmime.git
git -C modules/src/m_email/vmime fetch -q --depth 1 origin %{vmime_commit}
git -C modules/src/m_email/vmime checkout -q FETCH_HEAD
rm -rf modules/src/m_email/vmime/.git
%patch -P1 -p1 -d modules/src/m_email/vmime

%build
export CARGO_HOME="%{_builddir}/.cargo"
%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DGPGFRONTEND_BUILD_MODE=release \
    -DGPGFRONTEND_BUILD_FLAVOR=installed \
    -DGPGFRONTEND_INSTALL_KIND=distro \
    -DGPGFRONTEND_BUILD_APP_FOR_PACKAGE=ON \
    -DGPGFRONTEND_LINK_GPGME_INTO_CORE=OFF \
    -DGPGFRONTEND_INTEGRATED_MODULE_NATIVE_BINDING=OFF
%cmake_build

%install
%cmake_install

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/com.bktus.gpgfrontend.desktop
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/com.bktus.gpgfrontend.metainfo.xml || :

%files
%license %{_datadir}/licenses/%{name}/COPYING
%license %{_datadir}/licenses/%{name}/OFL-1.1-JetBrainsMono.txt
%doc %{_datadir}/doc/%{name}/README.md
%{_bindir}/gpgfrontend
%{_libdir}/libgf_*.so*
%{_libdir}/gpgfrontend/
%{_datadir}/gpgfrontend/
%{_datadir}/applications/com.bktus.gpgfrontend.desktop
%{_metainfodir}/com.bktus.gpgfrontend.metainfo.xml
%{_datadir}/mime/packages/com.bktus.gpgfrontend.xml
%{_datadir}/pixmaps/com.bktus.gpgfrontend.png
%{_datadir}/icons/hicolor/*/apps/com.bktus.gpgfrontend.png

%changelog
%autochangelog
