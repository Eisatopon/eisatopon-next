# mo7 group AB (indices 0–24) — fact-check report

Verified: IMO 2023 numbers (#0, #2) against the official imo-official.org pages (editions/2023: 112 countries, 618 contestants; team results 2023; the 618 individual rows parsed to recompute the P6 average 0.2751 and the six full P6 scores; Greece team history for the "4th gold": 2011, 2012, 2017, 2023); BMO 2023 medals (#8) from the results PDF in the post (HEL: 3 SILVER, 3 BRONZE); the Cyprus olympiad number (#11, PDF: «ΚΔ΄ ΚΥΠΡΙΑΚΗ ΜΑΘΗΜΑΤΙΚΗ ΟΛΥΜΠΙΑΔΑ 2023»); the IMO dates table (#19) against imo-official /editions/<year>/ for every year and the Wikipedia list (fixes only where both agree); IMO 2023 statements (#3) against the official Greek and English PDFs; JBMO 2023 P1/P2 (#5) and Singapore 2010 P3 (#4) by computation (brute force; random search for the minimum of the inequality = 3; 2·3·5·7·11·13 = 30030 > 30000); BMO 2023 P2 (#9) by a numerical construction showing that the condition forces ∠B = 90° and that M, D, F are collinear (so «MD» is correct, «MX» would be false). Every latexrender image of #3 (55 distinct / 72 tags), #5 (26 / 30) and #9 (26 / 29) was transcribed and its md5 checked (all VERIFIED except 4 READ in #3). All Drive links were opened (titles listed; only #6 dead); AoPS links 403 = bot block. Every OLD was checked with content.count(OLD)==1 and the fixes of a post do not overlap; apply in any order. In #3 the two latexrender pairs around «and» are replaced together in one fix (those 4 images have no separate block).

## 0 — Κενό μετά το «κ.»
OLD:
```
κ.Σιλουανός
```
NEW:
```
κ. Σιλουανός
```
Evidence: Τυπογραφικό.

## 2 — Αριθμός διαγωνιζομένων 658 → 618
OLD:
```
658 διαγωνιζόμενους
```
NEW:
```
618 διαγωνιζόμενους
```
Evidence: imo-official.org/editions/2023/: «Chiba, Japan · July 2 - 13 112 Countries 618 Contestants»· οι 618 γραμμές των ατομικών αποτελεσμάτων 2023 δίνουν P6 μέσο όρο 0.2750809 και 6 άριστες λύσεις (mo7AB_p6.py: «n 618 P6 mean 0.2750809061488673 P6=7: 6»), άρα ισχύουν τα 0.275 και 6, αλλά όχι τα 658· και η #0 γράφει 618.

## 2 — Μεταγραφή Chiba
OLD:
```
Σίμπα
```
NEW:
```
Τσίμπα
```
Evidence: el.wikipedia «Τσίμπα»: «Η '''Τσίμπα''' ({{lang-ja|千葉市}}, ''Chiba-shi'')…»· en.wikipedia List of IMOs: «[[Chiba (city)|Chiba]] … 2023 ||July 2 – July 13».

## 2 — Αιτιατική
OLD:
```
>Ανάργυρος Φελλούρης</a>
```
NEW:
```
>Ανάργυρο Φελλούρη</a>
```
Evidence: Γραμματική: «τον αρχηγό κ. Ανάργυρο Φελλούρη».

## 2 — Νεκρός σύνδεσμος imo-official (soft-404)
OLD:
```
https://www.imo-official.org/team_r.aspx?code=HEL&amp;year=2023
```
NEW:
```
https://www.imo-official.org/results/team/year/2023/
```
Evidence: Το παλιό URL επιστρέφει σελίδα «Page Not Found The requested page does not exist.»· το νέο (200) περιέχει «Greece HEL 26 145 37 34 12 42 20 0 1 1 3 1 Anargyros Fellouris Silouanos Brazitikos».

## 2 — Σύνδεσμος μέσω facebook-redirect προς νεκρό site
OLD:
```
<a href="https://l.facebook.com/l.php?u=https%3A%2F%2Fimo2023.jp%2Fen%2F%3Ffbclid%3DIwAR3O8yKHgZeafFjpBFmI7sZ4b7nbwtF25jLxXgO3spmsRDjODGFs9DPz47Q&amp;h=AT3BoQhkIOwjOwiFulDe5Uk0PFC24x7RKczeVun0E2JvQXdgTghje0koHIxsrBOmMDzLgCAoA5mqe4VlbtVXCfen5NxIV1yqbazbwYIBJ1pQPPcZIZsyXY5sOMl5QG5UBSUCpFTbxorq88_hJaRQ&amp;__tn__=-UK-R&amp;c[0]=AT3VqfiP2tnNaDkRNGBwoli846Yb5SPxtDRReBAj5THuJvxJV5jrw-DJ1pzbBuOh5Pn1T-AN3sa-FKZQeX2vdO4g4bMFytVRdS4M25HdbUQhQeCMD7EmhO-5ZUcHvaIiy8QjgJvH2sA81hUlsfQnO6ddAu7uS7qGxWQKfeVjacs0lFoEx57bUAZ1hA">https://imo2023.jp/en/</a>
```
NEW:
```
<a href="https://www.imo-official.org/editions/2023/">IMO 2023</a>
```
Evidence: curl https://imo2023.jp/en/ → 000 (καμία απάντηση)· το κείμενο περνούσε από l.facebook.com με fbclid· η επίσημη σελίδα editions/2023 επιστρέφει 200 («Chiba, Japan · July 2 - 13»).

## 3 — P6: «and» → «και» (με τα δύο latexrender)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fed1c42e31ea35890e94ace7d62dbd73.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 66"/> and <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/23adb77097362e4f5e12c46b39d5b75a.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 67"/>
```
NEW:
```
\(CA_1\) και \(AC_1\)
```
Evidence: Αγγλική λέξη μέσα σε ελληνικό κείμενο· οι δύο εικόνες: md5 fed1c42e31ea35890e94ace7d62dbd73 = «CA_1», 23adb77097362e4f5e12c46b39d5b75a = «AC_1» (VERIFIED).

## 3 — P6: «and» → «και» (με τα δύο latexrender)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ed9190d5978d4f75439ace99383e2998.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 69"/> and <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/def337e814bb869a2278979041a73b5a.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 70"/>
```
NEW:
```
οι \(AB_1\) και \(BA_1\)
```
Evidence: Αγγλική λέξη μέσα σε ελληνικό κείμενο· οι δύο εικόνες: md5 ed9190d5978d4f75439ace99383e2998 = «AB_1», def337e814bb869a2278979041a73b5a = «BA_1» (VERIFIED).

## 3 — latexrender εικόνα #1
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 3 — latexrender εικόνα #2
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/30678c42a8887d59c385c1974ba9c189.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 2"/>
```
NEW:
```
\(1=d_1\lt d_2\lt \cdots\lt d_k=n\)
```
Evidence: latexrender md5 30678c42a8887d59c385c1974ba9c189: hashlib.md5('1=d_1<d_2<\\cdots<d_k=n') == hash

## 3 — latexrender εικόνα #3
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d247f594c78d0d2be10fc6d82512cc4e.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 3"/>
```
NEW:
```
\(d_i\)
```
Evidence: latexrender md5 d247f594c78d0d2be10fc6d82512cc4e: hashlib.md5('d_i') == hash

## 3 — latexrender εικόνα #4
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/505443f7f19a5be36e8634f728e261d2.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 4"/>
```
NEW:
```
\(d_{i+1}+d_{i+2}\)
```
Evidence: latexrender md5 505443f7f19a5be36e8634f728e261d2: hashlib.md5('d_{i+1}+d_{i+2}') == hash

## 3 — latexrender εικόνα #5
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2055a283053282cf6bb26870514ceddb.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 5"/>
```
NEW:
```
\(1 \leqslant i \leqslant k-2\).
```
Evidence: latexrender md5 2055a283053282cf6bb26870514ceddb: hashlib.md5('1 \\leqslant i \\leqslant k-2') == hash

## 3 — latexrender εικόνα #6
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 7"/>
```
NEW:
```
\(ABC\)
```
Evidence: latexrender md5 902fbdd2b1df0c4f70b4a5d23525e932: hashlib.md5('ABC') == hash

## 3 — latexrender εικόνα #7
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f2a97ec18a1fd174882dd7cd1b9012f5.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 8"/>
```
NEW:
```
\(AB \lt  AC\)
```
Evidence: latexrender md5 f2a97ec18a1fd174882dd7cd1b9012f5: hashlib.md5('AB < AC') == hash

## 3 — latexrender εικόνα #8
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2e9ef3d6ef62a48d70720728d3e90e31.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 9"/>
```
NEW:
```
\(\Omega\)
```
Evidence: latexrender md5 2e9ef3d6ef62a48d70720728d3e90e31: hashlib.md5('\\Omega') == hash

## 3 — latexrender εικόνα #9
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 10"/>
```
NEW:
```
\(ABC\)
```
Evidence: latexrender md5 902fbdd2b1df0c4f70b4a5d23525e932: hashlib.md5('ABC') == hash

## 3 — latexrender εικόνα #10
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5dbc98dcc983a70728bd082d1a47546e.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 11"/>
```
NEW:
```
\(S\)
```
Evidence: latexrender md5 5dbc98dcc983a70728bd082d1a47546e: hashlib.md5('S') == hash

## 3 — latexrender εικόνα #11
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/834cb54b61bbed9d4296c995e4c5d8b2.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 12"/>
```
NEW:
```
\(CB\)
```
Evidence: latexrender md5 834cb54b61bbed9d4296c995e4c5d8b2: hashlib.md5('CB') == hash

## 3 — latexrender εικόνα #12
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2e9ef3d6ef62a48d70720728d3e90e31.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 13"/>
```
NEW:
```
\(\Omega\)
```
Evidence: latexrender md5 2e9ef3d6ef62a48d70720728d3e90e31: hashlib.md5('\\Omega') == hash

## 3 — latexrender εικόνα #13
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 14"/>
```
NEW:
```
\(A\)
```
Evidence: latexrender md5 7fc56270e7a70fa81a5935b72eacbe29: hashlib.md5('A') == hash

## 3 — latexrender εικόνα #14
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 15"/>
```
NEW:
```
\(A\)
```
Evidence: latexrender md5 7fc56270e7a70fa81a5935b72eacbe29: hashlib.md5('A') == hash

## 3 — latexrender εικόνα #15
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 16"/>
```
NEW:
```
\(BC\)
```
Evidence: latexrender md5 f85b7b377112c272bc87f3e73f10508d: hashlib.md5('BC') == hash

## 3 — latexrender εικόνα #16
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9a231c14a3416b1055b8ffb960151aee.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 17"/>
```
NEW:
```
\(BS\)
```
Evidence: latexrender md5 9a231c14a3416b1055b8ffb960151aee: hashlib.md5('BS') == hash

## 3 — latexrender εικόνα #17
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 18"/>
```
NEW:
```
\(D\)
```
Evidence: latexrender md5 f623e75af30e62bbd73d6df5b50bb7b5: hashlib.md5('D') == hash

## 3 — latexrender εικόνα #18
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2e9ef3d6ef62a48d70720728d3e90e31.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 19"/>
```
NEW:
```
\(\Omega\)
```
Evidence: latexrender md5 2e9ef3d6ef62a48d70720728d3e90e31: hashlib.md5('\\Omega') == hash

## 3 — latexrender εικόνα #19
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eecf2323b1f0d66a09f70a39fc93e7c4.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 20"/>
```
NEW:
```
\(E \neq A\)
```
Evidence: latexrender md5 eecf2323b1f0d66a09f70a39fc93e7c4: hashlib.md5('E \\neq A') == hash

## 3 — latexrender εικόνα #20
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 21"/>
```
NEW:
```
\(D\)
```
Evidence: latexrender md5 f623e75af30e62bbd73d6df5b50bb7b5: hashlib.md5('D') == hash

## 3 — latexrender εικόνα #21
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 22"/>
```
NEW:
```
\(BC\)
```
Evidence: latexrender md5 f85b7b377112c272bc87f3e73f10508d: hashlib.md5('BC') == hash

## 3 — latexrender εικόνα #22
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d3dcf429c679f9af82eb9a3b31c4df44.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 23"/>
```
NEW:
```
\(BE\)
```
Evidence: latexrender md5 d3dcf429c679f9af82eb9a3b31c4df44: hashlib.md5('BE') == hash

## 3 — latexrender εικόνα #23
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d20caec3b48a1eef164cb4ca81ba2587.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 24"/>
```
NEW:
```
\(L\)
```
Evidence: latexrender md5 d20caec3b48a1eef164cb4ca81ba2587: hashlib.md5('L') == hash

## 3 — latexrender εικόνα #24
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/46187049a76c83031dd5abad6290a90f.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 25"/>
```
NEW:
```
\(BDL\)
```
Evidence: latexrender md5 46187049a76c83031dd5abad6290a90f: hashlib.md5('BDL') == hash

## 3 — latexrender εικόνα #25
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/260b57b4fdee8c5a001c09b555ccd28d.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 26"/>
```
NEW:
```
\(\omega\)
```
Evidence: latexrender md5 260b57b4fdee8c5a001c09b555ccd28d: hashlib.md5('\\omega') == hash

## 3 — latexrender εικόνα #26
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/260b57b4fdee8c5a001c09b555ccd28d.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 27"/>
```
NEW:
```
\(\omega\)
```
Evidence: latexrender md5 260b57b4fdee8c5a001c09b555ccd28d: hashlib.md5('\\omega') == hash

## 3 — latexrender εικόνα #27
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2e9ef3d6ef62a48d70720728d3e90e31.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 28"/>
```
NEW:
```
\(\Omega\)
```
Evidence: latexrender md5 2e9ef3d6ef62a48d70720728d3e90e31: hashlib.md5('\\Omega') == hash

## 3 — latexrender εικόνα #28
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/421531026336613476b284af0b4202e2.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 29"/>
```
NEW:
```
\(P \neq B\)
```
Evidence: latexrender md5 421531026336613476b284af0b4202e2: hashlib.md5('P \\neq B') == hash

## 3 — latexrender εικόνα #29
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/260b57b4fdee8c5a001c09b555ccd28d.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 30"/>
```
NEW:
```
\(\omega\)
```
Evidence: latexrender md5 260b57b4fdee8c5a001c09b555ccd28d: hashlib.md5('\\omega') == hash

## 3 — latexrender εικόνα #30
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 31"/>
```
NEW:
```
\(P\)
```
Evidence: latexrender md5 44c29edb103a2872f519ad0c9a0fdaaa: hashlib.md5('P') == hash

## 3 — latexrender εικόνα #31
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9a231c14a3416b1055b8ffb960151aee.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 32"/>
```
NEW:
```
\(BS\)
```
Evidence: latexrender md5 9a231c14a3416b1055b8ffb960151aee: hashlib.md5('BS') == hash

## 3 — latexrender εικόνα #32
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b8d7a7847dcba2f1d40731cfeb648e9f.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 33"/>
```
NEW:
```
\(\angle BAC\)
```
Evidence: latexrender md5 b8d7a7847dcba2f1d40731cfeb648e9f: hashlib.md5('\\angle BAC') == hash

## 3 — latexrender εικόνα #33
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5cadcec26f332ce3d7a52bf62c4c1ad5.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 34"/>
```
NEW:
```
\(k\geq 2\)
```
Evidence: latexrender md5 5cadcec26f332ce3d7a52bf62c4c1ad5: hashlib.md5('k\\geq 2') == hash

## 3 — latexrender εικόνα #34
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/63bc9895e4074c262b6580ad46219fc4.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 35"/>
```
NEW:
```
\(a_1, a_2, \ldots\)
```
Evidence: latexrender md5 63bc9895e4074c262b6580ad46219fc4: hashlib.md5('a_1, a_2, \\ldots') == hash

## 3 — latexrender εικόνα #35
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 36"/>
```
NEW:
```
\(P\)
```
Evidence: latexrender md5 44c29edb103a2872f519ad0c9a0fdaaa: hashlib.md5('P') == hash

## 3 — latexrender εικόνα #36
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2a23def5188795c71f75c07bd8ebd9dc.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 37"/>
```
NEW:
```
\(P(x)=x^k+c_{k-1} x^{k-1}+\cdots+c_1 x+c_0\)
```
Evidence: latexrender md5 2a23def5188795c71f75c07bd8ebd9dc: hashlib.md5('P(x)=x^k+c_{k-1} x^{k-1}+\\cdots+c_1 x+c_0') == hash

## 3 — latexrender εικόνα #37
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/706e353d77fc4450b6ffca3594e7e676.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 38"/>
```
NEW:
```
\(c_0, c_1, \ldots, c_{k-1}\)
```
Evidence: latexrender md5 706e353d77fc4450b6ffca3594e7e676: hashlib.md5('c_0, c_1, \\ldots, c_{k-1}') == hash

## 3 — latexrender εικόνα #38
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/197702d9810e37955e7ae250bed635d0.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 39"/>
```
NEW:
```
\(P(a_n)=a_{n+1}a_{n+2}\cdots a_{n+k}\)
```
Evidence: latexrender md5 197702d9810e37955e7ae250bed635d0: hashlib.md5('P(a_n)=a_{n+1}a_{n+2}\\cdots a_{n+k}') ≠ (διαβάστηκε από την εικόνα, READ)

## 3 — latexrender εικόνα #39
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5ba92d284711fc1de42f1d1b8405c1c1.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 40"/>
```
NEW:
```
\(n \geqslant 1\)
```
Evidence: latexrender md5 5ba92d284711fc1de42f1d1b8405c1c1: hashlib.md5('n \\geqslant 1') == hash

## 3 — latexrender εικόνα #40
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0b47919320ffaca2f2db90c70b87985b.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 41"/>
```
NEW:
```
\(x_1,x_2,\dots,x_{2023}\)
```
Evidence: latexrender md5 0b47919320ffaca2f2db90c70b87985b: hashlib.md5('x_1,x_2,\\dots,x_{2023}') == hash

## 3 — latexrender εικόνα #41
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/30043542e5cd98aa1446ee42e151ff15.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 42"/>
```
NEW:
```
\(a_n=\sqrt{(x_1+x_2+\cdots+x_n)\left(\frac{1}{x_1}+\frac{1}{x_2}+\cdots+\frac{1}{x_n}\right)}\)
```
Evidence: latexrender md5 30043542e5cd98aa1446ee42e151ff15: hashlib.md5('a_n=\\sqrt{(x_1+x_2+\\cdots+x_n)\\left(\\frac{1}{x_1}+\\frac{1}{x_2}+\\cdots+\\frac{1}{x_n}\\right)}') ≠ (διαβάστηκε από την εικόνα, READ)

## 3 — latexrender εικόνα #42
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/87949f939620c48e0340f2ab09b62f71.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 43"/>
```
NEW:
```
\(n=1,2,\dots,2023\).
```
Evidence: latexrender md5 87949f939620c48e0340f2ab09b62f71: hashlib.md5('n=1,2,\\dots,2023.') == hash

## 3 — latexrender εικόνα #43
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/463d0fc28fe22a49f618e4a07f9ba224.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 44"/>
```
NEW:
```
\(a_{2023} \geqslant 3034\).
```
Evidence: latexrender md5 463d0fc28fe22a49f618e4a07f9ba224: hashlib.md5('a_{2023} \\geqslant 3034.') == hash

## 3 — latexrender εικόνα #44
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 45"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 3 — latexrender εικόνα #45
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ed1e5e219efa5d49764b32e3dd875cc9.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 46"/>
```
NEW:
```
\(1 + 2 + \dots + n\)
```
Evidence: latexrender md5 ed1e5e219efa5d49764b32e3dd875cc9: hashlib.md5('1 + 2 + \\dots + n') == hash

## 3 — latexrender εικόνα #46
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6f3a2f550c86f8ff083c03a2660d44c7.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 47"/>
```
NEW:
```
\(i=1,2,\ldots,n\)
```
Evidence: latexrender md5 6f3a2f550c86f8ff083c03a2660d44c7: hashlib.md5('i=1,2,\\ldots,n') ≠ (διαβάστηκε από την εικόνα, READ)

## 3 — latexrender εικόνα #47
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fe6c6a9ccf0b3c98cba16683cf63de59.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 48"/>
```
NEW:
```
\(i\)-
```
Evidence: latexrender md5 fe6c6a9ccf0b3c98cba16683cf63de59: hashlib.md5('i-') == hash

## 3 — latexrender εικόνα #48
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/865c0c0b4ab0e063e5caa3387c1a8741.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 49"/>
```
NEW:
```
\(i\)
```
Evidence: latexrender md5 865c0c0b4ab0e063e5caa3387c1a8741: hashlib.md5('i') == hash

## 3 — latexrender εικόνα #49
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 50"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 3 — latexrender εικόνα #50
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 51"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 3 — latexrender εικόνα #51
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 52"/>
```
NEW:
```
\(k\)
```
Evidence: latexrender md5 8ce4b16b22b58894aa86c421e8759df3: hashlib.md5('k') == hash

## 3 — latexrender εικόνα #52
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 53"/>
```
NEW:
```
\(k\)
```
Evidence: latexrender md5 8ce4b16b22b58894aa86c421e8759df3: hashlib.md5('k') == hash

## 3 — latexrender εικόνα #53
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f713080e186baab15f88c1f6008ceb50.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 54"/>
```
NEW:
```
\(n=6\)
```
Evidence: latexrender md5 f713080e186baab15f88c1f6008ceb50: hashlib.md5('n=6') == hash

## 3 — latexrender εικόνα #54
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 56"/>
```
NEW:
```
\(ABC\)
```
Evidence: latexrender md5 902fbdd2b1df0c4f70b4a5d23525e932: hashlib.md5('ABC') == hash

## 3 — latexrender εικόνα #55
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c9c9af9ae45d588b2e981b99152ddbda.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 57"/>
```
NEW:
```
\(A_1,B_1,C_1\)
```
Evidence: latexrender md5 c9c9af9ae45d588b2e981b99152ddbda: hashlib.md5('A_1,B_1,C_1') == hash

## 3 — latexrender εικόνα #56
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 58"/>
```
NEW:
```
\(ABC\)
```
Evidence: latexrender md5 902fbdd2b1df0c4f70b4a5d23525e932: hashlib.md5('ABC') == hash

## 3 — latexrender εικόνα #57
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ae6a73693c3c3c00fe262909cf64735d.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 59"/>
```
NEW:
```
\(BA_1=A_1C\)
```
Evidence: latexrender md5 ae6a73693c3c3c00fe262909cf64735d: hashlib.md5('BA_1=A_1C') == hash

## 3 — latexrender εικόνα #58
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f14e47117f3d51fdcb8eb9f04abf8337.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 60"/>
```
NEW:
```
\(CB_1=B_1A\)
```
Evidence: latexrender md5 f14e47117f3d51fdcb8eb9f04abf8337: hashlib.md5('CB_1=B_1A') == hash

## 3 — latexrender εικόνα #59
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cdb393cb42280624495ab929e0ddd106.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 61"/>
```
NEW:
```
\(AC_1=C_1B\)
```
Evidence: latexrender md5 cdb393cb42280624495ab929e0ddd106: hashlib.md5('AC_1=C_1B') == hash

## 3 — latexrender εικόνα #60
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3f8ec38512e43438813a8b61eeb45fa0.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 62"/>
```
NEW:
```
\(\angle BA_1C+\angle CB_1A+\angle AC_1B=480^\circ\).
```
Evidence: latexrender md5 3f8ec38512e43438813a8b61eeb45fa0: hashlib.md5('\\angle BA_1C+\\angle CB_1A+\\angle AC_1B=480^\\circ') ≠ (διαβάστηκε από την εικόνα, READ)

## 3 — latexrender εικόνα #61
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bb0eae7613103277f5524aca43828b53.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 63"/>
```
NEW:
```
\(BC_1\)
```
Evidence: latexrender md5 bb0eae7613103277f5524aca43828b53: hashlib.md5('BC_1') == hash

## 3 — latexrender εικόνα #62
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dc273b8a0b922cce6b77d9cd5601f54c.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 64"/>
```
NEW:
```
\(CB_1\)
```
Evidence: latexrender md5 dc273b8a0b922cce6b77d9cd5601f54c: hashlib.md5('CB_1') == hash

## 3 — latexrender εικόνα #63
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4ee28a3ba099873f8410d2b2e35a21e2.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 65"/>
```
NEW:
```
\(A_2\),
```
Evidence: latexrender md5 4ee28a3ba099873f8410d2b2e35a21e2: hashlib.md5('A_2,') == hash

## 3 — latexrender εικόνα #66
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f7c8059ef9bc90d528db577621b403b0.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 68"/>
```
NEW:
```
\(B_2\),
```
Evidence: latexrender md5 f7c8059ef9bc90d528db577621b403b0: hashlib.md5('B_2,') == hash

## 3 — latexrender εικόνα #69
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/067e2b8625a01df713301ab7ef22b12d.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 71"/>
```
NEW:
```
\(C_2\).
```
Evidence: latexrender md5 067e2b8625a01df713301ab7ef22b12d: hashlib.md5('C_2.') == hash

## 3 — latexrender εικόνα #70
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/146d093f16146d0ac52f8f219e6128b0.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 72"/>
```
NEW:
```
\(A_1B_1C_1\)
```
Evidence: latexrender md5 146d093f16146d0ac52f8f219e6128b0: hashlib.md5('A_1B_1C_1') == hash

## 3 — latexrender εικόνα #71
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f6d602a76acc723992c88e916ade2c1e.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 73"/>
```
NEW:
```
\(AA_1A_2, BB_1B_2\)
```
Evidence: latexrender md5 f6d602a76acc723992c88e916ade2c1e: hashlib.md5('AA_1A_2, BB_1B_2') == hash

## 3 — latexrender εικόνα #72
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/72b6c5792f60da25b8813b93cbbd875c.png" alt="International Mathematical Olympiad 2023 - ΤΑ ΘΕΜΑΤΑ - Εικόνα 74"/>
```
NEW:
```
\(CC_1C_2\)
```
Evidence: latexrender md5 72b6c5792f60da25b8813b93cbbd875c: hashlib.md5('CC_1C_2') == hash

## 3 — P2: περιττό «γωνίας»
OLD:
```
την εσωτερική διχοτόμο γωνίας της γωνίας 
```
NEW:
```
την εσωτερική διχοτόμο της γωνίας 
```
Evidence: Επίσημο ελληνικό κείμενο (imo-official 2023_hel.pdf): «τέμνει την ευθεία BS σε σημείο της εσωτερικής διχοτόμου της γωνίας ∠BAC».

## 3 — P5: διπλό «ώστε»
OLD:
```
 ώστε η 
```
NEW:
```
 η 
```
Evidence: 2023_hel.pdf: «έτσι ώστε για κάθε i = 1, 2, . . . , n, η i-οστή γραμμή περιέχει ακριβώς i κύκλους».

## 3 — P5: ninja path
OLD:
```
ένα ninja path που
```
NEW:
```
ένα μονοπάτι ninja που
```
Evidence: Ο όρος ορίστηκε στην ίδια παράγραφο ως «μονοπάτι ninja»· 2023_hel.pdf: «μονοπάτι νίντζα».

## 3 — P5: ninja path (2)
OLD:
```
ενός ninja path σε
```
NEW:
```
ενός μονοπατιού ninja σε
```
Evidence: Όπως παραπάνω.

## 3 — P6: «and» → «και»
OLD:
```
, and 
```
NEW:
```
 και 
```
Evidence: Αγγλική λέξη· 2023_hel.pdf: «AC1 = C1 B και ∠BA1 C + …».

## 3 — P6: «and» → «και» (2)
OLD:
```
&nbsp;and 
```
NEW:
```
 και 
```
Evidence: 2023_hel.pdf: «AA1 A2 , BB1 B2 και CC1 C2».

## 3 — P6: «και οι τρεις»
OLD:
```
 διέρχονται από 2 κοινά σημεία.
```
NEW:
```
 διέρχονται και οι τρεις από δύο κοινά σημεία.
```
Evidence: 2023_hel.pdf: «διέρχονται και οι τρεις από δύο κοινά σημεία»· eng: «all pass through two common points».

## 3 — Σπασμένος σύνδεσμος pdf (τοπικό αρχείο C:\)
OLD:
```
file:///C:/Users/sokko/Downloads/%CE%93%CE%99%CE%91%CE%9D%CE%9D%CE%99%CE%A4%CE%A3%CE%91/2023_hel.pdf
```
NEW:
```
https://www.imo-official.org/assets/documents/problems/2023/2023_hel.pdf
```
Evidence: Το href έδειχνε σε αρχείο του τοπικού δίσκου του συντάκτη· curl του επίσημου 2023_hel.pdf → «200 application/pdf 182668», pdftotext: «Greek (hel), day 1 … Πρόβλημα 1. Να προσδιορίσετε όλους τους σύνθετους ακέραιους n > 1».

## 5 — latexrender εικόνα #1
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2d05e1f15387f87456155cd96cc06235.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 2"/>
```
NEW:
```
\((a,b)\)
```
Evidence: latexrender md5 2d05e1f15387f87456155cd96cc06235: hashlib.md5('(a,b)') == hash

## 5 — latexrender εικόνα #2
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5c21843c4c923be7bc7402cf8ac62823.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 3"/>
```
NEW:
```
\(a!+b\)
```
Evidence: latexrender md5 5c21843c4c923be7bc7402cf8ac62823: hashlib.md5('a!+b') == hash

## 5 — latexrender εικόνα #3
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/92999a3f29c8319e0a10a7e420a1c0b7.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 4"/>
```
NEW:
```
\(b!+a\)
```
Evidence: latexrender md5 92999a3f29c8319e0a10a7e420a1c0b7: hashlib.md5('b!+a') == hash

## 5 — latexrender εικόνα #4
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e4da3b7fbbce2345d7772b0674a318d5.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 5"/>
```
NEW:
```
\(5\)
```
Evidence: latexrender md5 e4da3b7fbbce2345d7772b0674a318d5: hashlib.md5('5') == hash

## 5 — latexrender εικόνα #5
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f10bc3c94b77e1d6b9f98106daf335c1.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 6"/>
```
NEW:
```
\(x,y\)
```
Evidence: latexrender md5 f10bc3c94b77e1d6b9f98106daf335c1: hashlib.md5('x,y') == hash

## 5 — latexrender εικόνα #6
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fbade9e36a3f36d3d676c1b808451dd7.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 7"/>
```
NEW:
```
\(z\)
```
Evidence: latexrender md5 fbade9e36a3f36d3d676c1b808451dd7: hashlib.md5('z') == hash

## 5 — latexrender εικόνα #7
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/cfcd208495d565ef66e7dff9f98764da.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 8"/>
```
NEW:
```
\(0\)
```
Evidence: latexrender md5 cfcd208495d565ef66e7dff9f98764da: hashlib.md5('0') == hash

## 5 — latexrender εικόνα #8
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/31b74f3de5a544bb1005bae3e7222662.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 9"/>
```
NEW:
```
\[\dfrac{2x^2-x+y+z}{x+y^2+z^2}+\dfrac{2y^2+x-y+z}{x^2+y+z^2}+\dfrac{2z^2+x+y-z}{x^2+y^2+z}\geqslant 3.\]
```
Evidence: latexrender md5 31b74f3de5a544bb1005bae3e7222662: hashlib.md5('\\displaystyle \\dfrac{2x^2-x+y+z}{x+y^2+z^2}+\\dfrac{2y^2+x-y+z}{x^2+y+z^2}+\\dfrac{2z^2+x+y-z}{x^2+y^2+z}\\geqslant 3.') == hash

## 5 — latexrender εικόνα #9
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4bf16061f8c120f8adc4ba78f47396a6.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 10"/>
```
NEW:
```
\((x,y,z)\)
```
Evidence: latexrender md5 4bf16061f8c120f8adc4ba78f47396a6: hashlib.md5('(x,y,z)') == hash

## 5 — latexrender εικόνα #10
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1010487f977eb234f3e40bd658b7bcfc.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 11"/>
```
NEW:
```
\(100\times 100\)
```
Evidence: latexrender md5 1010487f977eb234f3e40bd658b7bcfc: hashlib.md5('100\\times 100') == hash

## 5 — latexrender εικόνα #11
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c4ca4238a0b923820dcc509a6f75849b.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 12"/>
```
NEW:
```
\(1\)
```
Evidence: latexrender md5 c4ca4238a0b923820dcc509a6f75849b: hashlib.md5('1') == hash

## 5 — latexrender εικόνα #12
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eb3f75f84272a06b02c6660adff7d9dc.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 13"/>
```
NEW:
```
\(100^2\)
```
Evidence: latexrender md5 eb3f75f84272a06b02c6660adff7d9dc: hashlib.md5('100^2') == hash

## 5 — latexrender εικόνα #13
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f899139df5e1059396431415e770c6dd.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 14"/>
```
NEW:
```
\(100\)
```
Evidence: latexrender md5 f899139df5e1059396431415e770c6dd: hashlib.md5('100') == hash

## 5 — latexrender εικόνα #14
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f899139df5e1059396431415e770c6dd.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 15"/>
```
NEW:
```
\(100\)
```
Evidence: latexrender md5 f899139df5e1059396431415e770c6dd: hashlib.md5('100') == hash

## 5 — latexrender εικόνα #15
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 16"/>
```
NEW:
```
\(ABC\)
```
Evidence: latexrender md5 902fbdd2b1df0c4f70b4a5d23525e932: hashlib.md5('ABC') == hash

## 5 — latexrender εικόνα #16
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f186217753c37b9b9f958d906208506e.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 17"/>
```
NEW:
```
\(O\)
```
Evidence: latexrender md5 f186217753c37b9b9f958d906208506e: hashlib.md5('O') == hash

## 5 — latexrender εικόνα #17
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f623e75af30e62bbd73d6df5b50bb7b5.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 18"/>
```
NEW:
```
\(D\)
```
Evidence: latexrender md5 f623e75af30e62bbd73d6df5b50bb7b5: hashlib.md5('D') == hash

## 5 — latexrender εικόνα #18
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 19"/>
```
NEW:
```
\(A\)
```
Evidence: latexrender md5 7fc56270e7a70fa81a5935b72eacbe29: hashlib.md5('A') == hash

## 5 — latexrender εικόνα #19
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 20"/>
```
NEW:
```
\(BC\)
```
Evidence: latexrender md5 f85b7b377112c272bc87f3e73f10508d: hashlib.md5('BC') == hash

## 5 — latexrender εικόνα #20
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/acd12f6553a7a89493305eda3baf118b.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 21"/>
```
NEW:
```
\(M\)
```
Evidence: latexrender md5 acd12f6553a7a89493305eda3baf118b: hashlib.md5('Μ') == hash· η πηγή περιείχε ελληνικό Μ (U+039C) γι’ αυτό η εικόνα είναι κενή 1×1 px· γράφεται λατινικό M όπως στο υπόλοιπο πρόβλημα (\(M\) το μέσο του \(OD\))

## 5 — latexrender εικόνα #21
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/75f75daed3373b39ee67e33c84afc37d.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 22"/>
```
NEW:
```
\(OD\)
```
Evidence: latexrender md5 75f75daed3373b39ee67e33c84afc37d: hashlib.md5('OD') == hash

## 5 — latexrender εικόνα #22
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d6283e8b2879d609a8517e7b891f6c28.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 23"/>
```
NEW:
```
\(O_b\)
```
Evidence: latexrender md5 d6283e8b2879d609a8517e7b891f6c28: hashlib.md5('O_b') == hash

## 5 — latexrender εικόνα #23
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c0c3547734214a0fa1361940cb6b0918.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 24"/>
```
NEW:
```
\(O_c\)
```
Evidence: latexrender md5 c0c3547734214a0fa1361940cb6b0918: hashlib.md5('O_c') == hash

## 5 — latexrender εικόνα #24
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2c539c9cc517241918adcd0b89fef4fd.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 25"/>
```
NEW:
```
\(AOC\)
```
Evidence: latexrender md5 2c539c9cc517241918adcd0b89fef4fd: hashlib.md5('AOC') == hash

## 5 — latexrender εικόνα #25
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4d1904de6c15b2cf5e4cf3236746ec8e.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 26"/>
```
NEW:
```
\(AOB\)
```
Evidence: latexrender md5 4d1904de6c15b2cf5e4cf3236746ec8e: hashlib.md5('AOB') == hash

## 5 — latexrender εικόνα #26
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1ed787863423eb1b578a974ed4cadd48.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 27"/>
```
NEW:
```
\(AO=AD\)
```
Evidence: latexrender md5 1ed787863423eb1b578a974ed4cadd48: hashlib.md5('AO=AD') == hash

## 5 — latexrender εικόνα #27
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 28"/>
```
NEW:
```
\(A\)
```
Evidence: latexrender md5 7fc56270e7a70fa81a5935b72eacbe29: hashlib.md5('A') == hash

## 5 — latexrender εικόνα #28
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d6283e8b2879d609a8517e7b891f6c28.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 29"/>
```
NEW:
```
\(O_b\)
```
Evidence: latexrender md5 d6283e8b2879d609a8517e7b891f6c28: hashlib.md5('O_b') == hash

## 5 — latexrender εικόνα #29
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 30"/>
```
NEW:
```
\(M\)
```
Evidence: latexrender md5 69691c7bdcc3ce6d5d8a1361f22d04ac: hashlib.md5('M') == hash

## 5 — latexrender εικόνα #30
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c0c3547734214a0fa1361940cb6b0918.png" alt="27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - TΑ ΘΕΜΑΤΑ - Εικόνα 31"/>
```
NEW:
```
\(O_c\)
```
Evidence: latexrender md5 c0c3547734214a0fa1361940cb6b0918: hashlib.md5('O_c') == hash

## 5 — Λατινικό T στο «Τα»
OLD:
```
Tα σημεία
```
NEW:
```
Τα σημεία
```
Evidence: Λατινικό T (U+0054) μέσα σε ελληνική λέξη.

## 5 — Λατινικό T στο alt
OLD:
```
(JBMO) 2023 - TΑ ΘΕΜΑΤΑ"/>
```
NEW:
```
(JBMO) 2023 - ΤΑ ΘΕΜΑΤΑ"/>
```
Evidence: Λατινικό T στο «ΤΑ».

## 9 — latexrender εικόνα #1
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d1b781210e0f568b67de1f6eaf3d9023.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ"/>
```
NEW:
```
\(f\colon \mathbb{R} \rightarrow \mathbb{R}\)
```
Evidence: latexrender md5 d1b781210e0f568b67de1f6eaf3d9023: hashlib.md5('f\\colon \\mathbb{R} \\rightarrow \\mathbb{R}') == hash

## 9 — latexrender εικόνα #2
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d5fde97cebba2a43f3ebe604169c9fe4.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 2"/>
```
NEW:
```
\(x,y \in \mathbb{R}\)
```
Evidence: latexrender md5 d5fde97cebba2a43f3ebe604169c9fe4: hashlib.md5('x,y \\in \\mathbb{R}') == hash

## 9 — latexrender εικόνα #3
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4352bc4ed80755cdf8052a0ad501a856.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 3"/>.
```
NEW:
```
\[xf(x+f(y))=(y-x)f(f(x)).\]
```
Evidence: latexrender md5 4352bc4ed80755cdf8052a0ad501a856: hashlib.md5('xf(x+f(y))=(y-x)f(f(x))') == hash

## 9 — latexrender εικόνα #4
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 5"/>
```
NEW:
```
\(ABC\)
```
Evidence: latexrender md5 902fbdd2b1df0c4f70b4a5d23525e932: hashlib.md5('ABC') == hash

## 9 — latexrender εικόνα #5
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b4a7563c7e0db76f9ed9a19529ee8527.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 6"/>
```
NEW:
```
\(BC,CA,AB\)
```
Evidence: latexrender md5 b4a7563c7e0db76f9ed9a19529ee8527: hashlib.md5('BC,CA,AB') == hash

## 9 — latexrender εικόνα #6
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/70d4bca35e1fac17ebcff37a13968ff1.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 7"/>
```
NEW:
```
\(D,E,F\)
```
Evidence: latexrender md5 70d4bca35e1fac17ebcff37a13968ff1: hashlib.md5('D,E,F') == hash

## 9 — latexrender εικόνα #7
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/02129bb861061d1a052c592e2dc6b383.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 8"/>
```
NEW:
```
\(X\)
```
Evidence: latexrender md5 02129bb861061d1a052c592e2dc6b383: hashlib.md5('X') == hash

## 9 — latexrender εικόνα #8
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2c9b682412689d6723e3b31653b5774c.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 9"/>
```
NEW:
```
\(EF\)
```
Evidence: latexrender md5 2c9b682412689d6723e3b31653b5774c: hashlib.md5('EF') == hash

## 9 — latexrender εικόνα #9
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3555a4abf9ef141852733957c1a6a2bf.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 10"/>
```
NEW:
```
\(\angle{XBC} = \angle{XCB} = 45^{\circ}\)
```
Evidence: latexrender md5 3555a4abf9ef141852733957c1a6a2bf: hashlib.md5('\\angle{XBC} = \\angle{XCB} = 45^{\\circ}') == hash

## 9 — latexrender εικόνα #10
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 11"/>
```
NEW:
```
\(M\)
```
Evidence: latexrender md5 69691c7bdcc3ce6d5d8a1361f22d04ac: hashlib.md5('M') == hash

## 9 — latexrender εικόνα #11
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f85b7b377112c272bc87f3e73f10508d.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 12"/>
```
NEW:
```
\(BC\)
```
Evidence: latexrender md5 f85b7b377112c272bc87f3e73f10508d: hashlib.md5('BC') == hash

## 9 — latexrender εικόνα #12
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/902fbdd2b1df0c4f70b4a5d23525e932.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 13"/>
```
NEW:
```
\(ABC\)
```
Evidence: latexrender md5 902fbdd2b1df0c4f70b4a5d23525e932: hashlib.md5('ABC') == hash

## 9 — latexrender εικόνα #13
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 14"/>
```
NEW:
```
\(A\)
```
Evidence: latexrender md5 7fc56270e7a70fa81a5935b72eacbe29: hashlib.md5('A') == hash

## 9 — latexrender εικόνα #14
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7dc10e66da5549d351765bd940b81be9.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 15"/>
```
NEW:
```
\(MD\)
```
Evidence: latexrender md5 7dc10e66da5549d351765bd940b81be9: hashlib.md5('MD') == hash

## 9 — latexrender εικόνα #15
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 16"/>
```
NEW:
```
\(E\)
```
Evidence: latexrender md5 3a3ea00cfc35332cedf6e5e9a32e94da: hashlib.md5('E') == hash

## 9 — latexrender εικόνα #16
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/800618943025315f869e4e1f09471012.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 17"/>
```
NEW:
```
\(F\)
```
Evidence: latexrender md5 800618943025315f869e4e1f09471012: hashlib.md5('F') == hash

## 9 — latexrender εικόνα #17
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 18"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 9 — latexrender εικόνα #18
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b120822dcac3f98882e11888d7db2ae6.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 19"/>
```
NEW:
```
\(\omega(n)\)
```
Evidence: latexrender md5 b120822dcac3f98882e11888d7db2ae6: hashlib.md5('\\omega(n)') == hash

## 9 — latexrender εικόνα #19
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 20"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 9 — latexrender εικόνα #20
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/42768a81f6401c45314b924c7a102c1a.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 21"/>
```
NEW:
```
\(\omega(1)=0\)
```
Evidence: latexrender md5 42768a81f6401c45314b924c7a102c1a: hashlib.md5('\\omega(1)=0') == hash

## 9 — latexrender εικόνα #21
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/1959dccba02fa24713589516801868a9.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 22"/>
```
NEW:
```
\(\omega(12)=2\)
```
Evidence: latexrender md5 1959dccba02fa24713589516801868a9: hashlib.md5('\\omega(12)=2') == hash

## 9 — latexrender εικόνα #22
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c19f6b6a7bae1fd5b14f578c6edc3454.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 23"/>
```
NEW:
```
\(P(x)\)
```
Evidence: latexrender md5 c19f6b6a7bae1fd5b14f578c6edc3454: hashlib.md5('P(x)') == hash

## 9 — latexrender εικόνα #23
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b8b965ad4bca0e41ab51de7b31363a1.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 24"/>
```
NEW:
```
\(n\)
```
Evidence: latexrender md5 7b8b965ad4bca0e41ab51de7b31363a1: hashlib.md5('n') == hash

## 9 — latexrender εικόνα #24
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bf3a8072abe6a690eaddba40c7de973e.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 25"/>
```
NEW:
```
\(\omega(n)\gt 2023^{2023}\)
```
Evidence: latexrender md5 bf3a8072abe6a690eaddba40c7de973e: hashlib.md5('\\omega(n)>2023^{2023}') == hash

## 9 — latexrender εικόνα #25
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/81ae00dae536d425ed9f277d678f9f3c.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 26"/>
```
NEW:
```
\(P(n)\)
```
Evidence: latexrender md5 81ae00dae536d425ed9f277d678f9f3c: hashlib.md5('P(n)') == hash

## 9 — latexrender εικόνα #26
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/32f9c29c2fcaee3efcde84e2497257a3.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 27"/>
```
NEW:
```
\(\omega(n)\ge\omega(P(n))\)
```
Evidence: latexrender md5 32f9c29c2fcaee3efcde84e2497257a3: hashlib.md5('\\omega(n)\\ge\\omega(P(n))') == hash

## 9 — latexrender εικόνα #27
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/4b968c78ab39f6a47d332ba08b67f9c8.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 28"/>
```
NEW:
```
\(k\leq 2023\)
```
Evidence: latexrender md5 4b968c78ab39f6a47d332ba08b67f9c8: hashlib.md5('k\\leq 2023') == hash

## 9 — latexrender εικόνα #28
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8ce4b16b22b58894aa86c421e8759df3.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 29"/>
```
NEW:
```
\(k\)
```
Evidence: latexrender md5 8ce4b16b22b58894aa86c421e8759df3: hashlib.md5('k') == hash

## 9 — latexrender εικόνα #29
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d39d74872f69920a6d65dd28679660be.png" alt="40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ ΚΑΙ ΟΙ ΛΥΣΕΙΣ - Εικόνα 30"/>
```
NEW:
```
\(\{1,2,\dots, 2023\}\)
```
Evidence: latexrender md5 d39d74872f69920a6d65dd28679660be: hashlib.md5('\\{1,2,\\dots, 2023\\}') == hash

## 14 — Υπόλειμμα βανδαλισμού
OLD:
```
, Answer by Aadi
```
NEW:
```

```
Evidence: Το «Answer by Aadi» δεν είναι όνομα προτείνοντος (όλες οι άλλες γραμμές έχουν τη μορφή «proposed by <όνομα>, <χώρα>»)· πρόκειται για ξένο κείμενο που αντιγράφηκε από wiki.

## 17 — Αγγλική οδηγία
OLD:
```
Click on the image.
```
NEW:
```
Κάντε κλικ στην εικόνα.
```
Evidence: Αγγλικό κείμενο σε ελληνική ανάρτηση (αν η #17 δεν διαγραφεί ως DUP).

## 18 — Λατινικό K
OLD:
```
Kάντε κλικ στην εικόνα.
```
NEW:
```
Κάντε κλικ στην εικόνα.
```
Evidence: Λατινικό K (U+004B) σε ελληνική λέξη.

## 19 — IMO 1984: ημερομηνίες
OLD:
```
<td>29 June–11 July</td>
```
NEW:
```
<td>29 June–10 July</td>
```
Evidence: imo-official.org/editions/1984/: «Prague, Czechoslovakia · June 29 - July 10»· en.wikipedia List_of_International_Mathematical_Olympiads: «|align=center|1984 ||June 29 &ndash; July 10».

## 19 — IMO 1985: ημερομηνίες
OLD:
```
<td>1–11 July</td>
```
NEW:
```
<td>29 June–11 July</td>
```
Evidence: imo-official.org/editions/1985/: «Joutsa, Finland · June 29 - July 11»· en.wikipedia List_of_International_Mathematical_Olympiads: «|align=center|1985 ||June 29 &ndash; July 11».

## 19 — IMO 1990: ημερομηνίες
OLD:
```
<td>9–19 July</td>
```
NEW:
```
<td>8–19 July</td>
```
Evidence: imo-official.org/editions/1990/: «Beijing, People's Republic of China · July 8 - 19»· en.wikipedia List_of_International_Mathematical_Olympiads: «|align=center|1990 ||July 8 &ndash; July 19».

## 19 — Νεκρός σύνδεσμος «home» http://oma.org.ar/imo97/
OLD:
```
&nbsp;(<a href="http://oma.org.ar/imo97/" style="color: blue; font-size: 11pt; text-decoration-line: none;">home</a>)
```
NEW:
```

```
Evidence: curl -L http://oma.org.ar/imo97/ → 404.

## 19 — Νεκρός σύνδεσμος «home» http://www.imo-2008.es/
OLD:
```
&nbsp;(<a href="http://www.imo-2008.es/" style="color: blue; font-size: 11pt; text-decoration-line: none;">home</a>)
```
NEW:
```

```
Evidence: curl -L http://www.imo-2008.es/ → 503.

## 19 — Νεκρός σύνδεσμος «home» http://www.oma.org.ar/imo2012/
OLD:
```
&nbsp;(<a href="http://www.oma.org.ar/imo2012/" style="color: blue; font-size: 11pt; text-decoration-line: none;">home</a>)
```
NEW:
```

```
Evidence: curl -L http://www.oma.org.ar/imo2012/ → 404.

## 19 — Νεκρός σύνδεσμος «home» https://www.imo2017.org.br/
OLD:
```
&nbsp;(<a href="https://www.imo2017.org.br/" style="color: blue; font-size: 11pt; text-decoration-line: none;">home</a>)
```
NEW:
```

```
Evidence: curl -L https://www.imo2017.org.br/ → 000 (καμία σύνδεση).

## 19 — Νεκρός σύνδεσμος «home» https://www.imo2022.org/
OLD:
```
&nbsp;(<a href="https://www.imo2022.org/" style="color: blue; font-size: 11pt; text-decoration-line: none;">home</a>)
```
NEW:
```

```
Evidence: curl -L https://www.imo2022.org/ → 404.

## 19 — imo-official soft-404 (1967)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1967"
```
NEW:
```
https://www.imo-official.org/editions/1967/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1968)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1968"
```
NEW:
```
https://www.imo-official.org/editions/1968/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1969)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1969"
```
NEW:
```
https://www.imo-official.org/editions/1969/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1970)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1970"
```
NEW:
```
https://www.imo-official.org/editions/1970/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1971)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1971"
```
NEW:
```
https://www.imo-official.org/editions/1971/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1972)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1972"
```
NEW:
```
https://www.imo-official.org/editions/1972/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1973)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1973"
```
NEW:
```
https://www.imo-official.org/editions/1973/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1974)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1974"
```
NEW:
```
https://www.imo-official.org/editions/1974/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1975)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1975"
```
NEW:
```
https://www.imo-official.org/editions/1975/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1976)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1976"
```
NEW:
```
https://www.imo-official.org/editions/1976/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1977)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1977"
```
NEW:
```
https://www.imo-official.org/editions/1977/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1978)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1978"
```
NEW:
```
https://www.imo-official.org/editions/1978/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1979)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1979"
```
NEW:
```
https://www.imo-official.org/editions/1979/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1981)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1981"
```
NEW:
```
https://www.imo-official.org/editions/1981/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1982)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1982"
```
NEW:
```
https://www.imo-official.org/editions/1982/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1983)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1983"
```
NEW:
```
https://www.imo-official.org/editions/1983/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1984)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1984"
```
NEW:
```
https://www.imo-official.org/editions/1984/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1985)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1985"
```
NEW:
```
https://www.imo-official.org/editions/1985/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1986)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1986"
```
NEW:
```
https://www.imo-official.org/editions/1986/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1987)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1987"
```
NEW:
```
https://www.imo-official.org/editions/1987/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1988)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1988"
```
NEW:
```
https://www.imo-official.org/editions/1988/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1989)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1989"
```
NEW:
```
https://www.imo-official.org/editions/1989/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1990)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1990"
```
NEW:
```
https://www.imo-official.org/editions/1990/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1991)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1991"
```
NEW:
```
https://www.imo-official.org/editions/1991/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1992)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1992"
```
NEW:
```
https://www.imo-official.org/editions/1992/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1993)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1993"
```
NEW:
```
https://www.imo-official.org/editions/1993/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1994)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1994"
```
NEW:
```
https://www.imo-official.org/editions/1994/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1995)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1995"
```
NEW:
```
https://www.imo-official.org/editions/1995/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1996)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1996"
```
NEW:
```
https://www.imo-official.org/editions/1996/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1997)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1997"
```
NEW:
```
https://www.imo-official.org/editions/1997/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1998)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1998"
```
NEW:
```
https://www.imo-official.org/editions/1998/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (1999)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=1999"
```
NEW:
```
https://www.imo-official.org/editions/1999/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2000)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2000"
```
NEW:
```
https://www.imo-official.org/editions/2000/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2001)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2001"
```
NEW:
```
https://www.imo-official.org/editions/2001/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2002)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2002"
```
NEW:
```
https://www.imo-official.org/editions/2002/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2003)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2003"
```
NEW:
```
https://www.imo-official.org/editions/2003/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2004)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2004"
```
NEW:
```
https://www.imo-official.org/editions/2004/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2005)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2005"
```
NEW:
```
https://www.imo-official.org/editions/2005/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2006)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2006"
```
NEW:
```
https://www.imo-official.org/editions/2006/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2007)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2007"
```
NEW:
```
https://www.imo-official.org/editions/2007/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2008)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2008"
```
NEW:
```
https://www.imo-official.org/editions/2008/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2009)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2009"
```
NEW:
```
https://www.imo-official.org/editions/2009/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2010)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2010"
```
NEW:
```
https://www.imo-official.org/editions/2010/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2011)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2011"
```
NEW:
```
https://www.imo-official.org/editions/2011/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2012)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2012"
```
NEW:
```
https://www.imo-official.org/editions/2012/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2013)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2013"
```
NEW:
```
https://www.imo-official.org/editions/2013/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2014)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2014"
```
NEW:
```
https://www.imo-official.org/editions/2014/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2015)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2015"
```
NEW:
```
https://www.imo-official.org/editions/2015/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2016)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2016"
```
NEW:
```
https://www.imo-official.org/editions/2016/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2017)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2017"
```
NEW:
```
https://www.imo-official.org/editions/2017/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2018)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2018"
```
NEW:
```
https://www.imo-official.org/editions/2018/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2019)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2019"
```
NEW:
```
https://www.imo-official.org/editions/2019/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2020)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2020"
```
NEW:
```
https://www.imo-official.org/editions/2020/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2021)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2021"
```
NEW:
```
https://www.imo-official.org/editions/2021/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2022)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2022"
```
NEW:
```
https://www.imo-official.org/editions/2022/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2023)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2023"
```
NEW:
```
https://www.imo-official.org/editions/2023/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2024)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2024"
```
NEW:
```
https://www.imo-official.org/editions/2024/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 19 — imo-official soft-404 (2025)
OLD:
```
https://www.imo-official.org/year_info.aspx?year=2025"
```
NEW:
```
https://www.imo-official.org/editions/2025/"
```
Evidence: Τα παλιά URL year_info.aspx επιστρέφουν «Page Not Found — The requested page does not exist.»· τα /editions/<έτος>/ επιστρέφουν 200 με τα στοιχεία κάθε διοργάνωσης (ελέγχθηκαν όλα τα έτη 1967–2025).

## 24 — Λατινικό K
OLD:
```
Kάντε κλικ και 
```
NEW:
```
Κάντε κλικ και 
```
Evidence: Λατινικό K (U+004B) σε ελληνική λέξη.

## LX 3
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- 30678c42a8887d59c385c1974ba9c189 | 1=d_1<d_2<\cdots<d_k=n | VERIFIED
- d247f594c78d0d2be10fc6d82512cc4e | d_i | VERIFIED
- 505443f7f19a5be36e8634f728e261d2 | d_{i+1}+d_{i+2} | VERIFIED
- 2055a283053282cf6bb26870514ceddb | 1 \leqslant i \leqslant k-2 | VERIFIED
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- f2a97ec18a1fd174882dd7cd1b9012f5 | AB < AC | VERIFIED
- 2e9ef3d6ef62a48d70720728d3e90e31 | \Omega | VERIFIED
- 5dbc98dcc983a70728bd082d1a47546e | S | VERIFIED
- 834cb54b61bbed9d4296c995e4c5d8b2 | CB | VERIFIED
- 7fc56270e7a70fa81a5935b72eacbe29 | A | VERIFIED
- f85b7b377112c272bc87f3e73f10508d | BC | VERIFIED
- 9a231c14a3416b1055b8ffb960151aee | BS | VERIFIED
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- eecf2323b1f0d66a09f70a39fc93e7c4 | E \neq A | VERIFIED
- d3dcf429c679f9af82eb9a3b31c4df44 | BE | VERIFIED
- d20caec3b48a1eef164cb4ca81ba2587 | L | VERIFIED
- 46187049a76c83031dd5abad6290a90f | BDL | VERIFIED
- 260b57b4fdee8c5a001c09b555ccd28d | \omega | VERIFIED
- 421531026336613476b284af0b4202e2 | P \neq B | VERIFIED
- 44c29edb103a2872f519ad0c9a0fdaaa | P | VERIFIED
- b8d7a7847dcba2f1d40731cfeb648e9f | \angle BAC | VERIFIED
- 5cadcec26f332ce3d7a52bf62c4c1ad5 | k\geq 2 | VERIFIED
- 63bc9895e4074c262b6580ad46219fc4 | a_1, a_2, \ldots | VERIFIED
- 2a23def5188795c71f75c07bd8ebd9dc | P(x)=x^k+c_{k-1} x^{k-1}+\cdots+c_1 x+c_0 | VERIFIED
- 706e353d77fc4450b6ffca3594e7e676 | c_0, c_1, \ldots, c_{k-1} | VERIFIED
- 197702d9810e37955e7ae250bed635d0 | P(a_n)=a_{n+1}a_{n+2}\cdots a_{n+k} | READ
- 5ba92d284711fc1de42f1d1b8405c1c1 | n \geqslant 1 | VERIFIED
- 0b47919320ffaca2f2db90c70b87985b | x_1,x_2,\dots,x_{2023} | VERIFIED
- 30043542e5cd98aa1446ee42e151ff15 | a_n=\sqrt{(x_1+x_2+\cdots+x_n)\left(\frac{1}{x_1}+\frac{1}{x_2}+\cdots+\frac{1}{x_n}\right)} | READ
- 87949f939620c48e0340f2ab09b62f71 | n=1,2,\dots,2023. | VERIFIED
- 463d0fc28fe22a49f618e4a07f9ba224 | a_{2023} \geqslant 3034. | VERIFIED
- ed1e5e219efa5d49764b32e3dd875cc9 | 1 + 2 + \dots + n | VERIFIED
- 6f3a2f550c86f8ff083c03a2660d44c7 | i=1,2,\ldots,n | READ
- fe6c6a9ccf0b3c98cba16683cf63de59 | i- | VERIFIED
- 865c0c0b4ab0e063e5caa3387c1a8741 | i | VERIFIED
- 8ce4b16b22b58894aa86c421e8759df3 | k | VERIFIED
- f713080e186baab15f88c1f6008ceb50 | n=6 | VERIFIED
- c9c9af9ae45d588b2e981b99152ddbda | A_1,B_1,C_1 | VERIFIED
- ae6a73693c3c3c00fe262909cf64735d | BA_1=A_1C | VERIFIED
- f14e47117f3d51fdcb8eb9f04abf8337 | CB_1=B_1A | VERIFIED
- cdb393cb42280624495ab929e0ddd106 | AC_1=C_1B | VERIFIED
- 3f8ec38512e43438813a8b61eeb45fa0 | \angle BA_1C+\angle CB_1A+\angle AC_1B=480^\circ | READ
- bb0eae7613103277f5524aca43828b53 | BC_1 | VERIFIED
- dc273b8a0b922cce6b77d9cd5601f54c | CB_1 | VERIFIED
- 4ee28a3ba099873f8410d2b2e35a21e2 | A_2, | VERIFIED
- fed1c42e31ea35890e94ace7d62dbd73 | CA_1 | VERIFIED
- 23adb77097362e4f5e12c46b39d5b75a | AC_1 | VERIFIED
- f7c8059ef9bc90d528db577621b403b0 | B_2, | VERIFIED
- ed9190d5978d4f75439ace99383e2998 | AB_1 | VERIFIED
- def337e814bb869a2278979041a73b5a | BA_1 | VERIFIED
- 067e2b8625a01df713301ab7ef22b12d | C_2. | VERIFIED
- 146d093f16146d0ac52f8f219e6128b0 | A_1B_1C_1 | VERIFIED
- f6d602a76acc723992c88e916ade2c1e | AA_1A_2, BB_1B_2 | VERIFIED
- 72b6c5792f60da25b8813b93cbbd875c | CC_1C_2 | VERIFIED

## LX 5
- 2d05e1f15387f87456155cd96cc06235 | (a,b) | VERIFIED
- 5c21843c4c923be7bc7402cf8ac62823 | a!+b | VERIFIED
- 92999a3f29c8319e0a10a7e420a1c0b7 | b!+a | VERIFIED
- e4da3b7fbbce2345d7772b0674a318d5 | 5 | VERIFIED
- f10bc3c94b77e1d6b9f98106daf335c1 | x,y | VERIFIED
- fbade9e36a3f36d3d676c1b808451dd7 | z | VERIFIED
- cfcd208495d565ef66e7dff9f98764da | 0 | VERIFIED
- 31b74f3de5a544bb1005bae3e7222662 | \displaystyle \dfrac{2x^2-x+y+z}{x+y^2+z^2}+\dfrac{2y^2+x-y+z}{x^2+y+z^2}+\dfrac{2z^2+x+y-z}{x^2+y^2+z}\geqslant 3. | VERIFIED
- 4bf16061f8c120f8adc4ba78f47396a6 | (x,y,z) | VERIFIED
- 1010487f977eb234f3e40bd658b7bcfc | 100\times 100 | VERIFIED
- c4ca4238a0b923820dcc509a6f75849b | 1 | VERIFIED
- eb3f75f84272a06b02c6660adff7d9dc | 100^2 | VERIFIED
- f899139df5e1059396431415e770c6dd | 100 | VERIFIED
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- f186217753c37b9b9f958d906208506e | O | VERIFIED
- f623e75af30e62bbd73d6df5b50bb7b5 | D | VERIFIED
- 7fc56270e7a70fa81a5935b72eacbe29 | A | VERIFIED
- f85b7b377112c272bc87f3e73f10508d | BC | VERIFIED
- acd12f6553a7a89493305eda3baf118b | Μ | VERIFIED
- 75f75daed3373b39ee67e33c84afc37d | OD | VERIFIED
- d6283e8b2879d609a8517e7b891f6c28 | O_b | VERIFIED
- c0c3547734214a0fa1361940cb6b0918 | O_c | VERIFIED
- 2c539c9cc517241918adcd0b89fef4fd | AOC | VERIFIED
- 4d1904de6c15b2cf5e4cf3236746ec8e | AOB | VERIFIED
- 1ed787863423eb1b578a974ed4cadd48 | AO=AD | VERIFIED
- 69691c7bdcc3ce6d5d8a1361f22d04ac | M | VERIFIED

## LX 9
- d1b781210e0f568b67de1f6eaf3d9023 | f\colon \mathbb{R} \rightarrow \mathbb{R} | VERIFIED
- d5fde97cebba2a43f3ebe604169c9fe4 | x,y \in \mathbb{R} | VERIFIED
- 4352bc4ed80755cdf8052a0ad501a856 | xf(x+f(y))=(y-x)f(f(x)) | VERIFIED
- 902fbdd2b1df0c4f70b4a5d23525e932 | ABC | VERIFIED
- b4a7563c7e0db76f9ed9a19529ee8527 | BC,CA,AB | VERIFIED
- 70d4bca35e1fac17ebcff37a13968ff1 | D,E,F | VERIFIED
- 02129bb861061d1a052c592e2dc6b383 | X | VERIFIED
- 2c9b682412689d6723e3b31653b5774c | EF | VERIFIED
- 3555a4abf9ef141852733957c1a6a2bf | \angle{XBC} = \angle{XCB} = 45^{\circ} | VERIFIED
- 69691c7bdcc3ce6d5d8a1361f22d04ac | M | VERIFIED
- f85b7b377112c272bc87f3e73f10508d | BC | VERIFIED
- 7fc56270e7a70fa81a5935b72eacbe29 | A | VERIFIED
- 7dc10e66da5549d351765bd940b81be9 | MD | VERIFIED
- 3a3ea00cfc35332cedf6e5e9a32e94da | E | VERIFIED
- 800618943025315f869e4e1f09471012 | F | VERIFIED
- 7b8b965ad4bca0e41ab51de7b31363a1 | n | VERIFIED
- b120822dcac3f98882e11888d7db2ae6 | \omega(n) | VERIFIED
- 42768a81f6401c45314b924c7a102c1a | \omega(1)=0 | VERIFIED
- 1959dccba02fa24713589516801868a9 | \omega(12)=2 | VERIFIED
- c19f6b6a7bae1fd5b14f578c6edc3454 | P(x) | VERIFIED
- bf3a8072abe6a690eaddba40c7de973e | \omega(n)>2023^{2023} | VERIFIED
- 81ae00dae536d425ed9f277d678f9f3c | P(n) | VERIFIED
- 32f9c29c2fcaee3efcde84e2497257a3 | \omega(n)\ge\omega(P(n)) | VERIFIED
- 4b968c78ab39f6a47d332ba08b67f9c8 | k\leq 2023 | VERIFIED
- 8ce4b16b22b58894aa86c421e8759df3 | k | VERIFIED
- d39d74872f69920a6d65dd28679660be | \{1,2,\dots, 2023\} | VERIFIED

## TITLE 2: Θρίαμβος στην IMO 2023: η Ελλάδα 6η στην Ευρωπαϊκή Ένωση με ένα χρυσό, ένα αργυρό και τρία χάλκινα

## TITLE 5: 27η Βαλκανική Μαθηματική Ολυμπιάδα Νέων (JBMO) 2023 - ΤΑ ΘΕΜΑΤΑ

## TITLE 8: 3 αργυρά και 3 χάλκινα μετάλλια για την ομάδα μας στη Βαλκανική Μαθηματική Ολυμπιάδα 2023

## TITLE 9: 40η Βαλκανική Μαθηματική Ολυμπιάδα 2023 - ΤΑ ΘΕΜΑΤΑ

## TITLE 14: International Mathematical Olympiad: τα προβλήματα και οι προτείνοντες ανά έτος (1959 - 2022)

## TITLE 19: International Mathematical Olympiad (IMO): Χώρες, ημερομηνίες και αναφορές αρχηγών (1967 - 2025)

Title notes: #2 (122 chars) and #8 (118) and #19 (119, trailing space) exceed 100; #2 also claims «στις 25 καλύτερες» (see UNVERIFIED), dropped in the proposal; #5 has Latin T in «TΑ»; #9 and #19 promise solutions/scores/problems that the posts do not contain; #14 contains proposers and links, not solutions. No author names in titles 0–24; no title starts with a single Latin letter.

## IMG2TEX
- 4: Έστω ότι οι \(a_1, a_2, \ldots, a_{15}\) είναι πρώτοι αριθμοί που σχηματίζουν αριθμητική πρόοδο με διαφορά \(d \gt 0\). Αν \(a_1 \gt 15\), να δείξετε ότι \(d \gt 30000\). (Singapore Mathematical Olympiad 2010, Problem 3)

(Math check for #4: since a_1 > 15 all 15 terms are primes > 15, so for every prime p ≤ 13 p | d; python: prod(primes < 15) = 30030 > 30000, so the statement in the image is correct. No wrong math in images; ## IMG: none.)

## DESC
- 0: Η υποδοχή της ελληνικής ομάδας της 64ης IMO στο αεροδρόμιο, με πίνακα διακρίσεων: ένα χρυσό, ένα αργυρό, τρία χάλκινα μετάλλια και μία εύφημη μνεία.
- 1: Σημειώσεις και διαγωνίσματα προσομοίωσης από το χειμερινό καμπ προετοιμασίας της καναδικής ομάδας για την IMO 2023, σε αρχεία pdf.
- 2: Οι επιδόσεις της Ελλάδας στη Διεθνή Μαθηματική Ολυμπιάδα 2023 στην Ιαπωνία: ένα χρυσό, ένα αργυρό, τρία χάλκινα μετάλλια και μία εύφημη μνεία.
- 3: Τα έξι προβλήματα της 64ης Διεθνούς Μαθηματικής Ολυμπιάδας (IMO 2023, Ιαπωνία) σε ελληνική μετάφραση, με σύνδεσμο στο επίσημο pdf.
- 4: Πρόβλημα 3 της Μαθηματικής Ολυμπιάδας της Σιγκαπούρης 2010: πρώτοι αριθμοί σε αριθμητική πρόοδο 15 όρων και διαφορά μεγαλύτερη από 30000.
- 5: Τα τέσσερα θέματα της 27ης Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων (JBMO 2023) στα ελληνικά: θεωρία αριθμών, ανισότητα, παιχνίδι και γεωμετρία.
- 6: Τα προτεινόμενα προβλήματα (longlist) της Διεθνούς Μαθηματικής Ολυμπιάδας του 1979 σε αρχείο pdf.
- 7: Τα προτεινόμενα προβλήματα (longlist) της Διεθνούς Μαθηματικής Ολυμπιάδας του 1969 σε αρχείο pdf, με πηγή το AoPS.
- 8: Τα αναλυτικά αποτελέσματα της 40ής Βαλκανικής Μαθηματικής Ολυμπιάδας 2023, όπου η ελληνική ομάδα κέρδισε τρία αργυρά και τρία χάλκινα μετάλλια.
- 9: Τα τέσσερα θέματα της 40ής Βαλκανικής Μαθηματικής Ολυμπιάδας 2023 στα ελληνικά, με τη χώρα που πρότεινε κάθε πρόβλημα.
- 10: Τα προκριθέντα προβλήματα (shortlist) της Βαλκανικής Μαθηματικής Ολυμπιάδας Νέων 2016 σε pdf, με σύνδεσμο από την εικόνα.
- 11: Θέματα και λύσεις της 24ης Κυπριακής Μαθηματικής Ολυμπιάδας 2023 για όλες τις τάξεις, από τη Γ΄ Δημοτικού έως τη Γ΄ Λυκείου, σε pdf.
- 12: Τα προτεινόμενα προβλήματα (longlist) της Διεθνούς Μαθηματικής Ολυμπιάδας του 1967 σε αρχείο pdf, με πηγή το AoPS.
- 13: Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2019 μαζί με τις λύσεις τους, σε αρχείο pdf.
- 14: Κατάλογος των προβλημάτων της IMO από το 1959 έως το 2022, με τον προτείνοντα και τη χώρα κάθε προβλήματος και συνδέσμους στο AoPS.
- 15: Τα προτεινόμενα προβλήματα (longlist) της Διεθνούς Μαθηματικής Ολυμπιάδας του 1966 σε αρχείο pdf, με πηγή το AoPS.
- 16: Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2018 μαζί με τις λύσεις τους, σε αρχείο pdf.
- 17: Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2017 με λύσεις, σε pdf που ανοίγει από την εικόνα.
- 18: Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2016 με λύσεις, σε pdf που ανοίγει από την εικόνα.
- 19: Πίνακας των Διεθνών Μαθηματικών Ολυμπιάδων από το 1967 με χώρα, ημερομηνίες και συνδέσμους στις αναφορές του αρχηγού της βρετανικής ομάδας.
- 20: Βίντεο καλωσορίσματος για την Ευρωπαϊκή Μαθηματική Ολυμπιάδα Κοριτσιών (EGMO) 2023 στο Πορτορόζ της Σλοβενίας.
- 21: Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2015 μαζί με τις λύσεις τους, σε αρχείο pdf.
- 22: Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2014 μαζί με τις λύσεις τους, σε αρχείο pdf.
- 23: Τα προκριθέντα προβλήματα (shortlist) της Διεθνούς Μαθηματικής Ολυμπιάδας 2013 μαζί με τις λύσεις τους, σε αρχείο pdf.
- 24: Τα θέματα της EGMO 2023 (Πορτορόζ, Σλοβενία) στα ελληνικά, σε αρχεία pdf για την πρώτη και τη δεύτερη ημέρα του διαγωνισμού.

## UNVERIFIED
- #0 «κατέλαβε την 25η θέση» and #2 «στις 25 καλύτερες του κόσμου» (also in the #2 title): the current imo-official team table for 2023 has «Greece HEL 26 145 … » (26th, tied with the Philippines), but the screenshot in #2 (taken from imo-official in July 2023) shows «Team results … 145 | 25 | 78.38%». The ranking appears to have been recomputed later; not changed.
- #2 «ο Κωνσταντίνος Κωνσταντινίδης θα διαγωνιστεί … στη Διεθνή Ολυμπιάδα Φυσικής … στο Τόκυο»: Wikipedia confirms IPhO 2023 in Tokyo («|2023 |Japan |[[Tokyo]]»), but the participation of the student was not verified.
- #19 IMO 1967 dates: post «3–12 July», imo-official «July 2 - 13», Wikipedia «July 7 – July 13»: sources disagree. IMO 2011: post «13–24 July» = Wikipedia, imo-official «July 12 - 24». Not changed.
- #19 links «home» for IMO 2015 (imo2015.ipst.ac.th) and IMO 2021 (imo2021.ru) give 403 (possibly geo/bot block, not proven dead); imo2018.org.ro, imo2019.uk, imo2020.ru, imo2024.uk give 200; all imo-register.org.uk reports checked give 200.
- #14: proposer attributions were not checked one by one (AoPS wiki returns 403 to curl); the 2022 rows have no proposers; the whole text is in English.
- #3: the n = 6 example image is served from mathematica.gr/forum/download/file.php?id=101172, which answers curl with a Cloudflare «Just a moment…» page; could not confirm it displays for readers.
- #9 Problem 3 wording (ω(n) > 2023^{2023}, ω(n) ≥ ω(P(n))) and #5/#9 proposer countries were not checked against an official source.

## DEAD 6
The only content is the Drive file 1nTSZK4RnaS6FX5fQQydYAbPynIEAZDWc (iframe + button); https://drive.google.com/file/d/1nTSZK4RnaS6FX5fQQydYAbPynIEAZDWc/view returns 401 (no title, sign-in required). (The same longlist exists in br4#22 «IMO Longlists 1959–2025».)

## DUP 17 45
Both posts serve the same Drive file 1UDv37AfMpQeZsR6cBViF3HTySwV83-j1 («IMO2017SL.pdf»). KEEP 45 (2023-02-23: embedded viewer + «Άνοιγμα» button), DELETE 17 (2023-04-30: only a cover image linking to the file and the English line «Click on the image.»).

## DUP 3 mo6#45
mo6#45 («Τα θέματα της 64ης Διεθνούς Ολυμπιάδας Μαθηματικών 2023 σε pdf», 2023-07-25) is only a Drive embed of «2023_hel.pdf», i.e. the official Greek paper of the same six problems that #3 (2023-07-12) gives in full text and, after the fix above, links officially. KEEP 3 (complete text, earlier), DELETE mo6#45 (pdf only, no text).

Checked, not DUP: #4 vs mo4#20 (mo4#20 links the whole SMO 2010 paper; #4 is one problem image); #9 vs #8 (problems vs results); #5 vs #34 (problems vs team selection); #24 vs #20 (papers vs welcome video); #10 vs mo3 JBMO posts (other years; mo3#24 is a compendium); #14 vs mo1#28 (different content: proposer list vs external problem bank); longlists #6/#7/#12/#15 are different files (Drive PDFs: AoPS c4001 = «1967 IMO Longlists», c4000 = «1966 IMO Longlists», «Longlisted Problems-IMO1969»); shortlists #13/#16/#18/#21–#23 have distinct Drive files (imo-2019/2018/2016/2015/2014/2013-shortlist.pdf) and ta7#3 is a single 2019 N2 problem; #1 vs mo6#7/mo6#14 (Canada Winter Camp 2022/2008).

## Other notes (no fix needed)
- Links checked live: #1 (9 Drive files), #10 (wordpress PDF, 200 application/pdf), #11 (6 cdn.b3web.xyz PDFs), #20 (YouTube oembed 200), #24 (both Drive PDFs), #0 source eme-evia (200).
- No AI artifacts (contentReference/oaicite/chatgpt/nnn/As an AI) and no raw LaTeX in 0–24.
