Name:               poppler-data
Version:            0.4.11
Release:            1%{?dist}
Summary:            Encoding files for use with poppler
Summary(ru):        Файлы кодировок для использования с poppler

License:            (GPL-2.0-only OR GPL-3.0-only) AND BSD-3-Clause
URL:                https://poppler.freedesktop.org/
Source0:            https://poppler.freedesktop.org/poppler-data-%{version}.tar.gz

Packager:           NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:             NiceSOFT
Distribution:       NiceOS.Core
BugURL:             https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:          noarch

BuildRequires:       git
BuildRequires:       make

%description
This package consists of encoding files for use with poppler. The encoding
files are optional and poppler will automatically read them if they are present.

When installed, the encoding files enable poppler to correctly render CJK and
Cyrillic characters.

%description -l ru
Пакет содержит файлы кодировок для использования с poppler. Эти файлы являются
опциональными: poppler автоматически использует их при наличии в системе.

После установки файлы кодировок позволяют poppler корректно отображать CJK и
кириллические символы.

%package devel
Summary:            Devel files for %{name}
Summary(ru):        Файлы для разработки для %{name}
Requires:           %{name} = %{version}-%{release}
BuildRequires:       pkgconfig

%description devel
This subpackage currently contains only the pkg-config file. It can be used by
the pkg-config utility to build software that expects poppler-data metadata.

%description -l ru devel
Подпакет в текущем виде содержит только файл pkg-config. Он используется
утилитой pkg-config при сборке программ, которым нужны метаданные poppler-data.

%prep
%autosetup -S git

%build
# RU: В этом пакете нет компиляции — упаковывается только содержимое.
# EN: No compilation needed — content-only package.

%install
%make_install prefix=%{_prefix}

%files
%license COPYING COPYING.adobe COPYING.gpl2
%{_datadir}/poppler/

%files devel
%{_datadir}/pkgconfig/poppler-data.pc

%changelog
* Wed Jan 21 2026 NiceOS Team <niceos@ncsgp.ru> - 0.4.11-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
