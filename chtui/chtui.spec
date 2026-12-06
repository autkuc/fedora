%global commit        69dcba0338bc7ef958a16182d961888183c54005
%global shortcommit   %(c=%{commit}; echo ${c:0:7})
%global snapdate      20261202

Name:           chtui
Version:        0.1.0~%{snapdate}git%{shortcommit}
Release:        %autorelease
Summary:        Interactive all-in-one TUI for chmod, chown, and chgrp

License:        GPL-3.0-only AND MIT
URL:            https://github.com/autkuc/chtui
Source0:        %{url}/archive/%{commit}/%{name}-%{shortcommit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  git-core
BuildRequires:  ninja-build

%description
chtui is an interactive terminal user interface for modifying file permissions,
ownership, and group membership (chmod, chown, and chgrp) in one place.

%prep
%autosetup -n %{name}-%{commit}

%build
%cmake -GNinja \
    -DBUILD_SHARED_LIBS:BOOL=OFF
%cmake_build

%install
install -Dpm 0755 %{_vpath_builddir}/chtui %{buildroot}%{_bindir}/chtui

%files
%license LICENSE
%doc README.md
%{_bindir}/chtui

%changelog
%autochangelog
