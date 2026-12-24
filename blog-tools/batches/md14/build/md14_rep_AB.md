## 0 — Latin K
OLD:
```
Kάντε κλικ στην εικόνα:
```
NEW:
```
Κάντε κλικ στην εικόνα:
```
Evidence: Latin "K" (U+004B) at start of Greek word «Κάντε» (python regex check for mixed-script words).

## 4 — Latin E in alt
OLD:
```
Μαθηματικής Eταιρείας"/>
```
NEW:
```
Μαθηματικής Εταιρείας"/>
```
Evidence: Latin "E" in «Eταιρείας» (mixed-script check).

## 7 — Πανρωσική 7η τάξη: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f216ff483f991a79d173cfb982ae8a83.png" alt="Πανρωσική Ολυμπιάδα Μαθηματικών 2017-2018 - Θέματα της 7ης τάξης για την δεύτερη φάση"/>
```
NEW:
```
\(OA, OB, OC, OD\)
```
Evidence: hashlib.md5("OA, OB, OC, OD")==f216ff483f991a79d173cfb982ae8a83 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 7 — Πανρωσική 7η τάξη: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f9cd867ec628f6d118163e6d23fb5bd6.png" alt="Πανρωσική Ολυμπιάδα Μαθηματικών 2017-2018 - Θέματα της 7ης τάξης για την δεύτερη φάση - Εικόνα 2"/>
```
NEW:
```
\(100^\circ, 110^\circ, 120^\circ, 130^\circ\)
```
Evidence: hashlib.md5("100^0, 110^0, 120^0, 130^0")==f9cd867ec628f6d118163e6d23fb5bd6 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 7 — Πανρωσική 7η τάξη: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,560px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bbd9da889e9ddb773a1a56ca664e47dd.png" alt="Πανρωσική Ολυμπιάδα Μαθηματικών 2017-2018 - Θέματα της 7ης τάξης για την δεύτερη φάση - Εικόνα 3"/>
```
NEW:
```
\(140^\circ\)
```
Evidence: hashlib.md5("140^0")==bbd9da889e9ddb773a1a56ca664e47dd (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e85002d766f9a7de586305852c214517.png" alt="Πρόβλημα 1"/>
```
NEW:
```
\(AB\Gamma\Delta\)
```
Evidence: hashlib.md5("AB\Gamma\Delta")==e85002d766f9a7de586305852c214517 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/21c2e59531c8710156d34a3c30ac81d5.png" alt="Πρόβλημα 1 - Εικόνα 2"/>
```
NEW:
```
\(Z\)
```
Evidence: hashlib.md5("Z")==21c2e59531c8710156d34a3c30ac81d5 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1535e14eea3787aa6d32fa82346e923.png" alt="Πρόβλημα 1 - Εικόνα 3"/>
```
NEW:
```
\(B\Gamma\)
```
Evidence: hashlib.md5("B\Gamma")==e1535e14eea3787aa6d32fa82346e923 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Πρόβλημα 1 - Εικόνα 4"/>
```
NEW:
```
\(E\)
```
Evidence: hashlib.md5("E")==3a3ea00cfc35332cedf6e5e9a32e94da (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Πρόβλημα 1 - Εικόνα 5"/>
```
NEW:
```
\(AB\)
```
Evidence: hashlib.md5("AB")==b86fc6b051f63d73de262d4c34e3a0a9 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e1535e14eea3787aa6d32fa82346e923.png" alt="Πρόβλημα 1 - Εικόνα 7"/>
```
NEW:
```
\(B\Gamma\)
```
Evidence: hashlib.md5("B\Gamma")==e1535e14eea3787aa6d32fa82346e923 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/edcaa32c4aaf8f671f27bbe2d02d1473.png" alt="Πρόβλημα 1 - Εικόνα 8"/>
```
NEW:
```
\(16 \, \mathrm{cm}\)
```
Evidence: hashlib.md5("16 \, \mathrm{cm}")==edcaa32c4aaf8f671f27bbe2d02d1473 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/66d2c90e9db49024ccb64d333ea43390.png" alt="Πρόβλημα 1 - Εικόνα 9"/>
```
NEW:
```
\(EZ\)
```
Evidence: hashlib.md5("EZ")==66d2c90e9db49024ccb64d333ea43390 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/bf8e315a4dbede01adbe9f207f006944.png" alt="Πρόβλημα 1 - Εικόνα 10"/>
```
NEW:
```
\(10 \, \mathrm{cm}\)
```
Evidence: hashlib.md5("10 \, \mathrm{cm}")==bf8e315a4dbede01adbe9f207f006944 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/56ed7b48cce7575a7964858d3905a3b5.png" alt="Πρόβλημα 1 - Εικόνα 11"/>
```
NEW:
```
\(\Delta EZ\)
```
Evidence: hashlib.md5("\Delta EZ")==56ed7b48cce7575a7964858d3905a3b5 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/18e3cea7a005b85d60745b344184a4a4.png" alt="Πρόβλημα 2"/>
```
NEW:
```
\(10 \mathrm{ml}\)
```
Evidence: hashlib.md5("10 \mathrm{ml}")==18e3cea7a005b85d60745b344184a4a4 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/18e3cea7a005b85d60745b344184a4a4.png" alt="Πρόβλημα 2 - Εικόνα 2"/>
```
NEW:
```
\(10 \mathrm{ml}\)
```
Evidence: hashlib.md5("10 \mathrm{ml}")==18e3cea7a005b85d60745b344184a4a4 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/18e3cea7a005b85d60745b344184a4a4.png" alt="Πρόβλημα 2 - Εικόνα 3"/>
```
NEW:
```
\(10 \mathrm{ml}\)
```
Evidence: hashlib.md5("10 \mathrm{ml}")==18e3cea7a005b85d60745b344184a4a4 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b668361bdb735d091c3b24142815727.png" alt="Πρόβλημα 2 - Εικόνα 4"/>
```
NEW:
```
\(\mathrm{ml}\)
```
Evidence: hashlib.md5("\mathrm{ml}")==7b668361bdb735d091c3b24142815727 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f2153684ce72dd062133f358ba96a126.png" alt="Πρόβλημα 3"/>
```
NEW:
```
\(6{,}30\ \mathrm{m}\)
```
Evidence: hashlib.md5("6,\!30\, \mathrm{m}")==f2153684ce72dd062133f358ba96a126 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/231e28031179df83089c43565deb96f4.png" alt="Πρόβλημα 3 - Εικόνα 2"/>
```
NEW:
```
\(4{,}05\ \mathrm{m}\)
```
Evidence: hashlib.md5("4,\!05 \, \mathrm{m}")==231e28031179df83089c43565deb96f4 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/5162ca2945f1027dad6dd6a6942f6831.png" alt="Πρόβλημα 3 - Εικόνα 3"/>
```
NEW:
```
\(\alpha\ \mathrm{cm}\)
```
Evidence: hashlib.md5("\alpha \, cm")==5162ca2945f1027dad6dd6a6942f6831 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b7f9dbfea05c83784f8b85149852f08.png" alt="Πρόβλημα 3 - Εικόνα 4"/>
```
NEW:
```
\(\alpha\)
```
Evidence: hashlib.md5("\alpha")==7b7f9dbfea05c83784f8b85149852f08 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 13 — Κύπρος Β΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/37918c831cc8eb470faad1f188849f14.png" alt="Πρόβλημα 4"/>
```
NEW:
```
\(B = A - \frac{1}{2}\)
```
Evidence: hashlib.md5("B = A - \frac{1}{2}")==37918c831cc8eb470faad1f188849f14 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="Πρόβλημα 1"/>
```
NEW:
```
\(A\)
```
Evidence: hashlib.md5("A")==7fc56270e7a70fa81a5935b72eacbe29 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax (display)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6093b370e2585dac2f8cb6e7e412c685.png" alt="Πρόβλημα 1 - Εικόνα 2"/>
```
NEW:
```
\[A=\dfrac{1}{2017}+\dfrac{2}{2017}+\dfrac{3}{2017}+\cdots+\dfrac{2016}{2017}+\dfrac{2017}{2017}\]
```
Evidence: Image 6093b370e2585dac2f8cb6e7e412c685.png downloaded (200) from mathematica.gr and transcribed visually; md5 of several LaTeX spellings tried, no exact match (rendering is identical in content). Value check: see computations below.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c9faf6ead2cd2c2187bd943488de1d0a.png" alt="Πρόβλημα 2"/>
```
NEW:
```
\(\mu\)
```
Evidence: hashlib.md5("\mu")==c9faf6ead2cd2c2187bd943488de1d0a (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8b1d8a79438d0a34634c679fd671d581.png" alt="Πρόβλημα 2 - Εικόνα 2"/>
```
NEW:
```
\(24, 42\)
```
Evidence: hashlib.md5("24, 42")==8b1d8a79438d0a34634c679fd671d581 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a684eceee76fc522773286a895bc8436.png" alt="Πρόβλημα 2 - Εικόνα 3"/>
```
NEW:
```
\(54\)
```
Evidence: hashlib.md5("54")==a684eceee76fc522773286a895bc8436 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/c9faf6ead2cd2c2187bd943488de1d0a.png" alt="Πρόβλημα 2 - Εικόνα 4"/>
```
NEW:
```
\(\mu\)
```
Evidence: hashlib.md5("\mu")==c9faf6ead2cd2c2187bd943488de1d0a (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax (display)
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/eaf050167dc688124eaf2eb1624c25ec.png" alt="Πρόβλημα 2 - Εικόνα 5"/>
```
NEW:
```
\[A=\dfrac{\left(\mu-\dfrac{\mu}{2}\right)}{\dfrac{\mu}{3}+1}\div\dfrac{5-\mu}{\mu}-\dfrac{1}{8}\]
```
Evidence: Image eaf050167dc688124eaf2eb1624c25ec.png downloaded (200) from mathematica.gr and transcribed visually; md5 of several LaTeX spellings tried, no exact match (rendering is identical in content). Value check: see computations below.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3a3ea00cfc35332cedf6e5e9a32e94da.png" alt="Πρόβλημα 3"/>
```
NEW:
```
\(E\)
```
Evidence: hashlib.md5("E")==3a3ea00cfc35332cedf6e5e9a32e94da (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="Πρόβλημα 3 - Εικόνα 2"/>
```
NEW:
```
\(AB\)
```
Evidence: hashlib.md5("AB")==b86fc6b051f63d73de262d4c34e3a0a9 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e85002d766f9a7de586305852c214517.png" alt="Πρόβλημα 3 - Εικόνα 3"/>
```
NEW:
```
\(AB\Gamma\Delta\)
```
Evidence: hashlib.md5("AB\Gamma\Delta")==e85002d766f9a7de586305852c214517 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b6f3104f81e05e3db95dd44388a47b77.png" alt="Πρόβλημα 3 - Εικόνα 4"/>
```
NEW:
```
\(AE = 12 \mathrm{cm}\)
```
Evidence: hashlib.md5("AE = 12 \mathrm{cm}")==b6f3104f81e05e3db95dd44388a47b77 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/ae65dd9c5b437cf6d1513c3abf739866.png" alt="Πρόβλημα 3 - Εικόνα 6"/>
```
NEW:
```
\(AE\Gamma\)
```
Evidence: hashlib.md5("AE\Gamma")==ae65dd9c5b437cf6d1513c3abf739866 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/10cd43f38354afa93bc466ed488728e1.png" alt="Πρόβλημα 3 - Εικόνα 7"/>
```
NEW:
```
\(216 \mathrm{cm}^2\)
```
Evidence: hashlib.md5("216 \mathrm{cm}^2")==10cd43f38354afa93bc466ed488728e1 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2c7f556cd461036797b10c9acc8d51b3.png" alt="Πρόβλημα 3 - Εικόνα 8"/>
```
NEW:
```
\(EB\Gamma\)
```
Evidence: hashlib.md5("EB\Gamma")==2c7f556cd461036797b10c9acc8d51b3 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/18e3cea7a005b85d60745b344184a4a4.png" alt="Πρόβλημα 4"/>
```
NEW:
```
\(10 \mathrm{ml}\)
```
Evidence: hashlib.md5("10 \mathrm{ml}")==18e3cea7a005b85d60745b344184a4a4 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/18e3cea7a005b85d60745b344184a4a4.png" alt="Πρόβλημα 4 - Εικόνα 2"/>
```
NEW:
```
\(10 \mathrm{ml}\)
```
Evidence: hashlib.md5("10 \mathrm{ml}")==18e3cea7a005b85d60745b344184a4a4 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/18e3cea7a005b85d60745b344184a4a4.png" alt="Πρόβλημα 4 - Εικόνα 3"/>
```
NEW:
```
\(10 \mathrm{ml}\)
```
Evidence: hashlib.md5("10 \mathrm{ml}")==18e3cea7a005b85d60745b344184a4a4 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 14 — Κύπρος Α΄ Γυμν.: latexrender → MathJax
OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="http://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7b668361bdb735d091c3b24142815727.png" alt="Πρόβλημα 4 - Εικόνα 4"/>
```
NEW:
```
\(\mathrm{ml}\)
```
Evidence: hashlib.md5("\mathrm{ml}")==7b668361bdb735d091c3b24142815727 (verified in md14AB_report.py); image downloaded from mathematica.gr shows the same.

## 7 — typo
OLD:
```
1. Σχεδιάστε τέσσερεις ημιευθείες
```
NEW:
```
1. Σχεδιάστε τέσσερις ημιευθείες
```
Evidence: Spelling «τέσσερις» (fem. acc.). Official: «Начертите четыре луча OA, OB, OC и OD» (mmo.mccme.ru/2018/okrug/usl_7-11.pdf).

## 7 — Πρόβλημα 2: ασαφής διατύπωση
OLD:
```
Του Κώστα το ένα τρίτο της τιμής του αδιάβροχου, του Νίκου το ένα τέταρτο της τιμής του αδιάβροχου και της Αθηνάς το ένα πέμπτο της τιμής του αδιάβροχου.
```
NEW:
```
Στον Κώστα έλειπε το ένα τρίτο της τιμής του αδιάβροχου, στον Νίκο το ένα τέταρτο και στην Αθηνά το ένα πέμπτο της τιμής του αδιάβροχου.
```
Evidence: Official statement (II этап 7 класс 3.12.2017, mmo.mccme.ru/2018/okrug/usl_7-11.pdf): «им не хватало денег: Рону – трети цены мантии, Гермионе – четверти, а Гарри – одной пятой цены мантии» (= they LACKED 1/3, 1/4, 1/5). Official solution Resh_7.pdf: «Ответ: 36 сиклей». python: lacked-reading → x=36; "had 1/3,1/4,1/5" reading → x=1692/133≈12.72 (non-integer). Current Greek is ambiguous; the new wording matches the original.

## 7 — Πρόβλημα 3: λάθος μετάφραση
OLD:
```
ψευδείς είναι ακριβώς δυο φορές περισσότερες, από τις αληθείς
```
NEW:
```
ψευδείς είναι ακριβώς δύο περισσότερες από τις αληθείς
```
Evidence: Official: «Среди заявлений, сделанных ранее, ложных ровно на два больше, чем истинных» (= exactly TWO MORE false than true, not twice as many). Official answer (Resh_7.pdf): «Ответ: 6». python brute force over 2^13: "two more" → [6]; current Greek "twice as many" → [5]. The post changes the problem.

## 10 — λείπουν δεδομένα
OLD:
```
Ποιο τμήμα της σημαίας είναι κόκκινο;<br />
```
NEW:
```
Ποιο τμήμα της σημαίας είναι κόκκινο; (Το μπλε ορθογώνιο καλύπτει τις επτά πάνω λωρίδες και το $40\%$ του μήκους της σημαίας.)<br />
```
Evidence: Wikipedia raw "Flag of the United States": «Hoist (height) of the canton ("union"): C = 0.5385 (A × 7/13, spanning seven stripes)» and «Fly (width) of the canton: D = 0.76 (B × 2/5, two-fifths of the flag width)». Image shows only 40%/100%. python: red = (4·0,6+3)/13 = 27/65 = 5,4/13 → option δ (only with the 7-stripe fact). Same clarification already used in md10#43.

## 10 — Latin A in alt
OLD:
```
alt="Aμερικανική σημαία"/>
```
NEW:
```
alt="Αμερικανική σημαία"/>
```
Evidence: Latin "A" in «Aμερικανική».

## 12 — stray parenthesis
OLD:
```
</a></p>)</div>
```
NEW:
```
</a></p></div>
```
Evidence: Stray «)» visible after the button (text dump shows «Άνοιγμα του αρχείου σε νέα καρτέλα)»).

## 13 — Latin B
OLD:
```
Ομοίως, ο Bασίλης
```
NEW:
```
Ομοίως, ο Βασίλης
```
Evidence: Latin "B" in «Bασίλης».

## 14 — Latin B
OLD:
```
Ομοίως, ο Bασίλης
```
NEW:
```
Ομοίως, ο Βασίλης
```
Evidence: Latin "B" in «Bασίλης».

## 14 — typo
OLD:
```
είναι σημείο της πλευρά 
```
NEW:
```
είναι σημείο της πλευράς 
```
Evidence: Genitive «της πλευράς».

## 19 — διπλό «των» / span
OLD:
```
<span class="MTConvertedEquation">$\dfrac{2}{5}$ του συνολικού πλήθους των&nbsp;</span>&nbsp;των αγοριών
```
NEW:
```
<span class="MTConvertedEquation">$\dfrac{2}{5}$</span> του συνολικού πλήθους των αγοριών
```
Evidence: Repeated word «των των» and text wrapped inside the equation span. python: 17b=15g → b=15t,g=17t, 200<32t<250 → t=7: 224 μαθητές (105 αγόρια, 119 κορίτσια), 2·105/5 = 6·119/17 = 42 ζευγάρια.

## 18 — λάθος σύνδεσμος (άλλος διαγωνισμός)
OLD:
```
Δείτε <a href="http://www.emeimathias.gr/themata-lyseis-karatheodori/">εδώ</a> τα θέματα και τις λύσεις προηγούμενων ετών.
```
NEW:
```

```
Evidence: The embedded PDF is ΕΜΕ Παράρτημα Ροδόπης «8ος Τοπικός Διαγωνισμός ΚΑΡΑΘΕΟΔΩΡΗ, 11 Νοεμβρίου 2017» (pdftotext of Drive file). The link goes to ΕΜΕ Ημαθίας (a different branch/contest, cf. #1) and that page now lists only 2019, 2020, 2024, 2026 (curl 200, title «Θέματα και Λύσεις - ΚΑΡΑΘΕΟΔΩΡΗ - ΕΜΕ - Ημαθίας»).

## 8 — typo
OLD:
```
Το Πρόγραμμα Μαθηματών
```
NEW:
```
Το Πρόγραμμα Μαθημάτων
```
Evidence: Spelling «Μαθημάτων».

## 2 — νεκρός σύνδεσμος λύσεων
OLD:
```
Κάντε κλικ <a href="https://drive.google.com/file/d/0BwhLP54EMnOjUF9aN2FWSFNKVXZkaFdESnJ2SUNnRFJ1Uy00/view">εδώ</a> για τις λύσεις.
```
NEW:
```
Τα επίσημα θέματα όλων των τάξεων υπάρχουν και στην ιστοσελίδα της ΕΜΕ <a href="https://hms.gr/wp-content/uploads/2023/02/PROBLEMS_EYKLEIDHS_2018_01_20.pdf">εδώ</a>.
```
Evidence: Solutions Drive file 0BwhLP54… → HTTP 401 (restricted). hms.gr/wp-content/uploads/2023/02/PROBLEMS_EYKLEIDHS_2018_01_20.pdf → 200 application/pdf, 5 pages, sections Β΄ ΓΥΜΝΑΣΙΟΥ … Γ΄ ΛΥΚΕΙΟΥ, header «78ος ΠΑΝΕΛΛΗΝΙΟΣ ΜΑΘΗΤΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ … “Ο ΕΥΚΛΕΙΔΗΣ” 20 Ιανουαρίου 2018». No official solutions PDF found (searched hms.gr wp-content).

## Computations (python, md14AB_solve.py / md14AB_gnome.py / md14AB_md5*.py)
- #7: 7.2 (lacked-reading) x=36 = official; 7.3 official «на два больше» → 6 (brute force [6]); 7.4 only (12,3,1) = official «12, 3 и 1»; 7.5 construction x_v=±1±2±4 → all 8 happy, 8 distinct values = official «Ответ: 8».
- #13: Π1 BZ=8, EZ=10 → BE=6, AB=12, (ΔEZ)=192−48−24−48=72 cm²; Π2 bottle 10→30→70→150→310→630 ml; Π3 gcd(630,405)=45 → 14·9=126 πλακάκια; Π4 pairing 1/(7^k+1)+1/(7^{-k}+1)=1 (sympy) → A=4035/2, B=2017.
- #14: Π1 A=1009; Π2 gcd(24,42,54)=6 → μ=3, A=1; Π3 side 36, (EBΓ)=432 cm²; Π4 630 ml.
- #15: L = π·AB/2; M and N are sums of semicircles whose diameters add to AB → each also π·AB/2: all three paths are equal (no answer given in post; statement OK).
- #19: 224 μαθητές, 42 ζευγάρια (integer solution exists, statement consistent).
- #10: red = 27/65 = 5,4/13 (option δ).

## IMG 13
```
Να υπολογίσετε την τιμή της παράστασης \(B = A - \frac{1}{2}\), αν
\[A=\frac{1}{7^{-2017}+1}+\frac{1}{7^{-2016}+1}+\cdots+\frac{1}{7^{0}+1}+\cdots+\frac{1}{7^{2016}+1}+\frac{1}{7^{2017}+1}\]
```
Answer: \(B = 2017\) (python/sympy: each pair k, −k sums to 1, middle term 1/2, so A = 2017 + 1/2).

## DEAD 0
Announcement of an online application form (12ος «Παιχνίδι και Μαθηματικά», 9/3/2018). The only content is a screenshot of a form linking to http://www.hms.gr/?q=node/1265, which now redirects to the hms.gr home page (soft-404, 321626-byte homepage identical for node/1265, 1291, 1292). Event long past; main content gone. (Date check: 9/3/2018 = Friday, python.)

## DEAD 1
Only content is Drive file 0B9sDyuC5W4QXWl9DSUJtXzBIU043US1oMlZJalhmcmFLcExF → HTTP 401 (restricted). Searched emeimathias.gr «Θέματα και Λύσεις – ΚΑΡΑΘΕΟΔΩΡΗ» (only 2019, 2020, 2024, 2026 listed) and web search for «ΕΜΕ Ημαθίας Καραθεοδωρή 2018 Α΄ Γυμνασίου»: no replacement found.

## DEAD 6
All five links (http://www.hms.gr/?q=node/1292…1296) now resolve to the hms.gr home page (soft-404). Searched hms.gr wp-content / web for the Thales 2017–18 winners lists: not found. No other content. (Not a duplicate of md13#48, which is the Euclid 2017–18 winners list; the 1.00 similarity is only the link-list template.)

## DRAFT 5
List of names of minors (Πέλλα, Θαλής 2017–18) with no source link; the official HMS lists are gone (see DEAD 6), so the content cannot be verified.

## DUP 10 md10#43
Same US-flag problem (13 stripes, canton 40%); md10#43 (asks the white part) was already fixed with the full data. KEEP md10#43, DELETE 10. (If #10 is kept, apply the #10 edits above: answer δ = 5,4/13.)

## DUP 11 md13#26
Same book «Καγκουρό: Μαθηματικά για όλους, τόμος 6» (Drive title «Μαθηματικά-για-όλους-τ.62012.pdf» in both: #11 1TtAdnip…, md13#26 174vwLXb…; both 200). md13#26 has cover/authors. KEEP md13#26, DELETE 11.

## DEADLINKS 2
Solutions Drive file 0BwhLP54EMnOjUF9aN2FWSFNKVXZkaFdESnJ2SUNnRFJ1Uy00 → 401 (edit above replaces it with the official problems PDF on hms.gr). Main PDF 1T_gGkU14… → 200 (lisari copy, Β΄ Γυμν.–Γ΄ Λυκ.).

## DEADLINKS 4
http://www.hms.gr/?q=node/1291 (winners per class) → hms.gr home page (soft-404). The main content (school ranking) is still alive: https://goo.gl/u111bt → Google Sheet «ΘΑΛΗΣ 2017-2018 - Κατάταξη σχολείων ανά επιτυχόντες» (200).

## DEADLINKS 8
http://forum.math.uoa.gr/viewtopic.php?f=753&t=19386 → no connection (DNS). eclass.uoa.gr/courses/MATH206/ → 200. Expired announcement (lesson schedule; all dates checked = Saturdays, python).

## RELINK 2
https://drive.google.com/file/d/0BwhLP54EMnOjUF9aN2FWSFNKVXZkaFdESnJ2SUNnRFJ1Uy00/view -> https://hms.gr/wp-content/uploads/2023/02/PROBLEMS_EYKLEIDHS_2018_01_20.pdf (problems only; verified 200 application/pdf; done via the OLD/NEW above)

## TITLE 2: 78ος Πανελλήνιος Μαθηματικός Διαγωνισμός «Ευκλείδης» 2018 - Τα θέματα
(the solutions link is dead; no official solutions found)

## TITLE 4: Κατάταξη των σχολείων με βάση τους διακριθέντες του 78ου διαγωνισμού «Θαλής» της ΕΜΕ
(Latin E in «Eταιρείας»; shortened to ≤100 chars)

## TITLE 8: SEEMOUS 2018 (27/2-4/3/2018) - Μαθήματα προετοιμασίας
Evidence: math.etti.tuiasi.ro/seemous2018/: «12th … SEEMOUS … to be held on 27 February – 4 March 2018, in Iași, Romania» (title had 28/2).

## TITLE 9: Μεθοδολογία επίλυσης προβλημάτων: Αρχή του Περιστερώνα ή Αρχή Dirichlet
(trailing spaces removed)

## TITLE 10: Αμερικανική σημαία: ποιο τμήμα της είναι κόκκινο;
(Latin A in «Aμερικανική»)

## TITLE 12: Ε.Μ.Ε. Παράρτημα Δωδεκανήσου: 8ος Μαθηματικός Διαγωνισμός «Εύδημος» 2017 (Α΄ Γυμνασίου)
(missing «)»; PDF header «8ος ΔΙΑΓΩΝΙΣΜΟΣ ΜΑΘΗΜΑΤΙΚΩΝ Α΄ ΓΥΜΝΑΣΙΟΥ «Ο ΕΥΔΗΜΟΣ» ΣΑΒΒΑΤΟ 11 ΝΟΕΜΒΡΙΟΥ 2017»)

## TITLE 15: Τρεις διαδρομές με ημικύκλια από το Α στο Β: ποια είναι η συντομότερη;

## TITLE 16: Ε.Μ.Ε. Παράρτημα Μαγνησίας: 7ος Τοπικός Διαγωνισμός «Ο Θαλής για την Α΄» 2017 (Α΄ Γυμνασίου)
Evidence: the embedded Drive file 14-o_wBbv… is titled «edited_ΘΕΜΑΤΑ ΘΑΛΗ - Α΄ ΓΥΜΝΑΣΙΟΥ 2017 - ΒΟΛΟΣ.pdf» and its header reads «ΠΑΡΑΡΤΗΜΑ Ν. ΜΑΓΝΗΣΙΑΣ - ΒΟΛΟΣ … 7ος ΤΟΠΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ ΓΙΑ ΜΑΘΗΤΕΣ Α΄ ΓΥΜΝΑΣΙΟΥ … «Ο ΘΑΛΗΣ ΓΙΑ ΤΗΝ Α΄» ΣΑΒΒΑΤΟ 11 ΝΟΕΜΒΡΙΟΥ 2017» (pdftotext, font-encoded but readable). The current title (Σερρών «Διόφαντος») is WRONG: the Serres «Διόφαντος» 2017 paper is post #23.

## TITLE 17: Ε.Μ.Ε. Παράρτημα Ηρακλείου: 6ος Μαθηματικός Διαγωνισμός «Ο Επιμενίδης» 2017 (Α΄ Γυμνασίου)
(missing «)»)

## TITLE 18: Ε.Μ.Ε. Παράρτημα Ροδόπης: 8ος Μαθηματικός Διαγωνισμός «Καραθεοδωρή» 2017 (Α΄ Γυμνασίου)
(PDF header «ΠΑΡΑΡΤΗΜΑ ΡΟΔΟΠΗΣ … 8ος ΤΟΠΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ «ΚΑΡΑΘΕΟΔΩΡΗ» 11 ΝΟΕΜΒΡΙΟΥ 2017 Α ΓΥΜΝΑΣΙΟΥ»)

## TITLE 19: Διαγωνισμός χορού: πόσοι είναι οι μαθητές και πόσα τα ζευγάρια;

## TITLE 21: Ε.Μ.Ε. Ηλείας: 2ος Διαγωνισμός Μαθηματικών «Δημήτρης Ζούνης» 2017 (Α΄ Γυμνασίου)
(PDF header «ΠΑΡΑΡΤΗΜΑ ΝΟΜΟΥ ΗΛΕΙΑΣ … 2ος ΤΟΠΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ … « ΔΗΜΗΤΡΗΣ ΖΟΥΝΗΣ » Σάββατο 11 Νοεμβρίου 2017»; optional)

## TITLE 22: Ε.Μ.Ε. Κέρκυρας: Θέματα και απαντήσεις 1ου Διαγωνισμού «Κώστας Ζερβός» 2017 (Α΄ Γυμνασίου)
(7 zero-width spaces U+200B in current title)

## TITLE 23: Ε.Μ.Ε. Παράρτημα Σερρών: 2ος Μαθηματικός Διαγωνισμός «Διόφαντος» 2017 (Α΄ Γυμνασίου)
(2 zero-width spaces U+200B; PDF header «ΠΑΡΑΡΤΗΜΑ ΣΕΡΡΩΝ … 2ος ΤΟΠΙΚΟΣ ΜΑΘΗΤΙΚΟΣ ΔΙΑΓΩΝΙΣΜΟΣ ΣΤΑ ΜΑΘΗΜΑΤΙΚΑ “ΔΙΟΦΑΝΤΟΣ” 11 Νοεμβρίου 2017»)

## UNVERIFIED
- #13, #14 (Κύπρος, Επαρχιακός 2017 Α΄/Β΄ Γυμν.): official statements not found (web search for the juice problem / cms.org.cy / AoPS Cyprus Juniors Provincial index). All problems were re-solved and are consistent with integer answers (72 cm², 630 ml, 126, 2017; 1009, μ=3 → 1, 432 cm², 630 ml); no answers are given in the posts.
- #13/#14 display formulas 6093b3… and eaf050… : md5 not matched for any LaTeX spelling tried; transcribed from the downloaded images (content certain, exact source spelling not).
- #9: attribution «Περιοδικό Ευκλείδης Α΄ τ. 92» not checked against the HMS index (PDF by Π. Κυράνας, Κ. Σάλαρης, Drive 200, «EYKLEIDHS_A_T92.pdf»). Content fine.
- #20 answers link (mathematica.gr file.php?id=71769) → 200 PDF «ΛΥΣΕΙΣ … ΘΑΛΗΣ ΓΙΑ ΜΑΘΗΤΕΣ Α΄ ΤΑΞΗΣ ΓΥΜΝΑΣΙΟΥ» (OK, just noted).

## Notes (no action needed)
- Drive files checked (/view): 200 for #2 main, #3, #9, #11, #12, #16, #17, #18, #20, #21 (+answers 1QGH… 200), #22, #23, #24; 401 for #1 and #2 solutions.
- #15: math uses Greek Α, Β (U+0391/0392) while the image labels are Latin A, B; harmless.
- #13 and #14 contain the same juice problem (both grades in the Cyprus paper) – not a duplicate post.
- No AI artifacts, no raw LaTeX, no author names in titles.

## DESC
- 0: Ανακοίνωση για την ηλεκτρονική αίτηση συμμετοχής σχολείων στον 12ο μαθητικό διαγωνισμό «Παιχνίδι και Μαθηματικά» της 9ης Μαρτίου 2018.
- 1: Τα θέματα του μαθηματικού διαγωνισμού «Κ. Καραθεοδωρή» 2018 για την Α΄ Γυμνασίου από το παράρτημα Ημαθίας της ΕΜΕ.
- 2: Τα θέματα του 78ου Πανελλήνιου Μαθηματικού Διαγωνισμού «Ευκλείδης» της ΕΜΕ (20 Ιανουαρίου 2018) σε αρχείο PDF.
- 3: Τα θέματα του 6ου Βοιωτικού Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευάγγελος Σταμάτης ΙΙ» της 20ής Ιανουαρίου 2018.
- 4: Κατάταξη των σχολείων με βάση τον αριθμό των μαθητών τους που πέρασαν από τον «Θαλή» 2017-18 στην επόμενη φάση.
- 5: Τα ονόματα των μαθητών του νομού Πέλλας που διακρίθηκαν στον 78ο Πανελλήνιο Μαθηματικό Διαγωνισμό «Θαλής» 2017-2018.
- 6: Σύνδεσμοι προς τους επιτυχόντες του διαγωνισμού «Θαλής» 2017-2018 της ΕΜΕ ανά τάξη, από τη Β΄ Γυμνασίου έως τη Γ΄ Λυκείου.
- 7: Τα πέντε θέματα της 7ης τάξης της δεύτερης φάσης της Πανρωσικής Ολυμπιάδας Μαθηματικών 2017-2018, σε ελληνική μετάφραση.
- 8: Πρόγραμμα μαθημάτων προετοιμασίας στην ΕΜΕ για φοιτητές που θα πάρουν μέρος στον διαγωνισμό SEEMOUS 2018 στη Ρουμανία.
- 9: Άρθρο του περιοδικού Ευκλείδης Α΄ για την Αρχή του Περιστερώνα (Αρχή Dirichlet) ως μέθοδο επίλυσης προβλημάτων.
- 10: Πρόβλημα με την αμερικανική σημαία των 13 λωρίδων: ποιο κλάσμα της επιφάνειάς της είναι κόκκινο; Τέσσερις επιλογές απάντησης.
- 11: Ο έκτος τόμος της σειράς «Καγκουρό: Μαθηματικά για όλους» σε αρχείο PDF για προετοιμασία στους μαθηματικούς διαγωνισμούς.
- 12: Τα θέματα του 8ου Μαθηματικού Διαγωνισμού «Εύδημος» 2017 για την Α΄ Γυμνασίου από το παράρτημα Δωδεκανήσου της ΕΜΕ.
- 13: Τα τέσσερα προβλήματα του Επαρχιακού Διαγωνισμού Μαθηματικών Β΄ Γυμνασίου 2017 της Κύπρου: εμβαδόν, χυμός, πλακάκια, άθροισμα.
- 14: Τα τέσσερα προβλήματα του Επαρχιακού Διαγωνισμού Μαθηματικών Α΄ Γυμνασίου 2017 της Κύπρου, με άθροισμα κλασμάτων και τετράγωνο.
- 15: Τρεις διαδρομές από το Α στο Β αποτελούνται από ημικύκλια. Ποια από αυτές είναι η συντομότερη;
- 16: Τα θέματα του διαγωνισμού μαθηματικών για την Α΄ Γυμνασίου του Νοεμβρίου 2017 σε αρχείο PDF.
- 17: Τα θέματα του 6ου Μαθηματικού Διαγωνισμού «Ο Επιμενίδης» 2017 για την Α΄ Γυμνασίου από το παράρτημα Ηρακλείου της ΕΜΕ.
- 18: Τα θέματα του 8ου Μαθηματικού Διαγωνισμού «Καραθεοδωρή» 2017 για μαθητές της Α΄ Γυμνασίου σε αρχείο PDF.
- 19: Σε διαγωνισμό χορού συμμετέχουν τα 2/5 των αγοριών και τα 6/17 των κοριτσιών ενός σχολείου. Πόσοι είναι οι μαθητές και τα ζευγάρια;
- 20: Τα θέματα του διαγωνισμού «Θαλής» για την Α΄ Γυμνασίου 2017 του παραρτήματος Κεντρικής Μακεδονίας της ΕΜΕ, με τις απαντήσεις.
- 21: Τα θέματα του 2ου Διαγωνισμού Μαθηματικών «Δημήτρης Ζούνης» 2017 για την Α΄ Γυμνασίου, με σύνδεσμο για τις απαντήσεις.
- 22: Τα θέματα και οι απαντήσεις του 1ου Μαθηματικού Διαγωνισμού «Κώστας Ζερβός» 2017 για μαθητές της Α΄ Γυμνασίου.
- 23: Τα θέματα του 2ου Μαθηματικού Διαγωνισμού «Διόφαντος» 2017 για μαθητές της Α΄ Γυμνασίου σε αρχείο PDF.
- 24: Τα θέματα του 7ου Βοιωτικού Μαθητικού Διαγωνισμού στα Μαθηματικά «Ευάγγελος Σταμάτης Ι» για την Α΄ Γυμνασίου.
