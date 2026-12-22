# md2 report — group AB (posts 0–24)

Computations: /tmp/claude-0/s/436192197584/scratchpad/md2AB_solve.py (output in md2AB_solve.out). Every problem was re-solved. None of the problem posts in this group shows a solution or an answer key, so the checks below confirm only that each statement is well-posed and that its answer appears among the choices:
#0 perimeter 15 | #2 19 parts water (2% target) | #3 digit 9 | #4 60 t | #5 holds (no counterexample, exponents 0–11) | #6 192, n·2^(n−1) | #8/#9 50/99 (B) | #10 7^3 (C) | #12 abc=106 → 38 (D) | #13 N=7223 → 3 (B) | #14 log₇a₂₀₁₉ = log₂2019 ≈ 10.979 → 11 (D) | #15 99/28 → 127 | #16 81/256 (B) | #18 (D) is the wrong relation | #21 83 | #22 R+R′D (A) | #24 22/3.

## 1 — Náboj: audience wording (secondary school, not only Λύκειο)
OLD:
```
είναι ένας διεθνής μαθηματικός διαγωνισμός για μαθητές Λυκείου, που διεξάγεται
```
NEW:
```
είναι ένας διεθνής ομαδικός μαθηματικός διαγωνισμός για μαθητές της δευτεροβάθμιας εκπαίδευσης, που διεξάγεται
```
Evidence: math.naboj.org/gb/en/: "The Senior category is open to any team consisting of secondary school students (preferably S5 and S6)… Since 2005, Náboj Math has been taking place in multiple countries simultaneously."

## 1 — Duplicate intro paragraph (same text twice); remove the second copy
OLD:
```
<p style="text-align: justify;">
Ο <strong>Náboj Math</strong> είναι ένας διεθνής μαθηματικός διαγωνισμός για μαθητές Λυκείου, 
που διεξάγεται ταυτόχρονα σε πολλές χώρες κάθε χρόνο. 
Στον επίσημο ιστότοπο μπορείτε να βρείτε προβλήματα και λύσεις όλων των ετών, από το 2005 έως το 2025.
</p>
```
NEW:
```

```
Evidence: The first paragraph of the post already says the same thing ("…μπορεί κανείς να βρει τα προβλήματα και τις λύσεις όλων των ετών, από το 2005 μέχρι σήμερα"). count==1 verified.

## 1 — Add 2026 (archive id 29) so the post supersedes md1#23
OLD:
```
<a href="https://math.naboj.org/gb/en/archive/28/problems/" style="background: rgb(42, 157, 143); border-radius: 6px; color: white; font-weight: bold; padding: 10px 20px; text-decoration: none;" target="_blank">2025</a>
```
NEW:
```
<a href="https://math.naboj.org/gb/en/archive/29/problems/" style="background: rgb(141, 153, 174); border-radius: 6px; color: white; font-weight: bold; padding: 10px 20px; text-decoration: none;" target="_blank">2026</a>
  <a href="https://math.naboj.org/gb/en/archive/28/problems/" style="background: rgb(42, 157, 143); border-radius: 6px; color: white; font-weight: bold; padding: 10px 20px; text-decoration: none;" target="_blank">2025</a>
```
Evidence: curl math.naboj.org/gb/en/archive/N/problems/ for N=8…29: every link returns 200, and the page shows "Náboj Math <year>" with N=8→2005 … N=28→2025 and N=29→2026. All 21 existing year links are correct.

## 3 — The text stops before the number (the formula is only in the image)
OLD:
```
του αριθμού&nbsp;</div>
```
NEW:
```
του αριθμού $(\sqrt{2}+\sqrt{3})^{10^9}$;</div>
```
Evidence: The image 3_00 shows only "(√2+√3)^{10^9}". Computation: with y=5−2√6, (√2+√3)^{10^9} = N − y^{5·10^8}, where N is an integer and log10(y^{5·10^8}) ≈ −4.98·10^8. So the first decimal digit is 9.

## 7 — AI artifact
OLD:
```
Access may require University login. :contentReference[oaicite:4]{index=4}
```
NEW:
```
Access may require University login.
```
Evidence: leftover ChatGPT citation token. (See DEAD 7 below for the post as a whole.)

## 8 — Leftover KaTeX HTML shows "m" twice ("mm")
OLD:
```
<span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">m</span></span></span>
```
NEW:
```

```
Evidence: The text dump of #8 reads "τους πραγματικούς mmm". Post #9 has the identical sentence without this span and reads "mm" (MathML plus annotation only). count==1.

## 11 — Add the BMT 2025 archive (it exists now)
OLD:
```
<li><a href="https://berkeley.mt/archives/bmmt-2025/">
```
NEW:
```
<li><a href="https://berkeley.mt/archives/bmt-2025/">BMT 2025 — Archive</a></li>
    <li><a href="https://berkeley.mt/archives/bmmt-2025/">
```
Evidence: berkeley.mt/archives/ lists "2025 Nov 8 BMT 2025 Archive; Jun 7 BmMT 2025 Online Archive; Apr 12 BmMT 2025 Archive". All 27 existing berkeley.mt links return 200 (a fake slug returns 404, so the 200s are real pages). Optional: the seasons "BMT (Φθινόπωρο), BmMT (Άνοιξη)" hold only from 2020 on. In 2012–2019 the archive shows BMT in Mar/Apr and BmMT in Nov.

## 12 — Typo
OLD:
```
μετρτής
```
NEW:
```
μετρητής
```
Evidence: spelling. The answer was checked: abc=106 → 601 after 9 h; 2a²+b²+c²=38 (D).

## 13 — Genitive case
OLD:
```
η ακολουθία του Τιμόθεος έχει
```
NEW:
```
η ακολουθία του Τιμόθεου έχει
```
Evidence: grammar. Checked: N=7223, so the units digit is 3 (B); L(55)=5 matches the post's example.

## 14 — Option (D) spacing and source
OLD:
```
(D)&nbsp; &nbsp; &nbsp; &nbsp; 11
```
NEW:
```
(D) 11
```
Evidence: Cosmetic fix; the other options are written "(X) n". log₇(a₂₀₁₉)=10.9794… (= log₂2019), so the answer is (D) 11.

## 14 — Source: problem number
OLD:
```
<b>2019 AMC 12A</b>
```
NEW:
```
<b>2019 AMC 12A, Πρόβλημα 23</b>
```
Evidence: WebSearch result "2019 AMC 12A Problems/Problem 23" (wiki.artofproblemsolving.com, live.poshenloh.com/past-contests/amc12/2019A/problem/23), answer (D) 11.

## 15 — Dead internal link (404) → label page of the author
OLD:
```
<a href="https://www.eisatopon.gr/2012/03/blog-post_3582.html">κ. Κ. Δόρτσιου</a>
```
NEW:
```
<a href="https://www.eisatopon.gr/search/label/%CE%9A%CF%8E%CF%83%CF%84%CE%B1%CF%82%20%CE%94%CF%8C%CF%81%CF%84%CF%83%CE%B9%CE%BF%CF%82">κ. Κ. Δόρτσιου</a>
```
Evidence: The old URL returns 404. It is not in the Blogger feed for 2012-03 (150 posts listed); it was the g82 post «Τα Μαθηματικά των Αρχαίων Ελλήνων» (Δόρτσιος), which has since been removed. The label page returns 200, and posts carry the label 'Κώστας Δόρτσιος' (e.g. the memorial post 2026/11/blog-post_14.html). Batches g12/g14 already use the same label link. Answer checked: rᵢ=33/4, rₒ=33/7, difference 99/28, m+n=127. The Drive and GeoGebra links return 200.

## 18 — Article and missing space
OLD:
```
ένα&nbsp;<b>δεκαδικό
```
NEW:
```
έναν&nbsp;<b>δεκαδικό
```
Evidence: grammar (masculine accusative «έναν … αριθμό»).

## 18 — Missing space after the full stop
OLD:
```
περιοδικό αριθμό</b>.Αν το  P
```
NEW:
```
περιοδικό αριθμό</b>. Αν το P
```
Evidence: typography. Check: for D=0.12(345), 10^r(10^s−1)D = 12333 = PQ−P, while Q(P−1) = 3795, so (D) is the wrong relation.

## 19 — ARML is a national (US) competition, not international
OLD:
```
διεθνείς μαθηματικούς διαγωνισμούς
```
NEW:
```
μαθηματικούς διαγωνισμούς των ΗΠΑ
```
Evidence: Wikipedia raw "American_Regions_Mathematics_League": "is an annual, national high school mathematics team competition held simultaneously at five locations in the United States". The NYC claim is consistent: the team-results table shows "New York City A" with 12 wins, the most.

## 23 — Competition name (the "V" stands for Vietnam)
OLD:
```
International Mathematics Competition (VIMC 2025)
```
NEW:
```
Vietnam International Mathematics Competition (VIMC 2025)
```
Evidence: The banner in image 23_00 reads "The 25th Vietnam International Mathematics Competition – VIMC 2025, 14–19.08.2025". udn.vn: "UD-VKU hosted the 25th Vietnam International Mathematical Competition (VIMC 2025)" (Da Nang).

## 23 — Double «ήταν» (copied from source)
OLD:
```
Επικεφαλής της αποστολής ήταν τα μέλη του Συμβουλίου της Κυπριακής Μαθηματικής Εταιρείας (ΚΥΜΕ) ήταν οι
```
NEW:
```
Επικεφαλής της αποστολής ήταν τα μέλη του Συμβουλίου της Κυπριακής Μαθηματικής Εταιρείας (ΚΥΜΕ)
```
Evidence: syntax. The names and medals match the philenews article of 19 Aug 2025 word for word: 1 silver (Βουρμάς), 2 bronze (Αριστοδήμου, Chudnovska), 3 honourable mentions, and team silver for Keystage III. The counts agree.

## 23 — Accent
OLD:
```
όμιλο μας
```
NEW:
```
όμιλό μας
```
Evidence: Greek rule for the enclitic accent.

## 24 — "χρυσούς Ολυμπιονίκες" is wrong wording for Gold Award winners
OLD:
```
χρυσούς Ολυμπιονίκες</span>
```
NEW:
```
νικητές του Χρυσού Βραβείου</span>
```
Evidence: The 2022 rules (repost at wwwdontmesswith6a.blogspot.com/2022/03/2022-alibaba-global-math-competition.html) say "Gold Award (4 winners) with 40,000 USD each". The amount is correct.

## 24 — Unsupported claim about participants
OLD:
```
Αν και οι περισσότεροι συμμετέχοντες είναι 
```
NEW:
```
Αν και στον διαγωνισμό συμμετέχουν και 
```
Evidence: The same 2022 rules say the competition "is open to math enthusiasts all over the world". News reports speak of tens of thousands of entrants. No source says most entrants are professional mathematicians or IMO medalists. (The new sentence then reads «…συμμετέχουν και επαγγελματίες μαθηματικοί ή πρώην Ολυμπιονίκες του IMO, ο προκριματικός γύρος είναι ανοιχτός σε όλους…».) Answer to the problem: 22/3 ≈ 7.33 boxes (exact Markov computation). The post gives no answer.

## TITLE 0: Ισόπλευρο τρίγωνο, συμμετρία και μετατόπιση κατά 9: βρείτε την περίμετρο
## TITLE 2: Αφαλάτωση με ξίδι: πόσο νερό χρειάζεται αν έχουμε διάλυμα 40% αντί για 10%;
(The current title «Μετατρέψετε 40% σε 10%» does not match the question. The target is 1 part of 10% in 5 parts, i.e. 2%. From 40% that needs 19 parts water, whereas diluting to 10% would need 3.)
## TITLE 3: Πρώτο δεκαδικό ψηφίο του (√2+√3) υψωμένου στη 10^9
(The current title is part English, "...billionth power!".)
## TITLE 17: Putnam Exam 1999 Problem A1 – Math Contest Challenge
(The current title has a Greek capital Alpha (U+0391) in "Α1". The official statement was checked against kskedlaya.org/putnam-archive/1999.pdf: "A–1 Find polynomials f(x), g(x), and h(x), if they exist, such that for all x, |f(x)| − |g(x)| + h(x) = −1 if x < −1; 3x+2 if −1 ≤ x ≤ 0; −2x+2 if x > 0." It matches the post: year 1999, problem A1.)

## IMG 3
The image shows only the expression. Add this under it (or use the fix above): $(\sqrt{2}+\sqrt{3})^{10^9}$

## IMG 5
The image shows only the equation, which is already in the text ($$2^{a}+2^{b}=2^{c}+2^{d}$$). No action is needed.

## IMG 18
The image is a Disney cartoon character (Chip 'n' Dale), decorative and possibly copyrighted. Consider replacing it.

## DEAD 7
Bath University "past exam papers by year": the post offers nothing that readers can open.
- The "per-year" links are the same unit-code query (Analysis 1 appears for 3 years). bath.ac.uk ignores the query and serves the landing page, which says: "The contents of this database are restricted to University students and staff only."
- The year structure, and "often include solutions", have no source (made-up content). The post also contains a ChatGPT artifact (":contentReference[oaicite:4]{index=4}") and unfinished HTML comments ("Συμπληρώστε τα υπόλοιπα").
- It is in English, and these are university course exams, not a «Μαθηματικοί διαγωνισμοί» topic.
- The index link returns 403 to curl (a bot block). Wayback has a snapshot from 2025-09-01, but its content was not reachable from here (egress policy).

## DRAFT 19
ARML archive post: three of the four "archive" links (ARML Problems & Solutions 2009–2014, NYSML & ARML Contests 1973–1985, NYSML Problems 2011–2019) are `<a>` tags with no href. They are ChatGPT-pasted anchors (class "decorated-link cursor-pointer") with inline ChatGPT SVG arrow icons. So the "1973–2024" archive promised in the title does not exist; only the NYC Math Team Archive link (200) works.
- Real sources would need to be found and linked: arml.com redirects to arml3.com, and its old past_contests page shows only registration text.
- Remove the four inline `<svg>` icons.
- Unverified claim: teams from Canada and Taiwan. The Wikipedia article mentions neither.

## DUP 8 9
The two posts have the same lattice-points problem (AMC: y=mx+2, 0<x≤100, max a = 50/99) with identical text and choices. KEEP 8, DELETE 9.
- #8 has the complete and correct title («Ευθεία … μέγιστη τιμή του a;») and a meaningful slug (a.html).
- #9's title is cut off («…ποια είναι η μέγιστη τιμή») and uses «Γραμμή», with the generic slug blog-post.html.
- #8's only defect (the duplicated "m") is fixed above.

## DUP 1 md1#23
Náboj 2005–2025 (#1) vs md1#23 «Náboj Math: Όλα τα Θέματα & Λύσεις (2005–2026)» (md1/3039242134869442606, 2026/04/naboj-math-20052026.html). md1#23 lists only 2019–2026, and every card links to the generic https://math.naboj.org/archive. #1 has working direct links for every year 2005–2025. After the "Add 2026" fix above, #1 contains everything md1#23 has except the contest dates.
KEEP 1, DELETE md1#23. Optionally move md1#23's dates into #1. If #1 is kept, set its title to «Náboj Math: Όλα τα Αρχεία Προβλημάτων & Λύσεων (2005–2026)» and change the h2 «(2005–2025)» to «(2005–2026)».

## UNVERIFIED
- 24: "ο προκριματικός γύρος … επιτρέπει τη χρήση προγραμματισμού". Searched Alibaba/alizila/PKU pages and the 2022 rules repost. They describe an "online open-book" qualifier but say nothing explicit about programming. The Medium source returns 403.
- 24: whether the tiger problem is from the 2022 qualifying round. A Medium article titled "Counting Tigers in the 2022 Alibaba Global Mathematics Competition" was found, but its content returns 403.
- 19: participation of Canada and Taiwan in ARML (not in Wikipedia; arml.com was not usable).
- 20: «Πυθαγόρας – σύγχρονος διαγωνισμός πολλαπλής επιλογής»: the organiser could not be identified. The other EME facts check out: «Παιχνίδι και Μαθηματικά» is for Ε΄ and ΣΤ΄ Δημοτικού, within «ο μικρός Ευκλείδης» (hms.gr announcements for the 12th, 19th and 20th competitions).

## Other checks (no action)
- Duplicate search across batches/*/*.json for every problem (lattice mx+2, 7^5, odometer 55, Τιμόθεος, ♡/♢, torus 11, 16-litre radiator, Putnam 1999 A1, PQQQ, (5,5) path, DD′, VIMC, Alibaba, (√2+√3)^10^9, ethanol/mercury ship, 2^a+2^b, binary 0–63, vinegar 40%/10%, triangle shifted by 9) found no other post with the same problem.
- #11 and #1 contain Blogger auto "google.com/search?…bbid" links. Earlier batches kept these, so they were left as is.
- #20: not duplicated anywhere (only a 2012 event notice in mo11 mentions «χαρισματικότητα»).

## DESC
- 0: Ισόπλευρο τρίγωνο ABC πάνω στον άξονα x, συμμετρία ως προς τον y και μετατόπιση κατά 9: από την κοινή περιοχή πλευράς 1 βρίσκουμε την περίμετρο.
- 1: Σύνδεσμοι προς τα επίσημα αρχεία προβλημάτων και λύσεων του διεθνούς ομαδικού διαγωνισμού Náboj Math, ένας για κάθε έτος από το 2005.
- 2: Μείγμα αφαλάτωσης για μηχανή καφέ: πόσα μέρη νερού χρειάζονται με διάλυμα ξιδιού 40% για να πετύχουμε τη συγκέντρωση της συνταγής με ξίδι 10%;
- 3: Ποιο είναι το πρώτο ψηφίο μετά την υποδιαστολή του αριθμού (√2+√3) υψωμένου στη δύναμη 10^9; Ένα κλασικό πρόβλημα με συζυγείς ριζικές παραστάσεις.
- 4: Πλοίο μεταφέρει αιθανόλη, πετρέλαιο και υδράργυρο με όρια χωρητικότητας· από τα 85 τόνους του πρώτου ταξιδιού βρίσκουμε το φορτίο της επιστροφής.
- 5: Να αποδειχθεί ότι αν 2^a+2^b=2^c+2^d για φυσικούς αριθμούς a, b, c, d, τότε a+b=c+d, με χρήση της μοναδικότητας της δυαδικής γραφής.
- 6: Πόσοι άσσοι χρειάζονται για να γραφούν σε δυαδική μορφή όλοι οι ακέραιοι από 0 έως 63 και, γενικά, από 0 έως 2^n−1;
- 8: Η ευθεία y=mx+2 δεν περνά από σημείο πλέγματος με 0<x≤100 για κάθε m με 1/2<m<a: ποια είναι η μέγιστη τιμή του a; Πρόβλημα πολλαπλής επιλογής.
- 9: Η ευθεία y=mx+2 δεν περνά από σημείο πλέγματος με 0<x≤100 για όλα τα m με 1/2<m<a: ποια είναι η μέγιστη δυνατή τιμή του a;
- 10: Το άθροισμα 49 διαδοχικών ακεραίων είναι 7^5. Ποια είναι η διάμεσός τους; Σύντομο πρόβλημα πολλαπλής επιλογής με δυνάμεις του 7.
- 11: Σύνδεσμοι προς τα αρχεία του Berkeley Math Tournament (BMT) και του BmMT από το 2012, με προβλήματα και λύσεις σε PDF για όλους τους γύρους.
- 12: Ο μετρητής μιλίων δείχνει abc στην αρχή και cba στο τέλος ενός ταξιδιού με 55 μίλια/ώρα· βρίσκουμε τα ψηφία και την τιμή του 2a²+b²+c².
- 13: Ακολουθία που αφαιρεί κάθε φορά το μεγαλύτερο τέλειο τετράγωνο: ποιο είναι το ψηφίο των μονάδων του μικρότερου n που δίνει ακολουθία 8 αριθμών;
- 14: Πρόβλημα του AMC 12A 2019 με τις πράξεις ♢ και ♡ που ορίζονται με λογαρίθμους βάσης 7 και ζητά τον log₇(a₂₀₁₉) στρογγυλοποιημένο.
- 15: Τόρος με ακτίνες 6 και 3 εφάπτεται εσωτερικά και εξωτερικά σε σφαίρα ακτίνας 11: η διαφορά των ακτίνων των κύκλων επαφής, με λύση και αρχείο GeoGebra.
- 16: Από καλοριφέρ 16 λίτρων με νερό αφαιρούνται τέσσερις φορές 4 λίτρα και αντικαθίστανται με αντιψυκτικό: τι μέρος του τελικού μείγματος είναι νερό;
- 17: Πρόβλημα A1 του διαγωνισμού Putnam 1999: υπάρχουν πολυώνυμα f, g, h ώστε το |f(x)|−|g(x)|+h(x) να δίνει μια συγκεκριμένη κατά τμήματα συνάρτηση;
- 18: Περιοδικός δεκαδικός αριθμός D με μη επαναλαμβανόμενα ψηφία P και περίοδο Q: ποια από τις πέντε προτεινόμενες σχέσεις είναι λανθασμένη;
- 19: Γνωριμία με τον διαγωνισμό ARML των ΗΠΑ, τους γύρους του (Team, Power, Individual, Relay) και συλλογές παλαιών θεμάτων ARML και NYSML.
- 20: Πέντε πρακτικές συμβουλές για γονείς μαθηματικά χαρισματικών παιδιών: ενθάρρυνση, διαγωνισμοί της ΕΜΕ, συνεργασία με το σχολείο, ισορροπία και τεχνολογία.
- 21: Σωματίδιο κινείται από το (0,0) στο (5,5) με βήματα δεξιά, πάνω ή διαγώνια, χωρίς στροφές ορθής γωνίας: πόσες είναι οι διαφορετικές διαδρομές;
- 22: Ο P διαιρείται με τον D με πηλίκο Q και υπόλοιπο R, και ο Q με τον D′: ποιο είναι το υπόλοιπο της διαίρεσης του P με τον DD′;
- 23: Η κυπριακή αποστολή στον διαγωνισμό VIMC 2025 στο Βιετνάμ κατέκτησε αργυρό και χάλκινα μετάλλια, επαίνους και αργυρό στον ομαδικό διαγωνισμό.
- 24: Πρόβλημα πιθανοτήτων από τον προκριματικό γύρο του Alibaba 2022: πόσα κουτιά γάλακτος χρειάζονται κατά μέσο όρο για να συλλεχθεί η φράση 虎虎生威;
