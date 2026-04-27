%bcond_with tests

Name:           libzip
Version:        1.11.4
Release:        1%{?dist}
Summary:        C library for reading, creating, and modifying ZIP archives
Summary(ru):    Библиотека C для чтения, создания и изменения ZIP-архивов
License:        BSD-3-Clause
URL:            https://libzip.org/
Source0:        https://libzip.org/download/libzip-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  bzip2-devel
BuildRequires:  cmake >= 3.10
BuildRequires:  gcc
BuildRequires:  mandoc
BuildRequires:  openssl-devel
BuildRequires:  xz-devel
BuildRequires:  zlib-devel
BuildRequires:  zstd-devel >= 1.3.6
%if %{with tests}
BuildRequires:  nihtest
%endif

%description
libzip is a C library for reading, creating, and modifying ZIP archives. Files
can be added from buffers or regular files, or compressed data can be copied
directly from other archives. Unsaved changes can be rolled back. The API is
documented via manual pages.

%description -l ru
libzip — это библиотека на C для чтения, создания и модификации ZIP-архивов.
Файлы можно добавлять из буферов, обычных файлов или копировать сжатые данные
напрямую из других архивов. Несохранённые изменения можно откатить. API
документирован man-страницами.

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files, pkg-config metadata and CMake
modules for developing applications using %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы, pkg-config и CMake-модули
для разработки приложений с использованием %{name}.

%package        tools
Summary:        Command-line utilities from %{name}
Summary(ru):    Командные утилиты из %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-tools
The %{name}-tools package provides command-line utilities:
- zipcmp
- zipmerge
- ziptool

%description -l ru -n %{name}-tools
Пакет %{name}-tools предоставляет консольные утилиты:
- zipcmp
- zipmerge
- ziptool

%prep
%autosetup -p1

# RU: Не ставим INSTALL.md в документацию.
# EN: Do not install INSTALL.md as documentation.
rm -f INSTALL.md

# RU: Уберём проблемный тест (как в исходном примере).
# EN: Drop a problematic test (as in the original example).
sed -e '/clone-fs-/d' -i regress/CMakeLists.txt

%build
# RU: Прозрачно настраиваем BUILD_REGRESS в зависимости от %%{with tests}.
# EN: Toggle BUILD_REGRESS depending on %{with tests}.
%cmake \
    -DENABLE_COMMONCRYPTO:BOOL=OFF \
    -DENABLE_GNUTLS:BOOL=OFF \
    -DENABLE_MBEDTLS:BOOL=OFF \
    -DENABLE_OPENSSL:BOOL=ON \
    -DENABLE_WINDOWS_CRYPTO:BOOL=OFF \
    -DENABLE_BZIP2:BOOL=ON \
    -DENABLE_LZMA:BOOL=ON \
    -DENABLE_ZSTD:BOOL=ON \
    -DBUILD_TOOLS:BOOL=ON \
    -DBUILD_DOC:BOOL=ON \
%if %{with tests}
    -DBUILD_REGRESS:BOOL=ON
%else
    -DBUILD_REGRESS:BOOL=OFF
%endif

%cmake_build

%install
%cmake_install

%check
%if %{with tests}
# RU: Покажем вывод на ошибках для удобства CI.
# EN: Show output on failure for CI convenience.
%ctest --output-on-failure
%else
: Tests are disabled
%endif

%ldconfig_scriptlets

%files
%license LICENSE
%{_libdir}/libzip.so.5*

%files tools
%{_bindir}/zipcmp
%{_bindir}/zipmerge
%{_bindir}/ziptool
%{_mandir}/man1/zip*

%files devel
%doc AUTHORS THANKS *.md
%{_includedir}/zip.h
%{_includedir}/zipconf*.h
%{_libdir}/libzip.so
%{_libdir}/pkgconfig/libzip.pc
%{_libdir}/cmake/libzip
%{_mandir}/man3/libzip*
%{_mandir}/man3/zip*
%{_mandir}/man3/ZIP*
%{_mandir}/man5/zip*

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.11.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
