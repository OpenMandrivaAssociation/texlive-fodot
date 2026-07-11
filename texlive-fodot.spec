%global tl_name fodot
%global tl_revision 76255

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.0.1
Release:	%{tl_revision}.1
Summary:	Helpful commands to work with the FODOT
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/fodot
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/fodot.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/fodot.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides helpful commands to work with the fodot language
in LaTeX including syntax highlighting in listings. The fodot language
itself is not introduced. Instead, please refer to the official
documentation: Official documentation of fodot: https://fo-
dot.readthedocs.io/en/latest/FO-dot.html Technical implementation of
fodot: https://docs.idp-z3.be/en/stable/introduction.html Reasoning
engine IDP-Z3 (using fodot): https://idp-z3.be/.

