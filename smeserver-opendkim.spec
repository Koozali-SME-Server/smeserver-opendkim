%define name smeserver-opendkim
%define version 1.0
%define release 1
Summary: SME Server integration for OpenDKIM with Postfix
Name: %{name}
Version: %{version}
Release: %{release}%{?dist}
Source: %{name}-%{version}.tar.gz
License: GNU GPL version 2
Group: SMEserver/addon
BuildRoot: %{_tmppath}/%{name}-buildroot
Prefix: %{_prefix}
BuildArchitectures: noarch
BuildRequires: smeserver-devtools
Requires: smeserver-release >= 11.0
Requires: opendkim
Requires: postfix
AutoReqProv: no


%description
Integrates OpenDKIM into SME Server to sign outgoing Postfix messages
reusing existing qpsmtpd DKIM keys and selectors.

%changelog
* Thu Dec 17 2026 Jean-Philippe Pialasse <jpp@koozali.org> 1.0-1.sme
- first SME11 release [SME: 13924]

%prep

%setup -q

%build
perl createlinks

%install
rm -rf $RPM_BUILD_ROOT
(cd root   ; find . -depth -print | cpio -dump $RPM_BUILD_ROOT)
rm -f %{name}-%{version}-filelist
/sbin/e-smith/genfilelist $RPM_BUILD_ROOT \
  --file /sbin/e-smith/systemd/opendkim-init 'attr(755,root,root)' \
> %{name}-%{version}-filelist
#echo "%doc COPYING"  >> %{name}-%{version}-filelist
#--dir <dir> 'attr(755,user,grp)' \
#--file <file> 'attr(755,root,root)' \

%clean
cd ..
rm -rf %{name}-%{version}

%pre

%preun

%post
/usr/sbin/usermod -aG qpsmtpd opendkim >/dev/null 2>&1 || :

%postun
#uninstall
%files -f %{name}-%{version}-filelist
%defattr(-,root,root)
