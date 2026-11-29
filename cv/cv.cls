% cv.cls - layout and macros for the CV. Content lives in main.tex, sections/ and entries/.
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{cv}[2026/11/10 CV class]
% Colour scheme options: [burgundy] (default), [blue], [teal], [green], [slate]
\def\cv@accent{7A1F2B}
\DeclareOption{blue}{\def\cv@accent{1D4F91}}
\DeclareOption{teal}{\def\cv@accent{0F5E63}}
\DeclareOption{burgundy}{\def\cv@accent{7A1F2B}}
\DeclareOption{green}{\def\cv@accent{1F5C3A}}
\DeclareOption{slate}{\def\cv@accent{34495E}}
% [noicons] replaces the contact icons in the header with thin separator bars
\newif\ifcv@icons\cv@iconstrue
\DeclareOption{noicons}{\cv@iconsfalse}
\ProcessOptions\relax
\LoadClass[10pt,a4paper]{article}

\RequirePackage[T1]{fontenc}
\RequirePackage[utf8]{inputenc}
\RequirePackage{XCharter}
\RequirePackage[a4paper,hmargin=1.5cm,top=1.2cm,bottom=1.2cm]{geometry}
\RequirePackage{xcolor}
\RequirePackage{etoolbox}
\RequirePackage{tabularx}
\RequirePackage{titlesec}
\RequirePackage{enumitem}
\RequirePackage{fontawesome5}
\RequirePackage{microtype}
\RequirePackage{accsupp}  % clean copy-paste and parser text for letterspaced titles and icons
\RequirePackage[hidelinks]{hyperref}

% ---------- Style knobs ----------
\definecolor{accent}{HTML}{\cv@accent}  % name, section titles, dates, links, bullets
\definecolor{body}{HTML}{111111}    % main text
\definecolor{muted}{HTML}{4A4A4A}   % dates, locations, tech stacks
\definecolor{rule}{HTML}{\cv@accent}    % section rules
\newlength{\cventrysep}\setlength{\cventrysep}{4.5pt}
\newlength{\cvsectionsep}\setlength{\cvsectionsep}{8pt}

\renewcommand{\normalsize}{\fontsize{9.1}{11.3}\selectfont}
\renewcommand{\small}{\fontsize{8.4}{10.4}\selectfont}
\normalsize
\color{body}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\raggedbottom
\emergencystretch=1em

% ---------- Header ----------
% Name in spaced small capitals, contact details as plain text between thin bars.
\newcommand{\cvname}[1]{\def\@cvname{#1}}
% PDF metadata, taken from \cvname so it follows every CV built with this class.
\AtBeginDocument{\hypersetup{pdfauthor={\@cvname}, pdftitle={\@cvname\ -- CV}}}
\newcommand{\cvtagline}[1]{\def\@cvtagline{#1}}
\def\@cvtagline{}
\def\@cvcontacts{}
\newcommand{\cvsep}{\hspace{0.6em}\textcolor{rule}{\rule[-0.15ex]{0.4pt}{1.6ex}}\hspace{0.6em}}
% \cvcontact{icon}{text}{url}  (the icon is hidden with the [noicons] option)
\newcommand{\cv@icon}[1]{\ifcv@icons\BeginAccSupp{method=escape,ActualText={}}\textcolor{accent}{\footnotesize #1}\EndAccSupp{}\hspace{0.45em}\fi}
\newcommand{\cvcontact}[3]{%
  \ifdefempty{\@cvcontacts}{}{\ifcv@icons\appto\@cvcontacts{\hspace{1.3em}}\else\appto\@cvcontacts{\cvsep}\fi}%
  \ifstrempty{#3}%
    {\appto\@cvcontacts{\mbox{\cv@icon{#1}#2}}}%
    {\appto\@cvcontacts{\mbox{\cv@icon{#1}\href{#3}{#2}}}}%
}
\newcommand{\makecvheader}{%
  \begin{center}
    {\fontsize{23}{27}\selectfont\color{accent}\textls[90]{\scshape\@cvname}\par}
    \ifdefempty{\@cvtagline}{}{\vspace{4pt}{\itshape\color{muted}\@cvtagline\par}}
    \vspace{6pt}
    {\small\@cvcontacts\par}
  \end{center}
  \vspace{-3pt}
}

% ---------- Sections ----------
% Spaced small capitals over a hairline rule. The rule is part of the title
% box so the two can never be separated by a page break.
\newcommand{\cvsectiontitle}[1]{\BeginAccSupp{method=escape,ActualText={#1}}\textls[110]{\scshape\MakeLowercase{#1}}\EndAccSupp{}\\[-0.85ex]{\color{rule}\rule{\linewidth}{0.6pt}}}
\titleformat{\section}{\fontsize{11}{13}\selectfont\color{accent}}{}{0pt}{\cvsectiontitle}
\titlespacing*{\section}{0pt}{\cvsectionsep}{2.5pt}
\@secpenalty=0
\RequirePackage{needspace}
\pretocmd{\section}{\Needspace{5\baselineskip}}{}{}

% ---------- Entries ----------
% \cventry{Title}{Organisation}{Location}{Dates}
\newcommand{\cventry}[4]{%
  \par\addvspace{\cventrysep}%
  \begin{tabularx}{\linewidth}{@{}X@{\hspace{1em}}r@{}}
    \textbf{#1}%
    \ifstrempty{#2}{}{, #2}%
    \ifstrempty{#3}{}{\textcolor{muted}{\itshape, #3}}
    & \textcolor{accent}{\small #4}
  \end{tabularx}\par\nopagebreak
}

% \cvproject{Name}{Tech stack}{Link text}{Link URL}{Date}
\newcommand{\cvproject}[5]{%
  \par\addvspace{\cventrysep}%
  \begin{tabularx}{\linewidth}{@{}X@{\hspace{1em}}r@{}}
    \textbf{#1}%
    \ifstrempty{#2}{}{\textcolor{muted}{\small\itshape\enspace #2}}
    & \textcolor{accent}{\small
        \ifstrempty{#3}{}{\href{#4}{\BeginAccSupp{method=escape,ActualText={}}{\footnotesize\faIcon{github}}\EndAccSupp{}\ #3}\ifstrempty{#5}{}{, }}#5}
  \end{tabularx}\par\nopagebreak
}

% \cvline{Text}{Dates} - a compact one-line entry (used for older jobs)
\newcommand{\cvline}[2]{%
  \par\addvspace{1.5pt}%
  \begin{tabularx}{\linewidth}{@{}X@{\hspace{1em}}r@{}}
    #1 & \textcolor{accent}{\small #2}
  \end{tabularx}\par
}

% Bullet list under an entry
\newlist{cvitems}{itemize}{1}
\setlist[cvitems]{label={\textcolor{accent}{\raisebox{0.25ex}{\scriptsize\textbullet}}},
  leftmargin=1.2em, labelsep=0.5em, topsep=1.5pt, itemsep=0.6pt, parsep=0pt, partopsep=0pt}

% Skills table
\newenvironment{cvskills}{\par\addvspace{2pt}\tabularx{\linewidth}{@{}>{\bfseries\color{accent}}l@{\hspace{1.4em}}X@{}}}{\endtabularx\par}
\newcommand{\cvskill}[2]{#1 & #2 \\[1pt]}

\newcommand{\tech}[1]{\textcolor{muted}{\small\itshape #1}}
