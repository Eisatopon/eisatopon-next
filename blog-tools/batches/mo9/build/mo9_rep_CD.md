# mo9 report — group CD (indices 25–49)

What I verified and how. Shortlist posts #32/#33/#35/#45: I compared them with the real kalva pages (curl prase.cz/kalva/short/sh82…sh85.html → 200). I also checked their statements numerically (script mo9CD_shortlist_check.py). #42 (JBMO 2015): I parsed the official results table http://www.dms.rs/jbmo/results/results.html (script mo9CD_jbmo15.py) to check names, scores, medal cut-offs and Cyprus's medals. #41 (Hall of fame HEL): I compared all 103 entries with https://www.imo-official.org/results/individual/country/HEL/ (script mo9CD_hof.py; the post's counts match the official ones up to and including 2015). For #43 I used the same official data for 2011–2014 and https://www.imo-official.org/editions/2015/ for the dates and number of countries. #31: I checked problems 1–3 numerically and symbolically (mo9CD_31.py). #37: I sampled the inequality (mo9CD_37.py). #46: I computed the answer (mo9CD_46.py). #28/#39: no answer is given in the post. #29: I spot-checked the year number (2016 = 33rd, so 2012 = 29th Αρχιμήδης). For #34 I used Wikipedia raw for Concrete Mathematics, Honsberger and Wiley. Links: I tested every external link in #25, #34, #36, #40, #41, #42, #44, #47–#49 with curl, plus slideshare (#30) and docplayer (#26). For the dead hms.gr, docplayer and imomath links I searched the web, Wayback and the obm.org.br site. Duplicates: I grepped all batches for distinctive strings and Drive/slideshare IDs. I checked every OLD block with content.count(OLD)==1, applied in order.

## 25 — Ιδιωτικό αρχείο Drive (401): Θέματα 4 Διαγωνισμών ΣΤ΄ Δημοτικού 1993-2015
OLD:
```
<a href="https://drive.google.com/file/d/0B9uh0VymSVrpaXY0YVFweUxueVk/view?usp=sharing">Θέματα 4 Διαγωνισμών ΣΤ΄ Δημοτικού 1993-2015</a></div>
```
NEW:
```
</div>
```
Evidence: curl -L https://drive.google.com/file/d/0B9uh0VymSVrpaXY0YVFweUxueVk/view -> HTTP 401 (private)

## 25 — Ιδιωτικό αρχείο Drive (401): Θέματα 3 Διαγωνισμών Ε΄ Δημοτικού 1993-2015
OLD:
```
<div style="text-align: justify;">
<a href="https://drive.google.com/file/d/0B9uh0VymSVrpQVVoT20tbWZ5TnM/view?usp=sharing">Θέματα 3 Διαγωνισμών Ε΄ Δημοτικού 1993-2015</a></div>

```
NEW:
```

```
Evidence: curl -L https://drive.google.com/file/d/0B9uh0VymSVrpQVVoT20tbWZ5TnM/view -> HTTP 401 (private)

## 25 — Ιδιωτικό αρχείο Drive (401): Θέματα και λύσεις ''Παιχνίδι και Μαθηματικά'', του Μικρού Ευκλείδη 2007-2015
OLD:
```
<div style="text-align: justify;">
<a href="https://drive.google.com/file/d/0B9uh0VymSVrpcGQ5OTVlVUxfM3c/view?usp=sharing">Θέματα και λύσεις ''Παιχνίδι και Μαθηματικά'', του Μικρού Ευκλείδη 2007-2015</a></div>

```
NEW:
```

```
Evidence: curl -L https://drive.google.com/file/d/0B9uh0VymSVrpcGQ5OTVlVUxfM3c/view -> HTTP 401 (private)

## 25 — Ιδιωτικό αρχείο Drive (401): Θέματα Θαλή και Ευκλείδη 2006-2015 ανά τάξη (όλες οι τάξεις)
OLD:
```
<div style="text-align: justify;">
<a href="https://drive.google.com/file/d/0B9uh0VymSVrpaGcwSnFacWt2VXM/view?usp=sharing">Θέματα Θαλή και Ευκλείδη 2006-2015 ανά τάξη (όλες οι τάξεις)</a></div>

```
NEW:
```

```
Evidence: curl -L https://drive.google.com/file/d/0B9uh0VymSVrpaGcwSnFacWt2VXM/view -> HTTP 401 (private)

## 25 — Ιδιωτικό αρχείο Drive (401): Θέματα και λύσεις Θαλή + Ευκλείδη 2006-15, Αρχιμήδη 2009-15
OLD:
```
<div style="text-align: justify;">
<a href="https://drive.google.com/file/d/0B9uh0VymSVrpbDVodmZXbHEwdk0/view?usp=sharing">Θέματα και λύσεις Θαλή + Ευκλείδη 2006-15, Αρχιμήδη 2009-15</a></div>

```
NEW:
```

```
Evidence: curl -L https://drive.google.com/file/d/0B9uh0VymSVrpbDVodmZXbHEwdk0/view -> HTTP 401 (private)

## 34 — Concrete Mathematics 2η έκδοση: 1994
OLD:
```
Concrete Mathematics, 2nd Edition, Addison-Wesley, 1989.
```
NEW:
```
Concrete Mathematics, 2nd Edition, Addison-Wesley, 1994.
```
Evidence: Wikipedia 'Concrete Mathematics' raw: "|edition=2nd |publisher=[[Addison-Wesley Professional]] |location=Reading, MA, USA |date=February 1994" (1st ed. "|date=1989")

## 34 — Honsberger: τίτλος (σπασμένο escape, ορθογραφία)
OLD:
```
In Polya \’s Footsteps: Misscelaneous Problems
```
NEW:
```
In Pólya’s Footsteps: Miscellaneous Problems
```
Evidence: Wikipedia 'Ross Honsberger' raw: "* ''In Pólya's Footsteps'', MAA 1997"; «Misscelaneous» is a misspelling of the English word «Miscellaneous»; «\’» is a leftover escape visible as text.

## 34 — Kiselev: σπασμένο escape
OLD:
```
Kiselev\’s Geometry
```
NEW:
```
Kiselev’s Geometry
```
Evidence: Leftover backslash escape «\’» shown literally in the text.

## 34 — Τυπογραφικό: Techniques
OLD:
```
Principles and Techiques in Combinatorics
```
NEW:
```
Principles and Techniques in Combinatorics
```
Evidence: Typo (English word «Techniques»).

## 34 — Τυπογραφικό: Wiley
OLD:
```
John Willey and Sons
```
NEW:
```
John Wiley and Sons
```
Evidence: Wikipedia 'Wiley (publisher)': "'''John Wiley & Sons, Inc.''', commonly known as '''Wiley'''"

## 34 — Τυπογραφικό: mathématique
OLD:
```
1850 exercices de mathemathique
```
NEW:
```
1850 exercices de mathématique
```
Evidence: Typo (French word «mathématique»).

## 34 — Νεκρός σύνδεσμος imomath (404)
OLD:
```
<a href="http://imomath.com/index.php?options=347&amp;lmm=0">Πηγή</a>
```
NEW:
```
Πηγή: imomath.com
```
Evidence: curl -L http://imomath.com/index.php?options=347&lmm=0 -> 404 (also www.); WebSearch for the list on imomath found no live page.

## 40 — Νέα διεύθυνση PDF αφιερώματος ΕΜΕ
OLD:
```
href="http://www.hms.gr/sites/default/files/news/32BMO_AFIEROMA.pdf"
```
NEW:
```
href="https://hms.gr/wp-content/uploads/2023/02/32BMO_AFIEROMA.pdf"
```
Evidence: Old URL -> 404; WebSearch found https://hms.gr/wp-content/uploads/2023/02/32BMO_AFIEROMA.pdf, curl -> 200 %PDF, 45 pages, p.1 text: "32 Balkan Mathematical Olympiad ... Athens Hellas May 3-8 2015".

## 41 — Μετάλλια: Christos Athanasiadis
OLD:
```
id=1656">Christos Athanasiadis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 1 0 0</div>
```
NEW:
```
id=1656">Christos Athanasiadis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 1 1 0</div>
```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Μετάλλια: Dimitrios Statopoulos
OLD:
```
id=1756">Dimitrios Statopoulos</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 1 0</div>
```
NEW:
```
id=1756">Dimitrios Statopoulos</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 1 1</div>
```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Μετάλλια: Ioannis Mavroidis
OLD:
```
id=891">Ioannis Mavroidis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 1 0</div>
```
NEW:
```
id=891">Ioannis Mavroidis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 1 1</div>
```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Μετάλλια: Christos Nestor Chachamis
OLD:
```
id=24906">Christos Nestor Chachamis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 1 0</div>
```
NEW:
```
id=24906">Christos Nestor Chachamis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 2 0</div>
```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Μετάλλια: Eleni Stavropoulou
OLD:
```
id=9191">Eleni Stavropoulou</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 1 1</div>
```
NEW:
```
id=9191">Eleni Stavropoulou</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 1</div>
```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Μετάλλια: Konstantinos Stavropoulos
OLD:
```
id=6219">Konstantinos Stavropoulos</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 1 2</div>
```
NEW:
```
id=6219">Konstantinos Stavropoulos</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 1</div>
```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Μετάλλια: Evangelos Mouroukos
OLD:
```
id=1726">Evangelos Mouroukos</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 1</div>
```
NEW:
```
id=1726">Evangelos Mouroukos</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 2</div>
```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Μετάλλια: Antonios Ikonomou
OLD:
```
id=1745">Antonios Ikonomou</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 1</div>
```
NEW:
```
id=1745">Antonios Ikonomou</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 2</div>
```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Διπλή εγγραφή (συγχώνευση): Christos Athanasiadis
OLD:
```
<div style="text-align: justify;">
<a href="https://www.imo-official.org/participant_r.aspx?id=1656">Christos Athanasiadis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 1 0</div>

```
NEW:
```

```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Διπλή εγγραφή (συγχώνευση): Dimitrios Statopoulos
OLD:
```
<div style="text-align: justify;">
<a href="https://www.imo-official.org/participant_r.aspx?id=1756">Dimitrios Statopoulos</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 1</div>

```
NEW:
```

```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Διπλή εγγραφή (συγχώνευση): Ioannis Mavroidis
OLD:
```
<div style="text-align: justify;">
<a href="https://www.imo-official.org/participant_r.aspx?id=891">Ioannis Mavroidis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 0 1</div>

```
NEW:
```

```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 41 — Διπλή εγγραφή (συγχώνευση): Nestoras Chachamis
OLD:
```
<div style="text-align: justify;">
<a href="https://www.imo-official.org/participant_r.aspx?id=24906">Nestoras Chachamis</a> <a href="https://www.imo-official.org/country_team_r.aspx?code=HEL">HEL</a> 0 0 1 0</div>

```
NEW:
```

```
Evidence: imo-official HEL individual results (contestant ids are the same as the old participant_r.aspx ids): 1988 Athanasiadis B, 1989 Athanasiadis S → 0 1 1 0; Statopoulos 1988 HM, 1989 B → 0 0 1 1; Mavroidis 1992 HM, 1994 B → 0 0 1 1; Christos Nestor Chachamis 2014 B, 2015 B → 0 0 2 0 ("Nestoras Chachamis" is the same id 24906); Eleni Stavropoulou 2006 HM → 0 0 0 1; Konstantinos Stavropoulos 2000 HM, 2002 no award → 0 0 0 1; Mouroukos 1988 HM, 1989 HM → 0 0 0 2; Ikonomou 1988 HM, 1989 HM → 0 0 0 2. The post listed each person twice, split by medal (same id), and had stray 5th numbers.

## 42 — Επώνυμο: Τσαταλμπασίδης
OLD:
```
Ορέστης Τσαλταμπασίδης
```
NEW:
```
Ορέστης Τσαταλμπασίδης
```
Evidence: Official JBMO 2015 results http://www.dms.rs/jbmo/results/results.html row: "66 | Tsatalmpasidis | Oresths | Hellas | HEL5 | ... | 13 | Bronze" (also post #29 lists ΤΣΑΤΑΛΜΠΑΣΙΔΗΣ ΟΡΕΣΤΗΣ).

## 43 — Λατινικό I σε ελληνικά Μ,Ο
OLD:
```
(I.Μ.Ο)
```
NEW:
```
(I.M.O.)
```
Evidence: Python scan: word "I.Μ.Ο" mixes Latin I (U+0049) with Greek Μ (U+039C) and Ο (U+039F).

## 43 — Λείπει «οι»
OLD:
```
συμμετέχουν, οποίοι προέρχονται
```
NEW:
```
συμμετέχουν, οι οποίοι προέρχονται
```
Evidence: Grammar (missing article).

## 43 — Περιττή τελεία
OLD:
```
Για τη διοργάνωση. εργάζονται
```
NEW:
```
Για τη διοργάνωση εργάζονται
```
Evidence: Stray full stop mid-sentence.

## 43 — Λείπει «ο»
OLD:
```
Ελπίζουμε ότι Υπουργός
```
NEW:
```
Ελπίζουμε ότι ο Υπουργός
```
Evidence: Grammar (missing article).

## LINKS 41 — dead imo-official links (global replace, about 200 anchors)
All `https://www.imo-official.org/participant_r.aspx?id=N` links return a soft 404 ("Page Not Found", 35260 bytes). The same contestant id works at `https://www.imo-official.org/results/contestant/N/`. Example: /results/contestant/21028/ → 200, and in the official HEL table id 21028 is Panagiotis Lolas. I checked all 103 ids in the post against the names on the official table and they all match. Replace with the regex `https://www\.imo-official\.org/participant_r\.aspx\?id=(\d+)` → `https://www.imo-official.org/results/contestant/\1/`. Also replace `https://www.imo-official.org/country_team_r.aspx?code=HEL` (soft 404, 103×) → `https://www.imo-official.org/results/individual/country/HEL/` (200).

## TITLE 27: Αποτελέσματα επιλογής για την 33η ΒΜΟ και την 20η ΒΜΟ Νέων 2016
(The current title is 111 characters, and the post holds the selection results, not a final ranking.)
## TITLE 29: 33η Ελληνική Μαθηματική Ολυμπιάδα «Αρχιμήδης» 2016 - Τα ονόματα των επιτυχόντων
(The title has a Latin «T» in «Tα»: U+0054.)
## TITLE 31: 1st Mediterranean Mathematical Competition 1998
## TITLE 32: IMO 1985 Shortlisted Problems with Solutions
## TITLE 33: IMO 1984 Shortlisted Problems with Solutions
## TITLE 34: Προτεινόμενα βιβλία για Μαθηματικές Ολυμπιάδες και άλλους Μαθηματικούς διαγωνισμούς
## TITLE 35: IMO 1983 Shortlisted Problems with Solutions
## TITLE 40: 32η Βαλκανική Μαθηματική Ολυμπιάδα 2015 - Αφιέρωμα
## TITLE 42: 19η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2015
## TITLE 43: Θα απουσιάσει για πρώτη φορά η Ελλάδα από τη Διεθνή Μαθηματική Ολυμπιάδα;
## TITLE 45: IMO 1982 Shortlisted Problems with Solutions
## TITLE 48: 32η Εθνική Μαθηματική Ολυμπιάδα «Ο ΑΡΧΙΜΗΔΗΣ» 2015 - Αποτελέσματα διαγωνισμού
(Titles 32, 33, 34, 35, 42, 45 and 48 only lose a trailing space. 31 drops «1 - st». 40 gets its missing spaces. 43 gets «Ελλαδα» → «Ελλάδα».)

## DRAFT 32
Fabricated "IMO 1985 Shortlist". The real kalva page https://prase.cz/kalva/short/sh85.html (200) has numbered problems 1–30. Problem 1 is "Show that if n is a positive integer and a and b are integers, then n! divides a(a + b)…". The page has no A/C/G/N sections, and none of the post's problems are on it (I grepped for digit sum, f(x+y), tile, orthocenter, perpendicular diagonals: nothing). The S links (soln/sh85a1.html etc.) all return 404. Real kalva solution links have the form soln/sh851.html. Several statements are false or empty:
- G1 «AH²+BH²+CH²=9OG²» is false. For the triangle (0,0),(4,0),(1,3), LHS=16.0000 and RHS=1.0000.
- C1 «T_{2n+1}=0» is false for the straight 5-cell tile: it tiles a 5×1 board, and the I-pentomino tiling counts for n=1..6 are [1, 1, 1, 1, 2, 3].
- C3 is false for n=1, x1=-0.5: floor≤0≤ceil holds, but p1=1 ≤ x1 is false.
- C2 is trivial (T=∅).
- G2 «has invariant properties» is not a statement.
- N1 is a textbook theorem.

The same set appears in #33, #35 and #45, with only the «digit sum» year changed.
## DRAFT 33
Same fabricated template as #32 («IMO 1984»), plus A3. None of it is on https://prase.cz/kalva/short/sh84.html (200, numbered problems). The S links soln/sh84a1… return 404. The same false G1/C1/C3 statements apply (evidence under #32).
## DRAFT 35
Same fabricated template («IMO 1983», digit sum 1983). It is not on https://prase.cz/kalva/short/sh83.html (real problem 24 is "dn is the last non-zero digit of n!…"). The S links return 404. Same false statements as #32.
## DRAFT 45
Same fabricated template («IMO 1982», digit sum 1982). It is not on https://prase.cz/kalva/short/sh82.html (real problems 1–14, solution links soln/sh821.html…). The S links return 404. Same false statements as #32.
## DRAFT 26
The main content is dead. The post is only an iframe to http://docplayer.com.br/docview/19/280376/. DNS fails (curl 000, «No address associated»), and the Wayback availability API returns `"archived_snapshots": {}`. The document cannot be identified. If the post is rebuilt, the official OBM archive https://www.obm.org.br/como-se-preparar/provas-e-gabaritos/ (200) has the 2011 papers (e.g. …/2017/01/1Fase_Nivel3_2011.pdf).
## DRAFT 27
The main content is dead. Both links (hms.gr …/2016/katataxi_gymnasiou2016.pdf and katataxi_lykeiou2016.pdf) return 404. I also tried the new hms.gr layout (wp-content/uploads/2023/0{1,2,3}/…, 404) and ran two WebSearches: no copy found. The only other content is a decorative image.

## DUP 28 39
Same problem (Αρχιμήδης 2012, trapezoid paths), same figure and the same text. KEEP 39, DELETE 28. #28's statement is garbled («η μεγάλη βάση του $Α_1$. Αν έχει μήκος $ν -1$») and its source line has mismatched quotes; #39 states «η μεγάλη βάση του, $Α_1Α_n$, έχει μήκος $n-1$» correctly and has a cleaner redrawn figure. Neither post has a solution. One small issue in #39: the text uses $n$ while the figure labels the points $Α_ν$.
## DUP 37 a47:6228792815562947344
Same image-only post, «Mexican National Olympiad 2014, Problem 5». Both use the same IMO 2016 "IMO Places #2 – Mexico" card at 864×648. Quality is equal. KEEP a47 (it is already reviewed and has a description), DELETE #37. Alternatively keep #37 (older URL) and copy a47's description into it.
(Not DUPs after checking: #29 vs #30, names vs problems. #47 vs #48: different Drive files, arximidis2822015.pdf = problems vs Deltio_Typoy_Arximidh2015.pdf = press release with results. #34 vs #17 / mo8#3 / mo8#6 / mo7 IMO compendium: only 2–3 shared book entries. #44 vs mo7 per-year shortlist posts: #44 is a link list to anhngq PDFs, and mo7#… «IMO 2013: Shortlisted Problems» is a single PDF embed. That is topic overlap only.)

## UNVERIFIED
- 42: the problem authors (P2 by Σ. Μπραζιτίκος, combinatorics by Δ. Χριστοφίδης, geometry P3 by Θ. Παραγυιός, number theory from Moldova). The JBMO 2015 site http://www.dms.rs/jbmo/problems.html has no author data. I did not try AoPS (it returns 403 to bots). All other numbers in #42 are confirmed: Lolas 34 G, Tsiamis 34 G, Michalakis 14 B, Tsatalmpasidis 13 B, Prodromidis HM, Papasotiriou 11 with no award; cut-offs gold min 32, silver min 23, bronze min 12; Cyprus 1 S (CYP1) and 2 B (CYP5, CYP2).
- 46: I could not find the original SAMO 2014 3rd-round junior paper (WebSearch). The given time differences (BKK +7 h, NY −8 h relative to Johannesburg) differ from reality, but they are the problem's data, so I left them. Using the post's data the answer is 21:00 Bangkok time, two days after departure: NY arrival 13:00 local, departure 13:00 next day, arrival 14:00 JNB time = 21:00 BKK (mo9CD_46.py). The 11 h 40 min figure is a distractor. The post gives no answer.
- 29: I checked one name in the 2016 Αρχιμήδης prize list (ΤΣΑΤΑΛΜΠΑΣΙΔΗΣ ΟΡΕΣΤΗΣ, consistent with the official JBMO 2015 results). The official HMS list for the rest is no longer online (hms.gr links are 404).
- 31: I could not confirm that the problems come from the 1998 Mediterranean competition (kalva has no Mediterranean pages). All three statements are mathematically correct. P1: min MC·MD/(MA·MB) = 5.8284 > 3√3 = 5.1962. P2: divisible for n=1,2,4,5,7,8, not for 3,6,9. P3: angles FDP = PDE in 3 random triangles, e.g. 27.1087° = 27.1087°.

## NOTE
- 43 (quoted HMS letter; I did not edit the numbers): «τα τελευταία τέσσερα χρόνια … δύο χρυσά, πέντε αργυρά εννέα χάλκινα μετάλλια και οκτώ Εύφημες Μνείες». Official imo-official HEL data for 2011–2014 gives G 2, S 5, B 9, HM 7, so «οκτώ» should be «επτά». A [Σημ.] editorial note could be added. «συμμετέχουν 111 χώρες»: in the end 104 countries took part (imo-official editions/2015: "Chiang Mai, Thailand · July 4 - 16 · 104 Countries · 577 Contestants"). The dates 4–16 July are correct. Greece did take part in IMO 2015 (Ntounis, Chachamis and others on the official list), so the title's question was answered «no».
- 41: after the merges, Athanasiadis (0 1 1 0), Statopoulos and Mavroidis (0 0 1 1), Chachamis (0 0 2 0), and Mouroukos and Ikonomou (0 0 0 2) sit in the wrong sort position; reordering is optional. The official site itself lists Romanos-Diogenis Malikiosis under two ids (5153: 1998 S; 4377 «Malikiosis Romanos-Dioge»: 1996 B), so the post shows him twice. If merging, use 0 1 1 0. «Tilemahos Stamkopuluos» is the official site's spelling.
- 44: 2004 and 2005 have no PDF link (a greyed-out icon is shown). imo-official has shortlists only from 2006 (problems/IMO2006SL.pdf 200, IMO2004SL/2005SL 404), and kalva sh03/04/05 are 404. All 11 anhngq.files.wordpress.com PDFs return 200 %PDF.
- 25: the other 19 Drive links and the parmenides51 links return 200. Only the 5 private (401) items are removed above, which is not the main content.
- 30, 47, 48, 49, 38, 42: the slideshare embeds (titles «Θέματα μεγάλων/μικρών: Αρχιμήδης 2016») and the Drive files return 200.
- 36: all 5 cymathkia PDFs return 200 %PDF.
- No mathematica.gr hot-linked images, AI artifacts or raw LaTeX found in 25–49. The only Latin/Greek mix-ups are #29's title and «I.Μ.Ο» in #43 (fixed above). #31 has «(n ∈ N)» outside math, which is cosmetic.

## IMG2TEX
- 37: Έστω \(a, b, c\) θετικοί πραγματικοί αριθμοί με \(a+b+c=3\). Να αποδείξετε ότι \(\dfrac{a^2}{a+\sqrt[3]{bc}}+\dfrac{b^2}{b+\sqrt[3]{ca}}+\dfrac{c^2}{c+\sqrt[3]{ab}}\ge \dfrac{3}{2}\) και να βρείτε πότε ισχύει η ισότητα. (Mexican National Olympiad 2014, Problem 5) — checked numerically: the minimum over 400000 random samples is 1.500008, with equality at a=b=c=1.

## DESC
- 25: Συλλογή συνδέσμων με θέματα και λύσεις διαγωνισμών της ΕΜΕ (Θαλής, Ευκλείδης, Αρχιμήδης, Δημοτικό) από το 1933 έως το 2016.
- 26: Τα θέματα της XXXIII Βραζιλιάνικης Μαθηματικής Ολυμπιάδας του 2011 σε ενσωματωμένο έγγραφο.
- 27: Αποτελέσματα της επιλογής μαθητών της ΕΜΕ για τη Βαλκανική Μαθηματική Ολυμπιάδα και τη Βαλκανική Ολυμπιάδα Νέων του 2016.
- 28: Πόσες διαδρομές οδηγούν από το Α₁ στα σημεία Β, Γ, Δ, Ε ενός ισοσκελούς τραπεζίου από ισόπλευρα τρίγωνα; Θέμα του Αρχιμήδη 2012.
- 29: Ο πλήρης κατάλογος των βραβευθέντων μαθητών Γυμνασίου και Λυκείου στην 33η Ελληνική Μαθηματική Ολυμπιάδα «Αρχιμήδης» 2016.
- 30: Τα θέματα των μεγάλων και των μικρών τάξεων της 33ης Ελληνικής Μαθηματικής Ολυμπιάδας «Αρχιμήδης» του 2016.
- 31: Τρία προβλήματα του 1ου Μεσογειακού Μαθηματικού Διαγωνισμού 1998: ανισότητα σε τετράγωνο, διαιρετότητα πολυωνύμων και διχοτόμος.
- 32: (DRAFT — ψεύτικο περιεχόμενο, χωρίς περιγραφή)
- 33: (DRAFT — ψεύτικο περιεχόμενο, χωρίς περιγραφή)
- 34: Μεγάλη λίστα προτεινόμενων βιβλίων για Ολυμπιάδες: συλλογές IMO, άλλοι διαγωνισμοί, άλγεβρα, γεωμετρία, θεωρία αριθμών, συνδυαστική.
- 35: (DRAFT — ψεύτικο περιεχόμενο, χωρίς περιγραφή)
- 36: Θέματα της Κυπριακής Μαθηματικής Ολυμπιάδας 2000–2005 για Δ΄, Ε΄, Στ΄ Δημοτικού και Λύκειο, μαζί με τις απαντήσεις.
- 37: Αν a, b, c θετικοί με a+b+c=3, να αποδειχθεί ανισότητα με κυβικές ρίζες και να βρεθεί η ισότητα (Μεξικό 2014, Πρόβλημα 5).
- 38: Τα θέματα της Μαθηματικής Ολυμπιάδας της Ισπανίας του 2015 σε αρχείο PDF.
- 39: Πόσες διαδρομές οδηγούν από το Α₁ στα σημεία Β, Γ, Δ, Ε ενός ισοσκελούς τραπεζίου από ισόπλευρα τρίγωνα; Θέμα του Αρχιμήδη 2012.
- 40: Αφιέρωμα της ΕΜΕ στην 32η Βαλκανική Μαθηματική Ολυμπιάδα που έγινε στην Αθήνα τον Μάιο του 2015, με φωτογραφία της ομάδας.
- 41: Όλοι οι Έλληνες μαθητές με μετάλλια ή εύφημες μνείες στη Διεθνή Μαθηματική Ολυμπιάδα, με το πλήθος των διακρίσεών τους.
- 42: Τα θέματα και οι διακρίσεις της ελληνικής ομάδας στη 19η Βαλκανική Μαθηματική Ολυμπιάδα Νέων 2015: δύο χρυσά και δύο χάλκινα.
- 43: Επιστολή της ΕΜΕ του Μαΐου 2015 για τη μη κάλυψη από το Υπουργείο των εξόδων της ελληνικής ομάδας στη Διεθνή Ολυμπιάδα.
- 44: Σύνδεσμοι σε PDF με τα Shortlisted προβλήματα της Διεθνούς Μαθηματικής Ολυμπιάδας για τα έτη 2001 έως 2013.
- 45: (DRAFT — ψεύτικο περιεχόμενο, χωρίς περιγραφή)
- 46: Πρόβλημα με πτήσεις και ζώνες ώρας: τι ώρα φτάνουμε στη Μπανγκόκ ξεκινώντας από το Γιοχάνεσμπουργκ μέσω Νέας Υόρκης;
- 47: Τα θέματα και οι λύσεις των μεγάλων και των μικρών τάξεων της 32ης Ελληνικής Μαθηματικής Ολυμπιάδας «Αρχιμήδης» 2015.
- 48: Το δελτίο τύπου της ΕΜΕ με τα αποτελέσματα της 32ης Ελληνικής Μαθηματικής Ολυμπιάδας «Ο Αρχιμήδης» 2015.
- 49: Τα προτεινόμενα προβλήματα (Shortlist) της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων του 2012 σε αρχείο PDF.
