Name:           uv
Version:        0.14.0
Release:        %autorelease
Summary:        An extremely fast Python package and project manager, written in Rust

License:        Apache-2.0 OR MIT
URL:            https://github.com/astral-sh/uv
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  pkgconf-pkg-config
BuildRequires:  rust

%description
uv is an extremely fast Python package and project manager, written in Rust.
It can replace pip, pip-tools, pipx, poetry, pyenv, twine, virtualenv, and
more, with a single tool.

%prep
%autosetup -n %{name}-%{version} -p1

%build
export CARGO_PROFILE_RELEASE_BUILD_OVERRIDE_OPT_LEVEL=3
export CARGO_PROFILE_RELEASE_DEBUG=2
cargo build --release --locked --bin uv --bin uvx

%install
install -D -p -m 0755 target/release/uv %{buildroot}%{_bindir}/uv
install -D -p -m 0755 target/release/uvx %{buildroot}%{_bindir}/uvx

install -d %{buildroot}%{_datadir}/bash-completion/completions
%{buildroot}%{_bindir}/uv generate-shell-completion bash > %{buildroot}%{_datadir}/bash-completion/completions/uv || :
%{buildroot}%{_bindir}/uvx --generate-shell-completion bash > %{buildroot}%{_datadir}/bash-completion/completions/uvx || :

install -d %{buildroot}%{_datadir}/fish/vendor_completions.d
%{buildroot}%{_bindir}/uv generate-shell-completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/uv.fish || :
%{buildroot}%{_bindir}/uvx --generate-shell-completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/uvx.fish || :

install -d %{buildroot}%{_datadir}/zsh/site-functions
%{buildroot}%{_bindir}/uv generate-shell-completion zsh > %{buildroot}%{_datadir}/zsh/site-functions/_uv || :
%{buildroot}%{_bindir}/uvx --generate-shell-completion zsh > %{buildroot}%{_datadir}/zsh/site-functions/_uvx || :

%check
%{buildroot}%{_bindir}/uv --version
%{buildroot}%{_bindir}/uvx --version

%files
%license LICENSE-APACHE LICENSE-MIT
%doc README.md
%{_bindir}/uv
%{_bindir}/uvx
%{_datadir}/bash-completion/completions/uv
%{_datadir}/bash-completion/completions/uvx
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/uv.fish
%{_datadir}/fish/vendor_completions.d/uvx.fish
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_uv
%{_datadir}/zsh/site-functions/_uvx

%changelog
%autochangelog
