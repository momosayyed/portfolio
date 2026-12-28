"""CV publics du site (FR + EN) : même mise en page que le kit, sans téléphone, adresse ni chiffres internes L'Oréal."""
import pathlib
PRE = r"""\documentclass{article}
\usepackage[papersize={595.5bp,842.25bp},margin=0bp]{geometry}
\usepackage{fontspec}\usepackage{xcolor}\usepackage{tikz}\usepackage[hidelinks]{hyperref}
\hypersetup{pdftitle={@@TITLE@@},pdfauthor={Mohammad Alsayyed Ahmad}}
\setmainfont{Carlito}[Ligatures={TeX,CommonOff}]
\newfontfamily\titlefont{Caladea}[Ligatures={TeX,CommonOff}]
\hyphenpenalty=10000 \exhyphenpenalty=10000 \frenchspacing \emergencystretch=30bp
\definecolor{rulestart}{RGB}{0,0,0}\definecolor{ruleend}{RGB}{51,49,203}
\pagestyle{empty}\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}\setlength{\lineskip}{0pt}\setlength{\lineskiplimit}{-\maxdimen}
\newcommand{\fs}[1]{\fontsize{#1bp}{0pt}\selectfont}\AtBeginDocument{\fs{10}}
\newcommand{\Lm}{28}\newcommand{\Rm}{567.5}\newcommand{\Bx}{45}
\newcommand{\hmargins}[2]{\leftskip=#1bp\relax\rightskip=\dimexpr\paperwidth-#2bp\relax}
\newcommand{\gap}[1]{\par\vspace{#1bp}}\newcommand{\cvlead}{12.75}
\newcommand{\cvsection}[2]{\gap{#1}{\hmargins{0}{595.5}\noindent\tikz[overlay]\shade[left color=rulestart,right color=ruleend](\Lm bp,-3.2bp) rectangle (\Rm bp,-3.95bp);\hspace*{\Lm bp}{\fs{15.5}\titlefont\bfseries\addfontfeature{LetterSpace=1.5}#2}\par}}
\newcommand{\row}[3]{\gap{#1}{\hmargins{\Lm}{\Rm}\noindent#2\hfill#3\par}}
\newcommand{\entry}[5]{\row{#1}{{\fs{12.2}\titlefont\bfseries #2}}{{\fs{10.3}\bfseries #3}}\row{12.6}{{\fs{10.3}\titlefont\itshape #4}}{{\fs{10.3}\itshape #5}}}
\newcommand{\para}[2]{\par\vspace{\dimexpr#1bp-\cvlead bp\relax}{\fontsize{10bp}{\cvlead bp}\selectfont\hmargins{\Lm}{\Rm}\noindent#2\par}}
\newcommand{\dotbullet}{\tikz[baseline=-2.65bp]\fill (0,0) circle (1.15bp);}
\newcommand{\cvbullet}[2]{\par\vspace{\dimexpr#1bp-\cvlead bp\relax}{\fontsize{10bp}{\cvlead bp}\selectfont\hmargins{\Bx}{\Rm}\noindent\llap{\makebox[9bp][l]{\dotbullet}}#2\par}}
\newcommand{\cvlabel}[1]{{\fs{11}\bfseries #1}}
\begin{document}
\hbox{}
\gap{38}\makebox[595.5bp][c]{\fs{22.2}\titlefont\bfseries\addfontfeature{LetterSpace=2.5}Mohammad ALSAYYED AHMAD}
\gap{16.5}\makebox[595.5bp][c]{\href{mailto:mohammad.alsayyedahmad@gmail.com}{\underline{mohammad.alsayyedahmad@gmail.com}} \ | \ \href{https://www.linkedin.com/in/mohammad-alsayyed-ahmad-2934b0221}{\underline{LinkedIn}} \ | \ Paris, France}
"""
def b(s):  # **gras**
    out = s.split("**")
    return "".join(r"\textbf{%s}" % x if i % 2 else x for i, x in enumerate(out)).replace("%", r"\%").replace("&", r"\&").replace("€", "€")
def build(c):
    o = [PRE.replace("@@TITLE@@", c["title"])]
    o.append(r"\gap{18.5}\makebox[595.5bp][c]{\bfseries\itshape %s}" % b(c["tag"]))
    o.append(r"\cvsection{36}{%s}\para{18.5}{%s}" % (c["s"][0], b(c["profile"])))
    o.append(r"\cvsection{27}{%s}" % c["s"][1])
    o.append(r"\entry{18.5}{Télécom Saint-Étienne}{2023 – 2026}{%s}{Saint-Étienne, France}\para{17.5}{%s}" % (b(c["deg"]), b(c["course"])))
    o.append(r"\cvsection{27}{%s}" % b(c["s"][2]))
    for i, (org, d, role, pl, bl) in enumerate(c["jobs"]):
        o.append(r"\entry{%s}{%s}{%s}{%s}{%s}" % (21 if not i else 20.5, b(org), d, b(role), pl))
        o += [r"\cvbullet{%s}{%s}" % (15.6 if not j else 17.2, b(x)) for j, x in enumerate(bl)]
    o.append(r"\cvsection{27}{%s}\row{19}{\cvlabel{%s} %s}{}\row{16}{\cvlabel{%s}}{}" % (b(c["s"][3]), c["lang"][0], c["lang"][1], c["tech"]))
    o += [r"\cvbullet{14.8}{\textit{%s}%s %s}" % (b(k), c["colon"], b(v)) for k, v in c["skills"]]
    return "\n".join(o) + "\n\\end{document}\n"
FR = dict(title="CV Mohammad Alsayyed Ahmad", tag="Chef de projet & ingénieur data – du cadrage au pipeline, jusqu’au dashboard", colon="~:",
 s=["PROFIL","FORMATION","EXPÉRIENCES PROFESSIONNELLES & ASSOCIATIVES","COMPÉTENCES & LANGUES"],
 profile="Ingénieur data formé chez **L’Oréal** et **Orange**, capable de mener un projet de la roadmap jusqu’au code. Chez L’Oréal, pilotage Agile d’une équipe de **12 ingénieurs** et applications développées sur **GCP** pour les métiers~; chez **Orange**, pipelines **Airflow** et dashboards **Looker** utilisés par les équipes métier. Trilingue **français, arabe, anglais**.",
 deg="Master of Science en informatique & ingénierie des réseaux (Big Data), GPA 3.8/4.0",
 course="**Enseignements**~: Machine Learning & Data Mining, Bases de données, Algorithmique avancée, Calcul stochastique, Gestion de projet",
 jobs=[("L’Oréal","Septembre 2025 – Septembre 2026","Chef de projet data / Product Lead en alternance – Digital & Marketing","Paris, France",[
  "**Pilotage Agile**~: animation des cérémonies Agile (sprint planning, daily, revues, rétrospectives) d’une équipe de **12**~ingénieurs offshore, sur **4+** initiatives menées en parallèle sur la plateforme data du groupe.",
  "**Roadmap & backlog**~: construction des roadmaps, recueil des besoins métier, rédaction des user stories et critères d’acceptation, priorisation du backlog par valeur et faisabilité, estimation et suivi d’avancement.",
  "**Développement sur GCP**~: conception et développement d’applications pour les métiers (**BigQuery**, **Firestore**, **TypeScript**), dont un référentiel de **800+** définitions de KPI adopté par la division Digital & Marketing.",
  "**Ingestion & gouvernance**~: spécification de l’ingestion des données social media de **100+** comptes de marques et concurrents~; gouvernance des accès aux données."]),
 ("Orange","Mai 2024 – Juillet 2024","Stagiaire Data Engineer – Département IA & Big Data","Amman, Jordanie",[
  "**Pipelines de données**~: conception de pipelines **Airflow** sur **GCP** qui extraient les données d’usage mobile des abonnés, les transforment en **SQL** et les chargent dans **BigQuery**~; **-40%** de traitement manuel.",
  "**Analyse du churn**~: requêtes **SQL** sur **BigQuery** pour identifier les abonnés à fort risque de churn, à l’origine de campagnes personnalisées qui ont augmenté l’adoption du service de **15%**.",
  "**Dashboards & qualité**~: tableaux de bord **Looker** utilisés par les équipes métier pour cibler leurs campagnes, et tests de qualité sous **BigQuery** pour garantir l’exactitude des chiffres."]),
 ("Fédération des associations de Télécom Saint-Étienne","Avril 2023 – Avril 2024","Président","Saint-Étienne, France",["**Direction** d’une équipe de **20** membres fédérant les associations étudiantes, avec un budget annuel de **40~k€**."]),
 ("Actemium Lyon","Avril 2022 – Juillet 2022","Stagiaire Data Analyst – Département Data Analytics & BI","Saint-Étienne, France",[
  "**ETL & données de référence**~: vues ETL **SQL** qui extraient, nettoient et consolident les données de référence d’un client pharmaceutique depuis plusieurs sources (**1M+** lignes).",
  "**Migration BI**~: tableaux de bord **QlikSense** de plusieurs départements migrés vers **Power BI** et rapports reconstruits."])],
 lang=("LANGUES~:","Français (langue maternelle), Arabe (langue maternelle), Anglais (courant), Espagnol (intermédiaire)"), tech="COMPÉTENCES TECHNIQUES~:",
 skills=[("Data engineering","pipelines ETL / ELT, orchestration **Airflow**, **SQL** (BigQuery, T-SQL), **Python**, tests de qualité des données"),("Cloud & développement","**Google Cloud Platform** (BigQuery, Firestore), TypeScript, Java, Git, Docker"),("BI & data visualisation","**Power BI** (DAX), **Looker**, Tableau, QlikSense, Excel"),("Machine Learning","réseaux de neurones sur graphes (**GAT**, **PyTorch Geometric**), **Isolation Forest**, détection d’anomalies (projet d’école)"),("Gestion de projet","Agile/Scrum, roadmap, user stories, critères d’acceptation, priorisation de backlog, estimation")])
EN = dict(title="CV Mohammad Alsayyed Ahmad", tag="Data Project Manager & Engineer – from scoping to pipeline, all the way to the dashboard", colon=":",
 s=["PROFILE","EDUCATION","PROFESSIONAL & EXTRACURRICULAR EXPERIENCE","SKILLS & LANGUAGES"],
 profile="Data engineer trained at **L’Oréal** and **Orange**, able to take a project from roadmap to code. At L’Oréal, Agile delivery lead for a team of **12 engineers** and applications built on **GCP** for business teams; at **Orange**, **Airflow** pipelines and **Looker** dashboards used by business teams. Trilingual in **French, Arabic and English**.",
 deg="Master of Science in Computer Science & Networks Engineering (Big Data), GPA 3.8/4.0",
 course="**Coursework**: Machine Learning & Data Mining, Databases, Advanced Algorithms, Stochastic Calculus, Project Management",
 jobs=[("L’Oréal","September 2025 – September 2026","Data Project Manager / Product Lead apprentice – Digital & Marketing","Paris, France",[
  "**Agile delivery**: ran the Agile ceremonies (sprint planning, daily stand-ups, reviews, retrospectives) for a team of **12**~offshore engineers, across **4+** concurrent initiatives on the group’s data platform.",
  "**Roadmap & backlog**: built the roadmaps, gathered business needs, wrote user stories and acceptance criteria, prioritized the backlog by value and feasibility, estimated work and tracked progress.",
  "**Development on GCP**: designed and built applications for business teams (**BigQuery**, **Firestore**, **TypeScript**), including a repository of **800+** KPI definitions adopted by the Digital & Marketing division.",
  "**Ingestion & governance**: specified social media data ingestion for **100+** brand and competitor accounts; worked on data access governance."]),
 ("Orange","May 2024 – July 2024","Data Engineer Intern – AI & Big Data Department","Amman, Jordan",[
  "**Data pipelines**: designed **Airflow** pipelines on **GCP** that extract subscribers’ mobile usage data, transform it in **SQL** and load it into **BigQuery**; manual processing cut by **40%**.",
  "**Churn analysis**: **SQL** queries on **BigQuery** to identify high-churn-risk subscribers, feeding personalized campaigns that raised service adoption by **15%**.",
  "**Dashboards & quality**: **Looker** dashboards used by business teams to target their campaigns, and data quality tests in **BigQuery** to keep the figures accurate."]),
 ("Student Union of Télécom Saint-Étienne","April 2023 – April 2024","President","Saint-Étienne, France",["**Led** a team of **20** members coordinating the student associations, with an annual budget of **€40k**."]),
 ("Actemium Lyon","April 2022 – July 2022","Data Analyst Intern – Data Analytics & BI Department","Saint-Étienne, France",[
  "**ETL & master data**: **SQL** ETL views that extract, clean and consolidate a pharmaceutical client’s master data from multiple sources (**1M+** rows).",
  "**BI migration**: migrated several departments’ **QlikSense** dashboards to **Power BI** and rebuilt their reports."])],
 lang=("LANGUAGES:","French (native), Arabic (native), English (fluent), Spanish (intermediate)"), tech="TECHNICAL SKILLS:",
 skills=[("Data engineering","ETL / ELT pipelines, **Airflow** orchestration, **SQL** (BigQuery, T-SQL), **Python**, data quality testing"),("Cloud & development","**Google Cloud Platform** (BigQuery, Firestore), TypeScript, Java, Git, Docker"),("BI & data visualization","**Power BI** (DAX), **Looker**, Tableau, QlikSense, Excel"),("Machine Learning","graph neural networks (**GAT**, **PyTorch Geometric**), **Isolation Forest**, anomaly detection (school project)"),("Project management","Agile/Scrum, roadmaps, user stories, acceptance criteria, backlog prioritization, estimation")])
B = pathlib.Path(__file__).parent / "build"; B.mkdir(exist_ok=True)
for l, c in (("FR", FR), ("EN", EN)):
    (B / f"CV-Mohammad-Alsayyed-Ahmad-{l}.tex").write_text(build(c), encoding="utf-8")
