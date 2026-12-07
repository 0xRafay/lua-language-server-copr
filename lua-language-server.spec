%global debug_package %{nil}
%global _missing_build_ids_terminate_build 0
Name:           lua-language-server
Version:        3.19.2
Release:        %autorelease
Summary:        A language server that offers Lua language support - programmed in Lua

License:        MIT License        
URL:            https://github.com/LuaLS/lua-language-server
Source0:        https://github.com/LuaLS/lua-language-server/releases/download/%{version}/lua-language-server-%{version}-linux-x64.tar.gz

BuildRequires: libstdc++-static

%description
The Lua language server provides various language features for Lua
to make development easier and faster. With nearly a million installs in
Visual Studio Code, it is the most popular extension for Lua language support.

%prep
%autosetup -c


%build

%install
mkdir -p %{buildroot}%{_libexecdir}/%{name}
cp -a locale meta script main.lua bin debugger.lua %{buildroot}%{_libexecdir}/%{name}/

# uhh, dunno if this is needed, cuz /usr/bin is gonna be there
mkdir -p %{buildroot}%{_bindir}/

# wrapper script that lua-language-server wiki suggests i use

cat << 'EOF' > %{buildroot}%{_bindir}/%{name}
#!/bin/sh

CACHE=${XDG_CACHE_HOME:-$HOME/.cache}/lua-language-server

exec %{_libexecdir}/%{name}/bin/%{name} \
    --logpath="${CACHE}/log" \
    --metapath="${CACHE}/meta" \
    "$@"

EOF

chmod +x %{buildroot}%{_bindir}/%{name}

%check


%files
%{_bindir}/%{name}
%{_libexecdir}/%{name}/
%license LICENSE


%changelog
%autochangelog

