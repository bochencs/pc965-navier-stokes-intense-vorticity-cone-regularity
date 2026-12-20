"""Build PC965 by running python3 typeset.py with pdfLaTeX available."""
from pathlib import Path
import re,subprocess,shutil
base=Path(__file__).resolve().parent
src=(base/'CONE.md').read_text()
tex=[r"""\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage[a4paper,textwidth=164mm,top=23mm,bottom=22mm]{geometry}
\usepackage{amsmath,amssymb,lmodern,microtype,xcolor}
\definecolor{navy}{RGB}{20,52,74}
\definecolor{sea}{RGB}{14,94,106}
\usepackage[colorlinks=true,urlcolor=sea,linkcolor=sea,pdftitle={Regularity from small angles between intense vorticity lines}]{hyperref}
\allowdisplaybreaks[2]
\setlength{\parindent}{1.15em}
\setlength{\parskip}{1.1pt plus 0.7pt}
\setlength{\emergencystretch}{2.0em}
\setlength{\headheight}{14pt}
\raggedbottom\widowpenalty=10000\clubpenalty=10000
\pagestyle{myheadings}
\begin{document}
\setlength{\abovedisplayskip}{7pt}\setlength{\belowdisplayskip}{7pt}
\markboth{}{\footnotesize\textcolor{navy}{PC-965 \quad / \quad Intense vorticity}}
\thispagestyle{plain}
\noindent{\small\sffamily\color{sea}PC-965 \quad / \quad FLUID DYNAMICS \quad / \quad 20 DECEMBER 2026}
\par\medskip
\noindent{\LARGE\bfseries\color{navy}Regularity from small angles\\between intense vorticity lines\par}
\par\medskip\noindent"""]
for line in src.splitlines()[2:]:
    if line.startswith('## 7.'): tex.append(r'\clearpage')
    if line.startswith('## References'): tex.append(r'\medskip')
    if line.startswith('### '):
        line=r'\subsection*{\color{navy}'+line[4:]+'}'
    elif line.startswith('## '):
        line=r'\phantomsection\pdfbookmark[1]{'+line[3:]+'}{s'+line[3]+r'}\section*{\color{navy}'+line[3:]+'}'
    line=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda match:r'\href{'+match[2]+'}{'+match[1]+'}',line)
    line=re.sub(r'\*\*([^*]+)\*\*',lambda match:r'\textbf{'+match[1]+'}',line)
    for key in ('all','entire','fixed smooth','any','single','fixed'):
        line=line.replace('*'+key+'*',r'\emph{'+key+'}')
    if line.startswith('['): line=r'\noindent '+line
    tex.append(line.strip())
tex.append(r'\end{document}')
temp=base/'tmp'/'pdfs'; out=base/'output'/'pdf'
temp.mkdir(parents=True,exist_ok=True);out.mkdir(parents=True,exist_ok=True)
(temp/'PC965.tex').write_text('\n'.join(tex))
for i in range(2):
    with (temp/'run.log').open('w') as f: subprocess.run(['pdflatex','-halt-on-error','-interaction=nonstopmode','PC965.tex'],stdout=f,check=True,cwd=temp)
shutil.copyfile(temp/'PC965.pdf',out/'PC965.pdf')
