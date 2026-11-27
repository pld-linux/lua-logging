%undefine	_debugsource_packages
# TODO
# - noarch pkg?
Summary:	LuaLogging provides a simple API to use logging features in Lua
Summary(hu.UTF-8):	LuaLogging egy egyszerű API-t biztosít naplózó funkciókhoz Lua-ban
Summary(pl.UTF-8):	Łatwa w użyciu biblioteka LUA do generowania logów
Name:		lua-logging
Version:	1.8.2
Release:	1
License:	MIT
Group:		Development/Languages
Source0:	https://github.com/lunarmodules/lualogging/archive/v%{version}/lualogging-%{version}.tar.gz
# Source0-md5:	95b77dcfde60f1e5a8b91194524bc863
URL:		https://github.com/lunarmodules/lualogging
BuildRequires:	lua51-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
LuaLogging provides a simple API to use logging features in Lua.

%description -l hu.UTF-8
LuaLogging egy egyszerű API-t biztosít naplózó funkciókhoz Lua-ban.

%description -l pl.UTF-8
LuaLogging to biblioteka w jeżyku Lua dostarczająca łatwe
w użyciu API do generowania logów.

%prep
%setup -q -n lualogging-%{version}

%build

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/lua/5.1
%{__make} install \
    PREFIX=$RPM_BUILD_ROOT%{_prefix}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md COPYRIGHT docs/*
# XXX parent dir deps from where?
%dir %{_datadir}/lua/5.1/logging
%{_datadir}/lua/5.1/logging/*.lua
%{_datadir}/lua/5.1/logging.lua
