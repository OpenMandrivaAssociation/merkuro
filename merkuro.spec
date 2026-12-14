#define git 20240218
%define gitbranch release/24.02
%define gitbranchd %(echo %{gitbranch} |sed -e "s,/,-,g")
%define stable %([ "`echo %{version} |cut -d. -f3`" -ge 80 ] && echo -n un; echo -n stable)

Name: merkuro
Version: 26.12.0
Release: %{?git:0.%{git}.}1
%if 0%{?git:1}
Source0:	https://invent.kde.org/pim/merkuro/-/archive/%{gitbranch}/merkuro-%{gitbranchd}.tar.bz2#/merkuro-%{git}.tar.bz2
%else
Source0:        https://download.kde.org/%{stable}/release-service/%{version}/src/merkuro-%{version}.tar.xz
%endif
# 26.12 lists org.kde.mailtransport as a QML dependency. That module is not
# part of kmailtransport 26.12.0. Merkuro calls MailTransport from C++.
Patch0: merkuro-no-mailtransport-qml.patch
# AddressBookMenu.qml imports org.kde.merkuro, which exists only in the Flatpak
# launcher. MailBoxListPage.qml imports org.kde.raven, but MailBoxList lives in
# org.kde.merkuro.mail. Neither module is packaged.
Summary: Calendar application to sync with external services (Nextcloud, GMail, ...)
URL: https://invent.kde.org/pim/merkuro
License: GPL
Group: User Interface/Desktops
BuildRequires: cmake(ECM)
BuildRequires: cmake(Qt6)
BuildRequires: cmake(Qt6Core)
BuildRequires: cmake(Qt6DBus)
BuildRequires: cmake(Qt6Gui)
BuildRequires: cmake(Qt6Location)
BuildRequires: cmake(Qt6Svg)
BuildRequires: cmake(Qt6Qml)
BuildRequires: cmake(Qt6QmlModels)
BuildRequires: cmake(Qt6Quick)
BuildRequires: cmake(Qt6QuickControls2)
BuildRequires: cmake(Qt6QuickTest)
BuildRequires: cmake(Qt6Widgets)
BuildRequires: cmake(Qt6Network)
BuildRequires: cmake(Qt6Test)
BuildRequires: cmake(KF6CalendarCore)
BuildRequires: cmake(KF6ConfigWidgets)
BuildRequires: cmake(KF6Contacts)
BuildRequires: cmake(KF6CoreAddons)
BuildRequires: cmake(KF6DBusAddons)
BuildRequires: cmake(KF6I18n)
BuildRequires: cmake(KF6IconThemes)
BuildRequires: cmake(KF6ItemModels)
BuildRequires: cmake(KF6Kirigami2)
BuildRequires: cmake(KF6Notifications)
BuildRequires: cmake(KF6Holidays)
BuildRequires: cmake(Plasma) >= 6.0.0
BuildRequires: cmake(PlasmaQuick)
BuildRequires: cmake(KF6KIO)
BuildRequires: cmake(KF6QQC2DesktopStyle)
BuildRequires: cmake(KF6WindowSystem)
BuildRequires: cmake(KF6XmlGui)
BuildRequires: cmake(KF6KirigamiAddons)
BuildRequires: cmake(KPim6AkonadiSearch)
BuildRequires: cmake(Freetype)
BuildRequires: cmake(Fontconfig)
BuildRequires: cmake(KPim6MailCommon)
BuildRequires: cmake(KPim6IdentityManagementCore)
BuildRequires: cmake(KPim6AkonadiCalendar)
BuildRequires: cmake(KPim6MailTransport)
BuildRequires: cmake(Gpgmepp)
BuildRequires: cmake(KF6TextTemplate)
BuildRequires: cmake(KPim6MimeTreeParserCore)
BuildRequires:	cmake(KPim6MessageCore)
BuildRequires:	cmake(KPim6MessageList)
BuildRequires:	cmake(KPim6MessageComposer)
BuildRequires: cmake(KF6Crash)
BuildRequires: cmake(KF6Purpose)
BuildRequires: cmake(KF6Mime)
BuildRequires: cmake(KPim6Akonadi)
BuildRequires: cmake(KPim6AkonadiContactCore)
BuildRequires: cmake(KPim6AkonadiMime)
BuildRequires: cmake(KPim6Libkleo)
BuildRequires: cmake(KPim6Libkdepim)
BuildRequires: cmake(KPim6Mbox)
BuildRequires: cmake(KPim6PimCommonAkonadi)
BuildRequires: cmake(Qt6QmlTools)

%rename plasma6-merkuro

BuildSystem:	cmake
BuildOption:	-DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON

%description
A calendar application using Akonadi to sync with external services
(Nextcloud, GMail, ...)

%files -f %{name}.lang
%{_bindir}/merkuro-calendar
%{_bindir}/merkuro-contact
%{_bindir}/merkuro-mail
%{_datadir}/applications/org.kde.merkuro.calendar.desktop
%{_datadir}/applications/org.kde.merkuro.contact.desktop
%{_datadir}/applications/org.kde.merkuro.mail.desktop
%{_datadir}/icons/hicolor/*/*/*
%{_datadir}/metainfo/*
%{_datadir}/qlogging-categories6/merkuro.categories
%{_datadir}/qlogging-categories6/merkuro.contact.categories
%{_datadir}/knotifications6/merkuro.mail.notifyrc
%{_datadir}/config.kcfg/merkuro-calendar.kcfg
%{_datadir}/config.kcfg/merkuro-contact.kcfg
%{_datadir}/config.kcfg/merkuro-mail.kcfg
%{_libdir}/libMerkuroComponents.so*
%{_libdir}/libmerkuro_contact.so*
%{_qtdir}/qml/org/kde/merkuro
%{_datadir}/applications/org.kde.merkuro.desktop
%{_qtdir}/plugins/plasma/applets/org.kde.merkuro.contact.applet.so
