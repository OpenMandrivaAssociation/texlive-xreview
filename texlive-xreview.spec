%global tl_name xreview
%global tl_revision 78753

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.0
Release:	%{tl_revision}.1
Summary:	Reviewing LaTeX documents made easy(er)
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/xreview
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xreview.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xreview.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a simple way to review LaTeX documents. It allows
to highlight and/or hide changes to a document, and to add comments to
the text. This will help you to keep track of the changes you make to a
document, and to easily spot the changes made by others, while always
having the option of compiling a clean version of the document. This
package also offers a way to include comments in the text, which can be
toggled on and off. This is useful for adding notes to the text, or for
leaving comments to other authors.

