# mo14 — group AB (indices 0–16): «Διαγωνισμοί / n-η IMO» 1975–1992

Verified: every post against imo-official.org (fetched with curl, UA eisatopon-image-research/1.0, saved in /tmp/claude-0/s/436192197584/scratchpad/mo14AB_imo/): editions/<Y>/ (city, dates, countries, contestants, medal counts and cut-offs), results/team/year/<Y>/ (rank, P1–P6, total, medals, team size, leaders of every team), results/team/year/<Y>/country/HEL/ (Greek names, scores, ranks, awards, leader/deputy). Per-row comparison of all top-10 and Greek rows done by script (mo14AB_cmp.py / mo14AB_cmpb.py, output vs the parsed JSON); "new countries" computed as first appearances over all team pages 1959–1992 (mo14AB_new.py); Rank(%) column checked against the formula the posts use, 100·(N−r)/(N−1) (exact for all 1984–1991 rows). Where imo-official has placeholder per-problem data (1977, 1978, 1981, 1983), I used the UK leaders' reports at imo-register.org.uk (1975, 1976, 1977, 1978, 1979 reports; 1981–1983 reports do not exist there → 404). Images: all 16 images are only logos (contact sheets mo14s00–03), no data in images → no IMG issues. Links: all blogger images 200; two dead links (#0 old imo-official .aspx → 404; #7 google redirect to joensuu.fi → 404) repointed. No AI artifacts, no raw LaTeX, no mixed Greek/Latin words found (script). Greece's non-participation in 1977 and 1978 confirmed (no HEL on the 1977/1978 team pages; 1977 report: "Greece and Vietnam had to withdraw at the last moment"). Generator of all OLD/NEW blocks: mo14AB_gen.py (every OLD checked content.count(OLD)==1, and the fixes of each post were also applied sequentially in the listed order with count==1 at every step). Note: because these Word-pasted tables repeat identical cell HTML, many OLD blocks had to include surrounding cell markup to be unique (most 300–700 chars; #13 Vietnam row is one 4.2 KB block). Apply fixes of a post in the listed order.

## 0 — Αριθμός χωρών 1992
OLD:
```
 56
```
NEW:
```
 64
```
Evidence: imo-official editions/1992: "Moscow, Russian Federation · July 10 - 21 64 Countries 351 Contestants ... 26 Gold ≥32 pts 57 Silver ≥24 pts 87 Bronze ≥14 pts 34 Hon. Mentions"; team page results/team/year/1992/ lists 64 teams.

## 0 — Νέες συμμετοχές 1992
OLD:
```
Ν. Αφρική , Ρωσία , Ταϊβάν
```
NEW:
```
Αρμενία , Αζερμπαϊτζάν , Εσθονία , Καζακστάν , Κοινοπολιτεία Ανεξάρτητων Κρατών , Λετονία , Λευκορωσία , Λιθουανία , Ν. Αφρική , Ουκρανία , Ρωσία , Ταϊβάν
```
Evidence: Computed (mo14AB_new.py) from imo-official team pages 1959–1992: country codes appearing for the first time in 1992 = ARM, AZE, BLR, CIS, EST, KAZ, LTU, LVA, RUS, SAF, TWN, UKR.

## 0 — Αριθμός μαθητών 1992
OLD:
```
 : 322
```
NEW:
```
 : 351
```
Evidence: imo-official editions/1992: "Moscow, Russian Federation · July 10 - 21 64 Countries 351 Contestants ... 26 Gold ≥32 pts 57 Silver ≥24 pts 87 Bronze ≥14 pts 34 Hon. Mentions"; sum of teamSize on the 1992 team page = 351.

## 0 — Αργυρά 1992
OLD:
```

56
```
NEW:
```

57
```
Evidence: imo-official editions/1992: "Moscow, Russian Federation · July 10 - 21 64 Countries 351 Contestants ... 26 Gold ≥32 pts 57 Silver ≥24 pts 87 Bronze ≥14 pts 34 Hon. Mentions"

## 0 — Νεκρός σύνδεσμος imo-official (CIS) #1
OLD:
```
http://www.imo-official.org/team_r.asp?code=CIS&amp;year=1992"><span lang="EN-GB" style="co
```
NEW:
```
https://www.imo-official.org/results/team/year/1992/country/CIS/"><span lang="EN-GB" style="co
```
Evidence: curl: old URL → 404; https://www.imo-official.org/results/team/year/1992/country/CIS/ → 200 (contains CIS contestants, e.g. "Dmitri A. Arinkin ... total 42").

## 0 — Νεκρός σύνδεσμος imo-official (CIS) #2
OLD:
```
http://www.imo-official.org/team_r.asp?code=CIS&amp;year=1992"><span lang="EN-GB" style="ms
```
NEW:
```
https://www.imo-official.org/results/team/year/1992/country/CIS/"><span lang="EN-GB" style="ms
```
Evidence: curl: old URL → 404; https://www.imo-official.org/results/team/year/1992/country/CIS/ → 200 (contains CIS contestants, e.g. "Dmitri A. Arinkin ... total 42").

## 0 — Rank(%) Τερζούδη
OLD:
```
>47.35<
```
NEW:
```
>51.71<
```
Evidence: Computed: in posts 1984–1991 every Rank(%) equals 100·(N−r)/(N−1) with N = official number of contestants (e.g. 1991: (318−117)/317 = 63.41); the 1992 values fit N = 322 (wrong). With N = 351: (351−170)/350 = 51.71.

## 0 — Rank(%) Μαυροειδής
OLD:
```
>44.24<
```
NEW:
```
>48.86<
```
Evidence: Computed: in posts 1984–1991 every Rank(%) equals 100·(N−r)/(N−1) with N = official number of contestants (e.g. 1991: (318−117)/317 = 63.41); the 1992 values fit N = 322 (wrong). With N = 351: (351−180)/350 = 48.86.

## 0 — Rank(%) Μπάρτζης
OLD:
```
>27.17<
```
NEW:
```
>32.29<
```
Evidence: Computed: in posts 1984–1991 every Rank(%) equals 100·(N−r)/(N−1) with N = official number of contestants (e.g. 1991: (318−117)/317 = 63.41); the 1992 values fit N = 322 (wrong). With N = 351: (351−238)/350 = 32.29.

## 0 — Rank(%) Βέτσικας
OLD:
```
>14.33<
```
NEW:
```
>21.43<
```
Evidence: Computed: in posts 1984–1991 every Rank(%) equals 100·(N−r)/(N−1) with N = official number of contestants (e.g. 1991: (318−117)/317 = 63.41); the 1992 values fit N = 322 (wrong). With N = 351: (351−276)/350 = 21.43.

## 0 — Κατάταξη Παπαδόπουλος 298→297 (1/2)
OLD:
```
ος <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 37.1pt;" valign="top" width="49">   <div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">298<
```
NEW:
```
ος <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 37.1pt;" valign="top" width="49">   <div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">297<
```
Evidence: imo-official results/team/year/1992/country/HEL/: "Ioannis Karydis [0,1,1,0,0,0] 2 rank 297", "Evangelos Papadopoulos [0,1,0,1,0,0] 2 rank 297"; Computed: in posts 1984–1991 every Rank(%) equals 100·(N−r)/(N−1) with N = official number of contestants (e.g. 1991: (318−117)/317 = 63.41); the 1992 values fit N = 322 (wrong). With N = 351: (351−297)/350 = 15.43.

## 0 — Κατάταξη Παπαδόπουλος 298→297 (2/2)
OLD:
```
>7.48<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 51.65pt;" valign="top" width="69">   <div align="center" class="MsoNormal" style="text-align: center;"><br />
</div></td>  </tr>
<t
```
NEW:
```
>15.43<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 51.65pt;" valign="top" width="69">   <div align="center" class="MsoNormal" style="text-align: center;"><br />
</div></td>  </tr>
<t
```
Evidence: imo-official results/team/year/1992/country/HEL/: "Ioannis Karydis [0,1,1,0,0,0] 2 rank 297", "Evangelos Papadopoulos [0,1,0,1,0,0] 2 rank 297"; Computed: in posts 1984–1991 every Rank(%) equals 100·(N−r)/(N−1) with N = official number of contestants (e.g. 1991: (318−117)/317 = 63.41); the 1992 values fit N = 322 (wrong). With N = 351: (351−297)/350 = 15.43.

## 0 — Κατάταξη Καρύδης 298→297 (1/2)
OLD:
```
ης <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 37.1pt;" valign="top" width="49">   <div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">298<
```
NEW:
```
ης <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 37.1pt;" valign="top" width="49">   <div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">297<
```
Evidence: imo-official results/team/year/1992/country/HEL/: "Ioannis Karydis [0,1,1,0,0,0] 2 rank 297", "Evangelos Papadopoulos [0,1,0,1,0,0] 2 rank 297"; Computed: in posts 1984–1991 every Rank(%) equals 100·(N−r)/(N−1) with N = official number of contestants (e.g. 1991: (318−117)/317 = 63.41); the 1992 values fit N = 322 (wrong). With N = 351: (351−297)/350 = 15.43.

## 0 — Κατάταξη Καρύδης 298→297 (2/2)
OLD:
```
>7.48<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 51.65pt;" valign="top" width="69">   <div align="center" class="MsoNormal" style="text-align: center;"><br />
</div></td>  </tr>
</
```
NEW:
```
>15.43<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 51.65pt;" valign="top" width="69">   <div align="center" class="MsoNormal" style="text-align: center;"><br />
</div></td>  </tr>
</
```
Evidence: imo-official results/team/year/1992/country/HEL/: "Ioannis Karydis [0,1,1,0,0,0] 2 rank 297", "Evangelos Papadopoulos [0,1,0,1,0,0] 2 rank 297"; Computed: in posts 1984–1991 every Rank(%) equals 100·(N−r)/(N−1) with N = official number of contestants (e.g. 1991: (318−117)/317 = 63.41); the 1992 values fit N = 322 (wrong). With N = 351: (351−297)/350 = 15.43.

## 1 — Τρινιντάντ και Τομπάγκο
OLD:
```
Τρίνιντατ και Ταμπάκο
```
NEW:
```
Τρινιντάντ και Τομπάγκο
```
Evidence: el.wikipedia raw of title «Τρινιντάντ και Τομπάγκο»: "#ΑΝΑΚΑΤΕΥΘΥΝΣΗ [[Τρινιντάντ και Tομπάγκο]]"; TTO first appears in 1991 (computed, mo14AB_new.py).

## 1 — Λαγγουρέτου #1
OLD:
```
Λανγγουρέτου <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
NEW:
```
Λαγγουρέτου <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
Evidence: imo-official 1991/HEL: "Athanasia Langouretou" (the cluster «νγγ» is not Greek spelling).

## 1 — Αδαμάρας #1
OLD:
```
Ανταμάρας <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
NEW:
```
Αδαμάρας <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
Evidence: imo-official 1991/HEL and 1990/HEL: "Christos Adamaras" (post 2 spells «Αδαμάρας»).

## 1 — Λαγγουρέτου #2
OLD:
```
Λανγγουρέτου <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.7
```
NEW:
```
Λαγγουρέτου <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.7
```
Evidence: imo-official 1991/HEL: "Athanasia Langouretou" (the cluster «νγγ» is not Greek spelling).

## 1 — Αδαμάρας #2
OLD:
```
Ανταμάρας <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.7
```
NEW:
```
Αδαμάρας <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.7
```
Evidence: imo-official 1991/HEL and 1990/HEL: "Christos Adamaras" (post 2 spells «Αδαμάρας»).

## 2 — Κατάταξη Βάρσου 280→279 (1/2)
OLD:
```
υ Αικατερίνη <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 63.35pt;" valign="top" width="84"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">280<
```
NEW:
```
υ Αικατερίνη <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 63.35pt;" valign="top" width="84"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">279<
```
Evidence: imo-official 1990/HEL: "Aikaterini Terzoudi [1,1,1,0,2,0] 5 rank 279", "Ekaterini Varsou [2,1,1,0,1,0] 5 rank 279"; Rank(%) by the post's own formula 100·(308−279)/307 = 9.45.

## 2 — Κατάταξη Βάρσου 280→279 (2/2)
OLD:
```
>9.12<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 55.45pt;" valign="top" width="74"><div align="center" class="MsoNormal" style="text-align: center;"><br />
</div></td>  </tr>
<tr s
```
NEW:
```
>9.45<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 55.45pt;" valign="top" width="74"><div align="center" class="MsoNormal" style="text-align: center;"><br />
</div></td>  </tr>
<tr s
```
Evidence: imo-official 1990/HEL: "Aikaterini Terzoudi [1,1,1,0,2,0] 5 rank 279", "Ekaterini Varsou [2,1,1,0,1,0] 5 rank 279"; Rank(%) by the post's own formula 100·(308−279)/307 = 9.45.

## 2 — Κατάταξη Τερζούδη 280→279 (1/2)
OLD:
```
η Αικατερίνη <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 63.35pt;" valign="top" width="84"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">280<
```
NEW:
```
η Αικατερίνη <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 63.35pt;" valign="top" width="84"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">279<
```
Evidence: imo-official 1990/HEL: "Aikaterini Terzoudi [1,1,1,0,2,0] 5 rank 279", "Ekaterini Varsou [2,1,1,0,1,0] 5 rank 279"; Rank(%) by the post's own formula 100·(308−279)/307 = 9.45.

## 2 — Κατάταξη Τερζούδη 280→279 (2/2)
OLD:
```
>9.12<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 55.45pt;" valign="top" width="74"><div align="center" class="MsoNormal" style="text-align: center;"><br />
</div></td>  </tr>
</tbo
```
NEW:
```
>9.45<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 55.45pt;" valign="top" width="74"><div align="center" class="MsoNormal" style="text-align: center;"><br />
</div></td>  </tr>
</tbo
```
Evidence: imo-official 1990/HEL: "Aikaterini Terzoudi [1,1,1,0,2,0] 5 rank 279", "Ekaterini Varsou [2,1,1,0,1,0] 5 rank 279"; Rank(%) by the post's own formula 100·(308−279)/307 = 9.45.

## 3 — Σταθόπουλος: χάλκινο, όχι εύφημη μνεία
OLD:
```
Εύφημη   μνεία</span><span lang="EN-US" style="font-family: Sylfaen, serif;"><o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 5;">
```
NEW:
```
Χάλκινο μετάλλιο</span><span lang="EN-US" style="font-family: Sylfaen, serif;"><o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 5;">
```
Evidence: imo-official 1989/HEL: "Dimitrios Statopoulos [0,4,1,7,7,0] 19 rank 134 bronze"; editions/1989: "72 Bronze ≥18 pts"; team row HEL 0 gold 1 silver 3 bronze (post already shows 0 1 3).

## 4 — Φιλιππίνες αντί Φινλανδία
OLD:
```
Φινλανδία
```
NEW:
```
Φιλιππίνες
```
Evidence: Computed from imo-official team pages: first appearances in 1988 = ARG, ECU, HKG, IDN, IRL, KOR, NZL, PHI, SGP (no FIN; Finland already appears from earlier years, e.g. 1982 team list).

## 4 — ΕΣΣΔ αντί Ρωσία #1
OLD:
```
Ρωσία<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6p
```
NEW:
```
ΕΣΣΔ<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6p
```
Evidence: imo-official results/team/year/1988/: rank 1 code USS (Soviet Union) 217 points, 4 gold 2 silver; Russia (RUS) first appears in 1992.

## 4 — ΕΣΣΔ αντί Ρωσία #2
OLD:
```
Ρωσία<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95
```
NEW:
```
ΕΣΣΔ<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95
```
Evidence: imo-official results/team/year/1988/: rank 1 code USS (Soviet Union) 217 points, 4 gold 2 silver; Russia (RUS) first appears in 1992.

## 4 — Μουρούκος: εύφημη μνεία, όχι χάλκινο
OLD:
```
Χάλκινο μετάλλιο</spa
```
NEW:
```
Εύφημη μνεία</spa
```
Evidence: imo-official 1988/HEL: "Evangelos Mouroukos [7,0,1,0,2,1] 11 rank 150 hm"; editions/1988: "65 Bronze ≥14 pts"; team HEL 0 0 1 medals + 3 HM.

## 5 — Αγγλία: 1 χρυσό, όχι 11
OLD:
```
>11<o:p></o:p></span></div></td>   <td 
```
NEW:
```
>1<o:p></o:p></span></div></td>   <td 
```
Evidence: imo-official results/team/year/1987/: UNK rank 10, 182 points, 1 gold 2 silver 2 bronze.

## 5 — Ιβρισιμτζής #1
OLD:
```
Ιμβρισιμιτζής <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
NEW:
```
Ιβρισιμτζής <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
Evidence: imo-official 1987/HEL: "Ioannis Ivrissimtzis [7,7,0,7,7,1] 29 rank 72 bronze".

## 5 — Ιβρισιμτζής #2
OLD:
```
Ιμβρισιμιτζής <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 63.3
```
NEW:
```
Ιβρισιμτζής <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 63.3
```
Evidence: imo-official 1987/HEL: "Ioannis Ivrissimtzis [7,7,0,7,7,1] 29 rank 72 bronze".

## 6 — Όνομα αντί «?» #1 (Δημήτριος Πολίτης)
OLD:
```
>?<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; height: 17.65pt; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
NEW:
```
>Δημήτριος Πολίτης<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; height: 17.65pt; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
Evidence: imo-official 1986/HEL: "Dimitrios Politis [6,0,0,6,0,0] 12 rank 133", "Theodoros Theodosopoulos [0,0,0,3,3,0] 6 rank 182", "Panagiotis Vlamos [3,0,0,0,1,0] 4 rank 196", "Dimitrios Kodokostas [2,0,0,0,0,0] 2 rank 203" (same order/scores as the post's «?» rows; Vlamos and Kontokostas are spelled so in post #5).

## 6 — Όνομα αντί «?» #2 (Θεόδωρος Θεοδοσόπουλος)
OLD:
```
></div></td>  </tr>
<tr style="mso-yfti-irow: 4;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">?<
```
NEW:
```
></div></td>  </tr>
<tr style="mso-yfti-irow: 4;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">Θεόδωρος Θεοδοσόπουλος<
```
Evidence: imo-official 1986/HEL: "Dimitrios Politis [6,0,0,6,0,0] 12 rank 133", "Theodoros Theodosopoulos [0,0,0,3,3,0] 6 rank 182", "Panagiotis Vlamos [3,0,0,0,1,0] 4 rank 196", "Dimitrios Kodokostas [2,0,0,0,0,0] 2 rank 203" (same order/scores as the post's «?» rows; Vlamos and Kontokostas are spelled so in post #5).

## 6 — Όνομα αντί «?» #3 (Παναγιώτης Βλάμος)
OLD:
```
></div></td>  </tr>
<tr style="mso-yfti-irow: 5;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">?<
```
NEW:
```
></div></td>  </tr>
<tr style="mso-yfti-irow: 5;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">Παναγιώτης Βλάμος<
```
Evidence: imo-official 1986/HEL: "Dimitrios Politis [6,0,0,6,0,0] 12 rank 133", "Theodoros Theodosopoulos [0,0,0,3,3,0] 6 rank 182", "Panagiotis Vlamos [3,0,0,0,1,0] 4 rank 196", "Dimitrios Kodokostas [2,0,0,0,0,0] 2 rank 203" (same order/scores as the post's «?» rows; Vlamos and Kontokostas are spelled so in post #5).

## 6 — Όνομα αντί «?» #4 (Δημήτριος Κοντοκώστας)
OLD:
```
6;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">?<
```
NEW:
```
6;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">Δημήτριος Κοντοκώστας<
```
Evidence: imo-official 1986/HEL: "Dimitrios Politis [6,0,0,6,0,0] 12 rank 133", "Theodoros Theodosopoulos [0,0,0,3,3,0] 6 rank 182", "Panagiotis Vlamos [3,0,0,0,1,0] 4 rank 196", "Dimitrios Kodokostas [2,0,0,0,0,0] 2 rank 203" (same order/scores as the post's «?» rows; Vlamos and Kontokostas are spelled so in post #5).

## 6 — Όνομα αντί «?» #5 (Δημήτριος Πολίτης)
OLD:
```
>?<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; height: 17.65pt; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.7
```
NEW:
```
>Δημήτριος Πολίτης<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; height: 17.65pt; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.7
```
Evidence: imo-official 1986/HEL: "Dimitrios Politis [6,0,0,6,0,0] 12 rank 133", "Theodoros Theodosopoulos [0,0,0,3,3,0] 6 rank 182", "Panagiotis Vlamos [3,0,0,0,1,0] 4 rank 196", "Dimitrios Kodokostas [2,0,0,0,0,0] 2 rank 203" (same order/scores as the post's «?» rows; Vlamos and Kontokostas are spelled so in post #5).

## 6 — Όνομα αντί «?» #6 (Θεόδωρος Θεοδοσόπουλος)
OLD:
```

</div></td>  </tr>
<tr style="mso-yfti-irow: 4;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">?<
```
NEW:
```

</div></td>  </tr>
<tr style="mso-yfti-irow: 4;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">Θεόδωρος Θεοδοσόπουλος<
```
Evidence: imo-official 1986/HEL: "Dimitrios Politis [6,0,0,6,0,0] 12 rank 133", "Theodoros Theodosopoulos [0,0,0,3,3,0] 6 rank 182", "Panagiotis Vlamos [3,0,0,0,1,0] 4 rank 196", "Dimitrios Kodokostas [2,0,0,0,0,0] 2 rank 203" (same order/scores as the post's «?» rows; Vlamos and Kontokostas are spelled so in post #5).

## 6 — Όνομα αντί «?» #7 (Παναγιώτης Βλάμος)
OLD:
```

</div></td>  </tr>
<tr style="mso-yfti-irow: 5;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">?<
```
NEW:
```

</div></td>  </tr>
<tr style="mso-yfti-irow: 5;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">Παναγιώτης Βλάμος<
```
Evidence: imo-official 1986/HEL: "Dimitrios Politis [6,0,0,6,0,0] 12 rank 133", "Theodoros Theodosopoulos [0,0,0,3,3,0] 6 rank 182", "Panagiotis Vlamos [3,0,0,0,1,0] 4 rank 196", "Dimitrios Kodokostas [2,0,0,0,0,0] 2 rank 203" (same order/scores as the post's «?» rows; Vlamos and Kontokostas are spelled so in post #5).

## 6 — Όνομα αντί «?» #8 (Δημήτριος Κοντοκώστας)
OLD:
```
s;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">?<
```
NEW:
```
s;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 97.6pt;" valign="top" width="130"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 8.5pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">Δημήτριος Κοντοκώστας<
```
Evidence: imo-official 1986/HEL: "Dimitrios Politis [6,0,0,6,0,0] 12 rank 133", "Theodoros Theodosopoulos [0,0,0,3,3,0] 6 rank 182", "Panagiotis Vlamos [3,0,0,0,1,0] 4 rank 196", "Dimitrios Kodokostas [2,0,0,0,0,0] 2 rank 203" (same order/scores as the post's «?» rows; Vlamos and Kontokostas are spelled so in post #5).

## 6 — Ταμβάκης #1
OLD:
```
Ταμπάκης <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
NEW:
```
Ταμβάκης <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.9
```
Evidence: imo-official 1986/HEL: "Haralambos Tamvakis [7,0,0,7,4,0] 18 rank 94 bronze" (same person as 1987, spelled «Ταμβάκης» in post #5).

## 6 — Ταμβάκης #2
OLD:
```
Ταμπάκης <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.7
```
NEW:
```
Ταμβάκης <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.7
```
Evidence: imo-official 1986/HEL: "Haralambos Tamvakis [7,0,0,7,4,0] 18 rank 94 bronze" (same person as 1987, spelled «Ταμβάκης» in post #5).

## 6 — Ελλάδα Π4/Π5 (ανά πρόβλημα) (1/2)
OLD:
```
0<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 7.45pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">12<
```
NEW:
```
0<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div class="MsoNoSpacing" style="mso-element-anchor-horizontal: margin; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-top: 7.45pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly;"><span style="font-family: 'Segoe UI', sans-serif; font-size: 12pt;">18<
```
Evidence: imo-official results/team/year/1986/: HEL [25, 7, 0, 18, 13, 0] 63; also the post's own individual table gives Π4 = 2+7+6+3+0+0 = 18, Π5 = 5+4+0+3+1+0 = 13.

## 6 — Ελλάδα Π4/Π5 (ανά πρόβλημα) (2/2)
OLD:
```
>19<
```
NEW:
```
>13<
```
Evidence: imo-official results/team/year/1986/: HEL [25, 7, 0, 18, 13, 0] 63; also the post's own individual table gives Π4 = 2+7+6+3+0+0 = 18, Π5 = 5+4+0+3+1+0 = 13.

## 7 — Κίνα αντί Ταϊβάν (νέες συμμετοχές 1985)
OLD:
```
Ταϊβάν
```
NEW:
```
Κίνα
```
Evidence: Computed from imo-official team pages: first appearances in 1985 = CHN, IRN, ISL; Taiwan (TWN) first appears in 1992.

## 7 — Rank(%) Συνοδινός
OLD:
```
>5.46<
```
NEW:
```
>5.29<
```
Evidence: imo-official 1985/HEL: "Ioannis Sinodinos ... 1 rank 198"; post's own formula 100·(209−198)/208 = 5.29 (all other 1985 values match it).

## 7 — Νεκρός σύνδεσμος Joensuu (μέσω google redirect)
OLD:
```
http://www.google.com/url?sa=t&amp;ct=res&amp;cd=2&amp;url=http%3A%2F%2Fwww.joensuu.fi%2Fenglishindex.html&amp;ei=H9F7R6KTLoWcxAHMmYHMBw&amp;usg=AFQjCNGsCZMrjq5DZlnLuG4bL2yDcb_4zw&amp;sig2=jw4jRo0Az81LfCALzl9PQw
```
NEW:
```
https://www.uef.fi/en
```
Evidence: curl: http://www.joensuu.fi/englishindex.html → 404, https://www.uef.fi/en → 200; en.wikipedia raw University_of_Eastern_Finland: "The University of Eastern Finland formally began operations in January 2010, which formally ended the operations of the University of Joensuu".

## 7 — Γαλλία Π5: περιττή κενή γραμμή στο κελί
OLD:
```
<span lang="EN-US"><o:p></o:p></span></div><div class="MsoNormal"><br />
</div>
```
NEW:
```
<span lang="EN-US"><o:p></o:p></span></div>
```
Evidence: HTML defect: the «13» cell carries an extra <br /> paragraph that breaks the row (text dump shows "13\n30 125").

## 8 — Υπαρχηγός/αρχηγός: Ε. Γιαννακόπουλος
OLD:
```
Β. Γιαννακόπουλος
```
NEW:
```
Ε. Γιαννακόπουλος
```
Evidence: imo-official results/team/year/1984/: HEL leader "Evangelos Giannakopoulos", deputy "Dimitrios Kontogiannis".

## 8 — Χάλκινα 1984
OLD:
```

47
```
NEW:
```

49
```
Evidence: imo-official editions/1984: "14 Gold ≥40 pts 35 Silver ≥26 pts 49 Bronze ≥17 pts".

## 8 — Αγγλία Π6 και σύνολο (1/2)
OLD:
```
>22<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.
```
NEW:
```
>21<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 48.
```
Evidence: imo-official results/team/year/1984/: UNK rank 6 [38, 34, 10, 32, 33, 21] 168, medals 1 3 1.

## 8 — Αγγλία Π6 και σύνολο (2/2)
OLD:
```
>169<
```
NEW:
```
>168<
```
Evidence: imo-official results/team/year/1984/: UNK rank 6 [38, 34, 10, 32, 33, 21] 168, medals 1 3 1.

## 10 — ΗΠΑ ισόβαθμη 3η (όχι 4η) #1
OLD:
```
1<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 4;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 16.65pt;" valign="top" width="22">   <div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">4<
```
NEW:
```
1<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 4;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 16.65pt;" valign="top" width="22">   <div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">3<
```
Evidence: imo-official results/team/year/1982/: "3 GDR ... 136" and "3 USA [25, 9, 27, 24, 27, 24] 136" (tie for 3rd).

## 10 — Φινλανδία #1
OLD:
```
Φιλανδία</span><span lang="EN-US" style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;; mso-ansi-language: EN-US;"> (4) <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.
```
NEW:
```
Φινλανδία</span><span lang="EN-US" style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;; mso-ansi-language: EN-US;"> (4) <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.
```
Evidence: Spelling; imo-official 1982 rank 8 = FIN (Finland).

## 10 — ΗΠΑ ισόβαθμη 3η (όχι 4η) #2
OLD:
```
6<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 4;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 16.65pt;" valign="top" width="22">   <div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">4<
```
NEW:
```
6<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 4;">   <td style="border-top: none; border: solid windowtext 1.0pt; mso-border-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 16.65pt;" valign="top" width="22">   <div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;">3<
```
Evidence: imo-official results/team/year/1982/: "3 GDR ... 136" and "3 USA [25, 9, 27, 24, 27, 24] 136" (tie for 3rd).

## 10 — Φινλανδία #2
OLD:
```
Φιλανδία</span><span lang="EN-US" style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;; mso-ansi-language: EN-US;"> (4) <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 30.
```
NEW:
```
Φινλανδία</span><span lang="EN-US" style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;; mso-ansi-language: EN-US;"> (4) <o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 30.
```
Evidence: Spelling; imo-official 1982 rank 8 = FIN (Finland).

## 11 — ΕΣΣΔ: ομάδα 6 μαθητών #1
OLD:
```
Δ</span><span lang="EN-US" style="font-family: Sylfaen, serif;"> (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6p
```
NEW:
```
Δ</span><span lang="EN-US" style="font-family: Sylfaen, serif;"> (6)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6p
```
Evidence: imo-official results/team/year/1981/: USS teamSize 6 (all other top-10 teams 8).

## 11 — ΕΣΣΔ: ομάδα 6 μαθητών #2
OLD:
```
Δ</span><span lang="EN-US" style="font-family: Sylfaen, serif;"> (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95
```
NEW:
```
Δ</span><span lang="EN-US" style="font-family: Sylfaen, serif;"> (6)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95
```
Evidence: imo-official results/team/year/1981/: USS teamSize 6 (all other top-10 teams 8).

## 11 — Αυστρία Π2/Π6 (1/2)
OLD:
```
9<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="text-align: center;">51<
```
NEW:
```
9<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="text-align: center;">53<
```
Evidence: imo-official results/team/year/1981/: AUT [49, 53, 36, 51, 48, 53] 290; sum of the 8 Austrian individual rows on results/team/year/1981/country/AUT/ = [49, 53, 36, 51, 48, 53] (computed).

## 11 — Αυστρία Π2/Π6 (2/2)
OLD:
```
48<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="text-align: center;">55<
```
NEW:
```
48<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="text-align: center;">53<
```
Evidence: imo-official results/team/year/1981/: AUT [49, 53, 36, 51, 48, 53] 290; sum of the 8 Austrian individual rows on results/team/year/1981/country/AUT/ = [49, 53, 36, 51, 48, 53] (computed).

## 12 — Λονδίνο
OLD:
```
London
```
NEW:
```
Λονδίνο
```
Evidence: Latin word in Greek text; editions/1979: "London, United Kingdom"; el.wikipedia: "Το '''Λονδίνο''' ({{lang-en|''London''}}".

## 12 — Διπλή άνω-κάτω τελεία
OLD:
```
Αρχηγών : : 
```
NEW:
```
Αρχηγών : 
```
Evidence: Typo.

## 12 — Νέες συμμετοχές 1979
OLD:
```
Νέες συμμετοχές χωρών : 
```
NEW:
```
Νέες συμμετοχές χωρών : Βραζιλία , Ισραήλ , Λουξεμβούργο 
```
Evidence: Computed from imo-official team pages: first appearances in 1979 = BRA, ISR, LUX.

## 12 — Χάλκινα 1979
OLD:
```

46
```
NEW:
```

42
```
Evidence: imo-official editions/1979: "8 Gold ≥37 pts 32 Silver ≥29 pts 42 Bronze ≥20 pts".

## 12 — Γερμανία χάλκινα
OLD:
```
>2<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 4;"
```
NEW:
```
>1<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 4;"
```
Evidence: imo-official results/team/year/1979/: GER rank 3, 235, medals 1 gold 5 silver 1 bronze.

## 12 — Τσεχοσλοβακία χάλκινα
OLD:
```
>7<o:p></o:p></span></div></td>  </tr>
```
NEW:
```
>4<o:p></o:p></span></div></td>  </tr>
```
Evidence: imo-official results/team/year/1979/: CZS rank 7, 178, medals 1 0 4.

## 12 — ΗΠΑ Π5/Π6 αντεστραμμένα
OLD:
```
>38<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35">   <div class="MsoNormal">52<
```
NEW:
```
>52<o:p></o:p></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35">   <div class="MsoNormal">38<
```
Evidence: imo-official results/team/year/1979/: USA [9, 40, 32, 28, 52, 38] 199.

## 12 — Γιουγκοσλαβία σύνολο
OLD:
```
>168<
```
NEW:
```
>172<
```
Evidence: imo-official results/team/year/1979/: YUG rank 9 [26, 35, 15, 35, 30, 31] 172; computed 26+35+15+35+30+31 = 172.

## 13 — Γερμανία μετάλλια 1978 (1/2)
OLD:
```
νία (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6pt;" valign="top" width="61"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">0<
```
NEW:
```
νία (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 45.6pt;" valign="top" width="61"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">1<
```
Evidence: imo-official results/team/year/1978/: GER rank 6, 184, medals 1 gold 0 silver 3 bronze.

## 13 — Γερμανία μετάλλια 1978 (2/2)
OLD:
```
>1<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.1pt;" valign="top" width="72"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">3<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 7;"> 
```
NEW:
```
>0<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 54.1pt;" valign="top" width="72"><div align="center" class="MsoNormal" style="text-align: center;"><span style="font-family: Sylfaen, serif;">3<o:p></o:p></span></div></td>  </tr>
<tr style="mso-yfti-irow: 7;"> 
```
Evidence: imo-official results/team/year/1978/: GER rank 6, 184, medals 1 gold 0 silver 3 bronze.

## 13 — Βιετνάμ: βαθμολογία ανά πρόβλημα
OLD:
```
Βιετνάμ (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">45<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">20<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">45<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">36<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">45<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">12<
```
NEW:
```
Βιετνάμ (8)<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">45<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">37<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">15<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">40<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">48<o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-left: none; border-right: solid windowtext 1.0pt; border-top: none; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt 0cm 5.4pt; width: 25.95pt;" valign="top" width="35"><div align="center" class="MsoNormal" style="mso-element-anchor-horizontal: page; mso-element-anchor-vertical: paragraph; mso-element-frame-hspace: 9.0pt; mso-element-left: 107.15pt; mso-element-top: 8.85pt; mso-element-wrap: around; mso-element: frame; mso-height-rule: exactly; text-align: center;"><span style="font-family: Sylfaen, serif;">15<
```
Evidence: The post's VNM row 45 20 45 36 45 12 sums to 203 ≠ 200 (it copies the UK row). Leaders' report https://imo-register.org.uk/1978-report-ms.html (Mathematical Spectrum 11): "Vietnam 45 37 15 40 48 15 200 2 6"; computed 45+37+15+40+48+15 = 200; the same table confirms the post's other rows (e.g. "Romania 46 27 40 40 48 36 237", "Great Britain 43 20 45 36 45 12 201").

## 13 — Μέγιστη βαθμολογία ανά πρόβλημα 1978 (1/2)
OLD:
```
;</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">6</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;"> </span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">+</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;"> </span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">6<
```
NEW:
```
;</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">6</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;"> </span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">+</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;"> </span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">7<
```
Evidence: imo-register 1978 report: "Maximum 48 56 64 40 48 64 320" for teams of 8 → per contestant 6, 7, 8, 5, 6, 8 (computed /8), total 40.

## 13 — Μέγιστη βαθμολογία ανά πρόβλημα 1978 (2/2)
OLD:
```
8</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;"> </span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">+</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;"> </span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">6<
```
NEW:
```
8</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;"> </span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">+</span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;"> </span><span lang="EN-GB" style="font-family: 'Segoe UI', sans-serif;">5<
```
Evidence: imo-register 1978 report: "Maximum 48 56 64 40 48 64 320" for teams of 8 → per contestant 6, 7, 8, 5, 6, 8 (computed /8), total 40.

## 15 — Όνομα χώρας αντί «2643188» #1
OLD:
```
>2643188<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
NEW:
```
>ΗΠΑ (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «2643188» #2
OLD:
```
>2643188<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
NEW:
```
>ΗΠΑ (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «655174» #1
OLD:
```
>655174<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
NEW:
```
>Βουλγαρία (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «655174» #2
OLD:
```
>655174<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
NEW:
```
>Βουλγαρία (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «855167» #1
OLD:
```
>855167<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
NEW:
```
>Αυστρία (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «855167» #2
OLD:
```
>855167<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
NEW:
```
>Αυστρία (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «2242165» #1
OLD:
```
>2242165<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
NEW:
```
>Γαλλία (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «2242165» #2
OLD:
```
>2242165<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
NEW:
```
>Γαλλία (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «853160» #1
OLD:
```
>853160<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
NEW:
```
>Ουγγαρία (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «853160» #2
OLD:
```
>853160<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
NEW:
```
>Ουγγαρία (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «1231142» #1
OLD:
```
>1231142<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
NEW:
```
>Λαϊκή Δημοκρατία της Γερμανίας (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 45.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 15 — Όνομα χώρας αντί «1231142» #2
OLD:
```
>1231142<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
NEW:
```
>Λαϊκή Δημοκρατία της Γερμανίας (8)<span style="font-family: &quot;Sylfaen&quot;,&quot;serif&quot;;"><o:p></o:p></span></div></td>   <td style="border-bottom: solid windowtext 1.0pt; border-color: currentcolor windowtext windowtext currentcolor; border-left: none; border-right: solid windowtext 1.0pt; border-style: none solid solid none; border-top: none; border-width: medium 1pt 1pt medium; mso-border-alt: solid windowtext .5pt; mso-border-left-alt: solid windowtext .5pt; mso-border-top-alt: solid windowtext .5pt; padding: 0cm 5.4pt; width: 25.
```
Evidence: imo-official results/team/year/1976/: ranks 3–8 = USA 188 (1 4 1), BGR 174 (0 2 6), AUT 167 (1 2 5), FRA 165 (1 3 1), HUN 160 (0 3 4), GDR 143 (0 2 3), all teamSize 8. The cells contain stray digits (e.g. «2643188» = Π5 26, Π6 43, total 188 of the USA row) instead of the country name.

## 16 — Όριο χρυσού 1975
OLD:
```
≥ 38
```
NEW:
```
≥ 39
```
Evidence: imo-official editions/1975: "8 Gold ≥39 pts 25 Silver ≥32 pts 36 Bronze ≥23 pts".

## 16 — Όριο χάλκινου 1975
OLD:
```
≥ 25
```
NEW:
```
≥ 23
```
Evidence: imo-official editions/1975: "36 Bronze ≥23 pts".

## 16 — Νέες συμμετοχές 1975: Ελλάδα
OLD:
```
Νέες συμμετοχές χωρών :&nbsp; 
```
NEW:
```
Νέες συμμετοχές χωρών : Ελλάδα 
```
Evidence: Computed from imo-official team pages 1959–1975: the only first appearance in 1975 is HEL.

## TITLE 0: 🏅 Διαγωνισμοί: 33η IMO 1992
## TITLE 1: 🏅 Διαγωνισμοί: 32η IMO 1991
## TITLE 2: 🏅 Διαγωνισμοί: 31η IMO 1990
## TITLE 3: 🏅 Διαγωνισμοί: 30η IMO 1989
## TITLE 4: 🏅 Διαγωνισμοί: 29η IMO 1988
## TITLE 5: 🏅 Διαγωνισμοί: 28η IMO 1987
(ordinal: imo-official editions/1987 header "28th IMO 1987"; 1980 not held, so 1987 = 1987−1959 = 28th; also Greek «ΙΜΟ» → Latin)
## TITLE 6: 🏅 Διαγωνισμοί: 27η IMO 1986
## TITLE 8: 🏅 Διαγωνισμοί: 25η IMO 1984
## TITLE 10: 🏅 Διαγωνισμοί: 23η IMO 1982
## TITLE 11: 🏅 Διαγωνισμοί: 22η IMO 1981
(All other ordinals 0–16 checked correct: 33η 1992 … 21η 1979, 20η 1978 … 17η 1975. Titles 9 (94 chars) and 15 (87 chars) are within 100. No author names in titles.)

## UNVERIFIED
- #16 (1975) UK row: post 45 49 24 47 30 44 = 239; imo-official team page and the UK individual rows give [45, 51, 24, 47, 30, 44] = 241, but the UK deputy leader's report (imo-register 1975-report-ms) gives UK scores "40, 40, 36, 32, 25, 24, 23, 19" (= 239) and "19 points behind the Hungarian winners" (258−239). Sources conflict → not changed.
- #15 (1976) East Germany row: post 26 18 28 27 12 31 = 142 agrees with the 1976 leaders' report ("East Germany 26 18 28 27 12 31 142"); imo-official team page and the sum of GDR individual rows give [26, 18, 28, 28, 12, 31] = 143. Conflict → not changed. (France row: report prints 21 31 27 22 22 42, but imo-official team + individual sums give 21 31 30 19 22 42 = post → kept.)
- #11 (1981): per-problem team scores (except Austria, Canada, Netherlands) and the Greek row 11 4 5 14 29 41 = 104 cannot be checked: imo-official has placeholder per-problem data (e.g. USA [28,28,28,28,28,28]) and no individual Greek scores; imo-register has no 1981 report (404). Totals, ranks, medals verified OK.
- #9 (1983): per-problem scores (blank in post except Netherlands) not on imo-official except CZS [28, 24, 29, 35, 21, 5] = 142 (could be filled in); no 1983 imo-register report.
- #12 (1979): the line "? + ? + ? + ? + ? + ? = 40" — per-problem maxima not found (imo-official problem page not parsed; 1979 imo-register report gives no per-problem points). Greek leader (imo-official: I. Merminghis / Th. Exarchakos) not mentioned in the post.
- Presidents of the Leaders' Jury (all posts) are not on imo-official; #0 has "?????", #16 is empty; spellings like «A. Csaszor» (#10), «V. Dajovic» (#14), «Jon Cuculescu» (#13), «M. Himenez Poso» (#5) could not be confirmed.
- #1 (1991): post 56 countries / 318 contestants matches the team page (56 teams, Σ teamSize = 318) but editions/1991 says "55 Countries 312 Contestants" — internal inconsistency at imo-official, left as is.
- Rank(%) values in #0 and #2/#7 were recomputed with the post's own formula; imo-official's current relRank uses another formula (e.g. 1992 Terzoudi 0.4752), so the whole column is a post-specific metric.
- Minor notes (no fix proposed): #0 the top-10 omits France (tied 10th with Vietnam, 139, 1 3 1); #0 «Commonwealth of Independent States» could be written «Κοινοπολιτεία Ανεξάρτητων Κρατών»; #4, #5, #6, #7 the «Σύνολο» cell of the Greek individual table is empty (official team totals 65, 111, 63, 69); #9 title promises «η ελληνική συμμετοχή» but only the team row is given (imo-official 1983/HEL lists S. Garoufalidis 25 bronze, G. Panagopoulos 25 bronze, E. Anagnostou 16 bronze, E. Tambakis 12, G. Pappas 10, K. Efthimiou 8).

## DRAFT
None required after the fixes above (the only non-source-fixable items are listed under UNVERIFIED). If the owner prefers not to apply the 4.2 KB OLD for #13, then «## DRAFT 13» — reason: Vietnam per-problem row is a copy of the UK row (sum 203 ≠ total 200) and the max-points line is wrong.

## DUP
No duplicates: no other post in mo1–mo13/ta/etc. covers the IMO results of any year 1975–1992 (title grep for «IMO <year>», «<n>η Διεθνής»); the only overlap is the summary table mo13#20 (Greece 1975–2010), which is a different, aggregated post.

## DESC
- 0: Η 33η IMO 1992 στη Μόσχα: γενικά στοιχεία, μετάλλια, βαθμολογίες των κορυφαίων χωρών και αναλυτικά αποτελέσματα της ελληνικής ομάδας.
- 1: Η 32η IMO 1991 στη Σιγκτούνα της Σουηδίας: στοιχεία, όρια μεταλλίων, οι 10 πρώτες χώρες και οι επιδόσεις των Ελλήνων μαθητών.
- 2: Η 31η IMO 1990 στο Πεκίνο: όρια μεταλλίων, κατάταξη των 10 πρώτων χωρών και η βαθμολογία κάθε μέλους της ελληνικής ομάδας.
- 3: Η 30η IMO 1989 στο Μπραουνσβάιχ: η ελληνική ομάδα με ένα αργυρό και τρία χάλκινα μετάλλια, 20ή θέση και αναλυτικοί πίνακες.
- 4: Η 29η IMO 1988 στην Καμπέρα: γενικά στοιχεία, νέες χώρες, οι 10 πρώτες ομάδες και η βαθμολογία των Ελλήνων ανά πρόβλημα.
- 5: Η 28η IMO 1987 στην Αβάνα: τέσσερα χάλκινα μετάλλια για την Ελλάδα, όρια μεταλλίων και βαθμολογίες των κορυφαίων χωρών.
- 6: Η 27η IMO 1986 στη Βαρσοβία: όρια μεταλλίων, οι 10 πρώτες χώρες και αναλυτικά αποτελέσματα της ελληνικής ομάδας με δύο χάλκινα.
- 7: Η 26η IMO 1985 στη Φινλανδία: ένα αργυρό και ένα χάλκινο για την Ελλάδα, κατάταξη χωρών και βαθμολογίες ανά πρόβλημα.
- 8: Η 25η IMO 1984 στην Πράγα: γενικά στοιχεία, οι 10 πρώτες χώρες και η ελληνική ομάδα με το αργυρό μετάλλιο του Α. Μελά.
- 9: Η 24η IMO 1983 στο Παρίσι: όρια μεταλλίων, μετάλλια των 10 πρώτων χωρών και η 17η θέση της Ελλάδας με τρία χάλκινα.
- 10: Η 23η IMO 1982 στη Βουδαπέστη με ομάδες τεσσάρων μαθητών: όρια μεταλλίων, κορυφαίες χώρες και η επίδοση της Ελλάδας.
- 11: Η 22η IMO 1981 στην Ουάσινγκτον: στοιχεία της διοργάνωσης, οι 10 πρώτες ομάδες και η βαθμολογία της Ελλάδας ανά πρόβλημα.
- 12: Η 21η Διεθνής Μαθηματική Ολυμπιάδα 1979 στο Λονδίνο: όρια μεταλλίων, οι 10 πρώτες χώρες και η επίδοση της Ελλάδας.
- 13: Η 20ή Διεθνής Μαθηματική Ολυμπιάδα 1978 στο Βουκουρέστι, χωρίς ελληνική συμμετοχή: όρια μεταλλίων και οι 8 πρώτες χώρες.
- 14: Η 19η Διεθνής Μαθηματική Ολυμπιάδα 1977 στο Βελιγράδι, χωρίς ελληνική συμμετοχή: όρια μεταλλίων και κατάταξη χωρών.
- 15: Η 18η Διεθνής Μαθηματική Ολυμπιάδα 1976 στο Λιντς της Αυστρίας: μετάλλια, βαθμολογίες χωρών και η 17η θέση της Ελλάδας.
- 16: Η 17η Διεθνής Μαθηματική Ολυμπιάδα 1975 στο Μπουργκάς, η πρώτη ελληνική συμμετοχή: όρια μεταλλίων και βαθμολογίες ομάδων.
