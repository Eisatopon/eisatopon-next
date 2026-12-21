# mo14 CD report (indices 17–34)

Verified: every post 17–32 (IMO 1959–1974 series) against imo-official.org, fetched with curl (UA eisatopon-image-research/1.0): editions/<Y>/ (host city, dates, number of countries/contestants, medal counts and cut-offs, honourable mentions), results/team/year/<Y>/ (rank, points, P1–P6, G/S/B of every country), results/individual/year/<Y>/ (top scores) and, for 1972, results/team/year/1972/country/ROU|POL/ (individual sums). A python script (mo14CD_cmp.py) compared every row of every HTML table cell by cell with the official rows; all remaining rows match after the fixes below. «Νέες συμμετοχές» were checked by computing, from the team pages 1959–1974, the countries appearing for the first time each year: all claims correct (1963 YUG, 1964 MNG, 1965 FIN, 1967 FRA/ITA/SWE/UK, 1969 BEL/NLD, 1971 CUB, 1974 USA/VNM; «- -» years correct). No post claims Greek participation (no «Ελλάδ» in 17–32). Title ordinals 17–32 all correct (1959=1η … 1969=11η … 1974=16η; 1970=12η has no post in the series). The max-score sums (e.g. 5+6+8+6+7+8=40) were checked against the perfect papers in the individual results (all agree except 1960, see UNVERIFIED). #33 checked against Wikipedia raw «Ciprian_Manolescu» and imo-official ROU team pages 1995–1997 (42 = 7·6 each year, rank 1, G). #34: the PDF link was downloaded (200, 53-page scan) and its cover read: «Romanian Mathematical Society – Theta Foundation – Romanian Mathematical Competitions RMC 2006». All images (17–27, 29, 33, 34) are logos/covers, no data inside images. Links: en.wikipedia.org/wiki/Columbia_University 200, blngcc.wordpress.com/…/rmc2006.pdf 200, en.wikipedia.org/wiki/Stanford_University 200. Each OLD below is verified content.count(OLD)==1, and all OLDs of a post were applied sequentially to the content (unique at each step) and the resulting tables re-compared with imo-official. Some OLDs are long because Word-HTML table cells carry identical markup; they are the shortest unique spans found programmatically. Not verifiable from any source found: the names of the «Πρόεδρος Συμβουλίου Αρχηγών» (imo-official edition pages do not list them) — left as is.

## 17 — Αυστρία 1974, Π5
OLD:
```
22<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div class="MsoNoSpacing"><span style="font-family: 'Segoe UI', sans-serif;">21
```
NEW:
```
42<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div class="MsoNoSpacing"><span style="font-family: 'Segoe UI', sans-serif;">21
```
Evidence: imo-official results/team/year/1974/: «Austria AUT | 6 | 212 | 37 | 30 | 38 | 44 | 42 | 21»; 37+30+38+44+42+21=212 (with 22 the row sums to 192).

## 18 — Όρια μεταλλίων 1973
OLD:
```
5 Χρυσά μετάλλια , με βαθμολογία&nbsp; ≥ 40
```
NEW:
```
5 Χρυσά μετάλλια , με βαθμολογία&nbsp; ≥ 35
```
Evidence: imo-official editions/1973/: «5 Gold ≥35 pts 15 Silver ≥27 pts 48 Bronze ≥17 pts 0 Hon. Mentions».

## 18 — Όρια μεταλλίων 1973 (χάλκινο)
OLD:
```
48 Χάλκινα μετάλλια , με βαθμολογία ≥ 19
```
NEW:
```
48 Χάλκινα μετάλλια , με βαθμολογία ≥ 17
```
Evidence: imo-official editions/1973/: «48 Bronze ≥17 pts».

## 19 — Ρουμανία 1972, σύνολο
OLD:
```
208
```
NEW:
```
206
```
Evidence: imo-official results/team/year/1972/: «Romania ROU | 4 | 206»; individual scores of ROU 1972 (results/team/year/1972/country/ROU/): 40+35+35+31+19+16+15+15 = 206.

## 19 — Πολωνία 1972, σύνολο
OLD:
```
160<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6pt;" valign="top" width="61"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">1
```
NEW:
```
163<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6pt;" valign="top" width="61"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">1
```
Evidence: imo-official results/team/year/1972/: «Poland POL | 6 | 163»; individual scores of POL 1972: 40+37+28+15+15+11+9+8 = 163.

## 24 — Γερμανία → ΛΔ Γερμανίας (1967)
OLD:
```
Γερμανία (8)
```
NEW:
```
Λαϊκή Δημοκρατία της Γερμανίας (8)
```
Evidence: imo-official results/team/year/1967/: «German Democratic Republic GDR | 2 | 257 | ... 3 | 3 | 1» (the only German team; FRG first appears later). Optional, for consistency with the other posts.

## 25 — Ημερομηνίες 1966
OLD:
```
♦ Ημερομηνία : 3 – 13 Ιουλίου
```
NEW:
```
♦ Ημερομηνία : 1 – 14 Ιουλίου
```
Evidence: imo-official editions/1966/: «Sofia, Bulgaria · July 1 - 14 9 Countries 72 Contestants».

## 25 — Αριθμός χάλκινων 1966
OLD:
```
12 Χάλκινα μετάλλια , με βαθμολογία ≥ 31
```
NEW:
```
11 Χάλκινα μετάλλια , με βαθμολογία ≥ 31
```
Evidence: imo-official editions/1966/: «13 Gold ≥39 pts 15 Silver ≥34 pts 11 Bronze ≥31 pts».

## 25 — Ουγγαρία 1966, αργυρά/χάλκινα (3/1/2 → 3/2/1)
OLD:
```
 <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 91.7pt;" valign="top" width="122"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">Ουγγαρία   (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">281<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6pt;" valign="top" width="61"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">3<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 51.95pt;" valign="top" width="69"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">1<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.1pt;" valign="top" width="72"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">2
```
NEW:
```
 <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 91.7pt;" valign="top" width="122"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">Ουγγαρία   (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">281<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6pt;" valign="top" width="61"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">3<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 51.95pt;" valign="top" width="69"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">2<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.1pt;" valign="top" width="72"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">1
```
Evidence: imo-official results/team/year/1966/: «Hungary HUN | 2 | 281 | ... | 3 | 2 | 1» (G3 S2 B1). Check: silver total 1+2+3+4+1+1+2+1 = 15 and bronze 1+1+0+1+2+3+1+2 = 11 after the fixes, matching editions/1966 «15 Silver ... 11 Bronze».

## 25 — Ρουμανία 1966, αργυρά
OLD:
```
2<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.1pt;" valign="top" width="72"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">2
```
NEW:
```
1<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.1pt;" valign="top" width="72"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 9.55pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">2
```
Evidence: imo-official results/team/year/1966/: «Romania ROU | 5 | 257 | ... | 1 | 1 | 2».

## 25 — Βουλγαρία 1966, σύνολο
OLD:
```
236
```
NEW:
```
238
```
Evidence: imo-official results/team/year/1966/: «Bulgaria BGR | 6 | 238 | 38 | 50 | 27 | 35 | 29 | 59» (sum 238).

## 25 — Γερμανία → ΛΔ Γερμανίας (1966)
OLD:
```
Γερμανία (8)
```
NEW:
```
Λαϊκή Δημοκρατία της Γερμανίας (8)
```
Evidence: imo-official 1966: «German Democratic Republic GDR | 3 | 280». Optional, for consistency.

## 26 — Βουλγαρία 1965, σύνολο
OLD:
```
93
```
NEW:
```
94
```
Evidence: imo-official results/team/year/1965/: «Bulgaria BGR | 8 | 94 | 13 | 6 | 36 | 21 | 10 | 8»; the post's own per-problem row 13+6+36+21+10+8 = 94.

## 26 — Γερμανία → ΛΔ Γερμανίας (1965, πίνακας 1)
OLD:
```
Γερμανία (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">175
```
NEW:
```
Λαϊκή Δημοκρατία της Γερμανίας (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">175
```
Evidence: imo-official 1965: «German Democratic Republic GDR | 5 | 175». Optional.

## 26 — Γερμανία → ΛΔ Γερμανίας (1965, πίνακας 2)
OLD:
```
Γερμανία (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">23
```
NEW:
```
Λαϊκή Δημοκρατία της Γερμανίας (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">23
```
Evidence: same. Optional.

## 28 — Γιουγκοσλαβία 1963, σύνολο
OLD:
```
162
```
NEW:
```
165
```
Evidence: imo-official results/team/year/1963/: «Yugoslavia YUG | 4 | 165 | ... | 1 | 2 | 1».

## 29 — 1962: 4η η Τσεχοσλοβακία (212), 5η η Πολωνία (211)
OLD:
```
Πολωνία   (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;">212<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6pt;" valign="top" width="61">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">0<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 51.95pt;" valign="top" width="69">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">1<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.1pt;" valign="top" width="72">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">3<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 5;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 22.5pt;" valign="top" width="30">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">5<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 91.7pt;" valign="top" width="122">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">Τσεχοσλοβακία   (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;">212
```
NEW:
```
Τσεχοσλοβακία   (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;">212<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6pt;" valign="top" width="61">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">0<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 51.95pt;" valign="top" width="69">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">1<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.1pt;" valign="top" width="72">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">3<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 5;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 22.5pt;" valign="top" width="30">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">5<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 91.7pt;" valign="top" width="122">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">Πολωνία   (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.75pt;" valign="top" width="65">   <div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.3pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;">211
```
Evidence: imo-official results/team/year/1962/: «Czechoslovakia CZS | 4 | 212 | ... | | 1 | 3» and «Poland POL | 5 | 211 | ... | | 1 | 3». Both teams 0/1/3 medals, so only the two names and the 5th-row total change (one edit spanning rows 4–5).

## 30 — Εύφημες μνείες 1961
OLD:
```
0 Εύφημες μνείες &nbsp;
```
NEW:
```
19 Εύφημες μνείες &nbsp;
```
Evidence: imo-official editions/1961/: «3 Gold ≥37 pts 4 Silver ≥34 pts 4 Bronze ≥30 pts 19 Hon. Mentions».

## 31 — Ημερομηνίες 1960
OLD:
```
♦ Ημερομηνία : 18 – 25 Ιουλίου
```
NEW:
```
♦ Ημερομηνία : 18 – 26 Ιουλίου
```
Evidence: imo-official editions/1960/: «Sinaia, Romania · July 18 - 26 5 Countries 39 Contestants».

## 31 — Όριο χρυσού 1960
OLD:
```
4 Χρυσά μετάλλια , με βαθμολογία &nbsp;≥ 40
```
NEW:
```
4 Χρυσά μετάλλια , με βαθμολογία &nbsp;≥ 41
```
Evidence: imo-official editions/1960/: «4 Gold ≥41 pts 4 Silver ≥37 pts 4 Bronze ≥33 pts 7 Hon. Mentions»; individual results 1960: four golds with 43, 43, 41, 41.

## 31 — Εύφημες μνείες 1960
OLD:
```
0 Εύφημες μνείες&nbsp;
```
NEW:
```
7 Εύφημες μνείες&nbsp;
```
Evidence: imo-official editions/1960/: «7 Hon. Mentions».

## 31 — Τσεχοσλοβακία 1960, χάλκινα
OLD:
```
1<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.4pt;" valign="top" width="73"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 6.6pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: 'Segoe UI', sans-serif;">3
```
NEW:
```
1<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.4pt;" valign="top" width="73"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 6.6pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: 'Segoe UI', sans-serif;">2
```
Evidence: imo-official results/team/year/1960/: CZS row «... | 1 | 1 | 2 | 2» (G1 S1 B2 HM2); total bronze 2+0+1+1+0 = 4 = editions/1960 «4 Bronze».

## 31 — Ουγγαρία 1960, κατάταξη (ισοβαθμία 2η)
OLD:
```
3<o:p></o:p></span></div></td>   <td style="
```
NEW:
```
2<o:p></o:p></span></div></td>   <td style="
```
Evidence: imo-official results/team/year/1960/: «Hungary HUN | 2 | 248» and «Romania ROU | 2 | 248».

## 32 — Ημερομηνίες 1959
OLD:
```
♦ Ημερομηνία : 23 – 31 Ιουλίου
```
NEW:
```
♦ Ημερομηνία : 21 – 31 Ιουλίου
```
Evidence: imo-official editions/1959/: «Braşov, Romania · July 21 - 31 7 Countries 52 Contestants».

## 32 — Όριο χάλκινου 1959
OLD:
```
5 Χάλκινα μετάλλια με βαθμολογία ≥ 34
```
NEW:
```
5 Χάλκινα μετάλλια με βαθμολογία ≥ 33
```
Evidence: imo-official editions/1959/: «3 Gold ≥37 pts 3 Silver ≥36 pts 5 Bronze ≥33 pts 10 Hon. Mentions».

## 32 — Εύφημες μνείες 1959
OLD:
```
0 Εύφημες μνείες <o:p>
```
NEW:
```
10 Εύφημες μνείες <o:p>
```
Evidence: imo-official editions/1959/: «10 Hon. Mentions».

## 32 — Βουλγαρία 1959, σύνολο
OLD:
```
131
```
NEW:
```
133
```
Evidence: imo-official results/team/year/1959/: «Bulgaria BGR | 4 | 133 | 20 | 47 | 31 | 14 | 5 | 16» (sum 133).

## 33 — ΙΜΟ με ελληνικά γράμματα (1)
OLD:
```
Ολυμπιάδες (ΙΜΟ) ,
```
NEW:
```
Ολυμπιάδες (IMO),
```
Evidence: Unicode check: the letters are GREEK CAPITAL IOTA, MU, OMICRON.

## 33 — ΙΜΟ με ελληνικά γράμματα (2)
OLD:
```
στην ΙΜΟ που
```
NEW:
```
στην IMO που
```
Evidence: Same Unicode check.

## 33 — Λατινικό O αντί για ελληνικό Ο
OLD:
```
<span face="'Segoe UI', sans-serif" lang="EN-GB">O</span>
```
NEW:
```
<span face="'Segoe UI', sans-serif">Ο</span>
```
Evidence: Unicode check: the letter is LATIN CAPITAL LETTER O inside a Greek sentence.

## 33 — Σημερινή θέση: Stanford, όχι Columbia
OLD:
```
σήμερα είναι καθηγητής στο Μαθηματικό τμήμα του Πανεπιστημίου της <a href="http://en.wikipedia.org/wiki/Columbia_University" title="Columbia University"><span color="windowtext" lang="EN-GB" style="text-decoration: none;">Columbia</span>
```
NEW:
```
σήμερα είναι καθηγητής στο Τμήμα Μαθηματικών του Πανεπιστημίου <a href="https://en.wikipedia.org/wiki/Stanford_University" title="Stanford University"><span color="windowtext" lang="EN-GB" style="text-decoration: none;">Stanford</span>
```
Evidence: Wikipedia raw «Ciprian Manolescu»: «He is a professor of mathematics at [[Stanford University]].» and «| workplaces = [[Stanford University]] <br /> [[University of California, Los Angeles|UCLA]] <br /> [[Columbia University]] ...». Link checked: en.wikipedia.org/wiki/Stanford_University.

## DRAFT 19
1972: besides the two totals fixed above (Romania 208→206, Poland 163), the per-problem table rows of Romania (16 31 47 34 36 44 = 208) and Poland (35 23 14 19 26 43 = 160) do not add up to the official totals 206 and 163 (imo-official team page; individual sums 40+35+35+31+19+16+15+15=206 and 40+37+28+15+15+11+9+8=163). imo-official has no per-problem team data for 1972 except Austria and Yugoslavia (those two rows match: «24 | 31 | 16 | 48 | 7 | 10», «22 | 32 | 1 | 37 | 10 | 34»); the other rows show placeholder values (e.g. «Romania ROU | 4 | 206 | 5 | 6 | 7 | 7 | 7 | 8»). The wrong P-cells cannot be identified from a source → owner's rule: DRAFT (or delete the per-problem table).

## DRAFT 20
1971: (a) under the heading «Η βαθμολογία σε κάθε πρόβλημα :» the post repeats the totals/medals table verbatim (byte-identical second <table>), not per-problem scores; imo-official has no per-problem data for most 1971 teams (rows of zeros/placeholders), so it cannot be completed from a source. (b) In both copies Poland 118 should be 119 («Poland POL | 4 | 119») and Romania's rank 6 should be 5 (tie with UK: «Romania ROU | 5 | 110», «United Kingdom UNK | 5 | 110»). Because the two tables are byte-identical, no short unique OLD exists for those cells; manual fix: delete the heading and the second table, then in the first table change 118→119 and Romania's rank 6→5.

## UNVERIFIED
- 31 (1960): «Μέγιστη βαθμολογία που συγκεντρώθηκε ανά μαθητή : 45». 1960 had 7 problems; the top score on imo-official individual results is 43 (Korec, Mezei) and editions/1960 says «0 Perfect Scores», so 45 can only be the theoretical maximum, whose per-problem points I could not find (imo-official problems/1960 has only a PDF, team/individual pages have no per-problem data except Bulgaria; Wikipedia has no page for IMO 1960). Not changed.
- Chairmen of the jury (all posts 17–32): not listed on imo-official edition pages; no source searched found them. Note oddities: #18 «V . Ivan Jakovlievic», #23 «A. Markusevic» vs #27 «A. J. Markusevic».
- 34: the linked PDF is a 53-page scan of a copyrighted booklet hosted on a third-party WordPress blog (blngcc.wordpress.com); the contents page lists sections to p. 88+, so the copy may be partial. Not a factual error; owner may decide.

## DUP 21 22
Byte-identical text (same tables/data, only the image URL differs); both «11η Διεθνής Μαθηματική Ολυμπιάδα 1969». KEEP 22 (published 2011-01-01 23:28, URL /2011/01/11-1969.html), DELETE 21 (23:30, URL /2011/01/11-1969_01.html). Title «11η» is correct for 1969 (imo-official: «11th IMO 1969»). The cell data of 1969 matches imo-official exactly.

Not duplicates (checked titles in all batches): #32 vs lt1/624557995398152236, mo1/4892921604341618145, ta4/7014510094693316958 (those are single-problem posts for IMO 1959, #32 is the results summary); #30 vs mo13 «IMO 1961: τα έξι προβλήματα», #28 vs mo13 «IMO 1963: τα έξι προβλήματα» (problems vs results); #33 vs mo13/2166666157987403974 «3 Χρυσά μετάλλια σε ΙΜΟ» (list of all triple gold medallists, Manolescu one line); #34 vs mo3 RMC 2001/2002/2003/2004/2008 (different years, no other RMC 2006 post).

## TITLE 34: Romanian Mathematical Competitions (RMC) 2006: προβλήματα και λύσεις
Reason: the booklet is «Romanian Mathematical Competitions RMC 2006» (cover of the linked PDF and the post's own image), not an «Olympiad» (it collects the Romanian National Olympiad, TST, JBMO TST problems). Owner may prefer to keep the mo3 RMC titles consistent.
Titles 17–33: OK (ordinals correct, ≤100 chars, no Greek-letter «ΙΜΟ»; #33 is 93 chars).

## Other notes
- 24, 25, 26: the GDR team is called «Γερμανία» (the other posts say «Λαϊκή Δημοκρατία της Γερμανίας»); fixes given above, optional.
- 30 (1961): post has only general information, no results table (no image either) — thin but correct after the HM fix.
- 33: besides the fixes, the date format «(24 – 12 - 1978)» is clumsy (could be «24 Δεκεμβρίου 1978»); content otherwise verified: Wikipedia «birth_date = {{birth date and age|1978|12|24}}», «sole distinction of writing three perfect papers … Toronto, Canada (1995); Bombay, India (1996); Mar del Plata, Argentina (1997)».
- 34: only text is «Click on the image.» (English); could become «Κάντε κλικ στην εικόνα για το PDF.»

## DESC
- 17: Η 16η Διεθνής Μαθηματική Ολυμπιάδα του 1974 στο Erfurt: 18 χώρες, 140 μαθητές, όρια μεταλλίων και βαθμολογίες των 8 πρώτων ομάδων.
- 18: Η 15η Διεθνής Μαθηματική Ολυμπιάδα του 1973 στη Μόσχα: 16 χώρες, 125 μαθητές, όρια μεταλλίων και η κατάταξη των 8 πρώτων χωρών.
- 19: Η 14η Διεθνής Μαθηματική Ολυμπιάδα του 1972 στο Τορούν: 14 χώρες, 107 μαθητές, μετάλλια, κατάταξη και βαθμολογία ανά πρόβλημα.
- 20: Η 13η Διεθνής Μαθηματική Ολυμπιάδα του 1971 στη Ζιλίνα: 15 χώρες, 115 μαθητές, πρώτη συμμετοχή της Κούβας και κατάταξη χωρών.
- 21: Η 11η Διεθνής Μαθηματική Ολυμπιάδα του 1969 στο Βουκουρέστι: 14 χώρες, 112 μαθητές, όρια μεταλλίων και κατάταξη των 8 πρώτων.
- 22: Η 11η Διεθνής Μαθηματική Ολυμπιάδα του 1969 στο Βουκουρέστι: 14 χώρες, 112 μαθητές, όρια μεταλλίων και κατάταξη των 8 πρώτων.
- 23: Η 10η Διεθνής Μαθηματική Ολυμπιάδα του 1968 στη Μόσχα: 12 χώρες, 96 μαθητές, 22 χρυσά μετάλλια και κατάταξη των 8 πρώτων χωρών.
- 24: Η 9η Διεθνής Μαθηματική Ολυμπιάδα του 1967 στο Cetinje: 13 χώρες, 99 μαθητές, πρώτη συμμετοχή Αγγλίας, Γαλλίας, Ιταλίας, Σουηδίας.
- 25: Η 8η Διεθνής Μαθηματική Ολυμπιάδα του 1966 στη Σόφια: 9 χώρες, 72 μαθητές, όρια μεταλλίων και η κατάταξη των 8 πρώτων χωρών.
- 26: Η 7η Διεθνής Μαθηματική Ολυμπιάδα του 1965 στο Βερολίνο: 10 χώρες, 80 μαθητές, μετάλλια, κατάταξη και βαθμολογία ανά πρόβλημα.
- 27: Η 6η Διεθνής Μαθηματική Ολυμπιάδα του 1964 στη Μόσχα: 9 χώρες, 72 μαθητές, πρώτη συμμετοχή της Μογγολίας και κατάταξη χωρών.
- 28: Η 5η Διεθνής Μαθηματική Ολυμπιάδα του 1963 στο Wrocław: 8 χώρες, 64 μαθητές, πρώτη συμμετοχή της Γιουγκοσλαβίας και κατάταξη.
- 29: Η 4η Διεθνής Μαθηματική Ολυμπιάδα του 1962 στο České Budějovice: 7 χώρες, 56 μαθητές, επτά προβλήματα, μετάλλια και κατάταξη.
- 30: Η 3η Διεθνής Μαθηματική Ολυμπιάδα του 1961 στο Veszprém της Ουγγαρίας: 6 χώρες, 48 μαθητές, μετάλλια και όρια βαθμολογίας.
- 31: Η 2η Διεθνής Μαθηματική Ολυμπιάδα του 1960 στη Sinaia της Ρουμανίας: 5 χώρες, 39 μαθητές, μετάλλια και κατάταξη των χωρών.
- 32: Η 1η Διεθνής Μαθηματική Ολυμπιάδα του 1959 στο Braşov της Ρουμανίας: 7 χώρες, 52 μαθητές, μετάλλια και η τελική κατάταξη.
- 33: Ο Ρουμάνος Ciprian Manolescu είναι ο μόνος με τρία τέλεια γραπτά 42/42 στην IMO, το 1995, το 1996 και το 1997.
- 34: Σύνδεσμος προς το PDF του βιβλίου Romanian Mathematical Competitions (RMC) 2006 με προβλήματα και λύσεις ρουμανικών διαγωνισμών.
