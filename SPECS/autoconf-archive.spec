%global debug_package %{nil}

Name:           autoconf-archive
Version:        2024.10.16
Release:        1%{?dist}
Summary:        Archive of additional Autoconf macros
Summary(ru):    Архив дополнительных макросов для Autoconf
License:        GPL-2.0-or-later WITH Autoconf-exception-macro AND GPL-3.0-or-later AND GPL-3.0-or-later WITH Autoconf-exception-generic-3.0 AND GPL-3.0-or-later WITH Autoconf-exception-macro AND GFDL-1.3-or-later AND LGPL-3.0-or-later WITH Autoconf-exception-macro AND LGPL-2.1-or-later AND BSD-2-Clause AND BSD-3-Clause AND FSFAP AND FSFAP-no-warranty-disclaimer AND FSFULLR
URL:            http://www.gnu.org/software/autoconf-archive
Source0:        http://ftp.gnu.org/gnu/%{name}/%{name}-%{version}.tar.xz
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       autoconf

%description
Autoconf Archive is a collection of additional macros for Autoconf that extend its functionality and help automate configure-time checks for libraries, features, and system components.

%description -l ru
Autoconf Archive — коллекция дополнительных макросов для Autoconf, расширяющая его возможности и упрощающая автоматизацию проверок библиотек, функций и системных компонентов на этапе configure.

%prep
%autosetup -p1

%build
%configure
%make_build

%install
%make_install INSTALL="install -p"

rm -rf %{buildroot}%{_infodir}
# RU: Документация и лицензии upstream устанавливаются в отдельные каталоги; здесь каталог документации удаляется по исходному spec.
# EN: Upstream docs/licenses are installed into separate directories; the documentation directory is removed here as in the original spec.
rm -rf %{buildroot}%{_docdir}/%{name}

%files
%license COPYING COPYING.EXCEPTION
%{_datadir}/aclocal/*.m4

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 2024.10.16-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
