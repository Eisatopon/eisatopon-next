# un6 group D: posts 75–99

## DUP un6#76 7509547276201637438 live 8320097787140994867
KEEP 8320097787140994867, DELETE un6#76 7509547276201637438. Same figure and same question (six equal right triangles around a regular pentagon, find the hypotenuse); #76 has side α, the live post side 4. The answer, also for side α, goes into the kept post, un6_live_D.md.

## DUP un6#77 1536396131573455679 live 3729031623230838841
KEEP 3729031623230838841, DELETE un6#77 1536396131573455679. Same riddle from Quantum (diagonals of a convex heptagon without a triangle); the live post has a precise statement, hint and answer 10 (checked by exhaustive search).

## DUP un6#78 6263451438460473739 live 6269166723868589927
KEEP 6269166723868589927, DELETE un6#78 6263451438460473739. Same picture, same sentence, same source (Quantum). Answer for the kept post in un6_live_D.md.

## DUP un6#89 2491647495727905671 live 1743526620010957675
KEEP 1743526620010957675, DELETE un6#89 2491647495727905671. Same problem (angles 90° + x and 2x, DC = AB, find x) with other letters; #89 has no statement, only a second solution. That solution and its figure go into the kept post, un6_live_D.md.

## DUP un6#94 4199233874009316586 live 4663553812877626923
KEEP 4663553812877626923, DELETE un6#94 4199233874009316586. Same question (antipodal points of the equator with equal temperature); the live post has hint and proof.

## DUP un6#97 5023632876106492480 live 8055587409036016368
KEEP 8055587409036016368, DELETE un6#97 5023632876106492480. Same axiom of Pasch with the same introduction. The only extra of #97, «but not both», goes into the kept post, un6_live_D.md.

All six kept live posts answer 200 (curl) and none is marked DELETE in the reports un1–un5. No duplicates for the other posts: #75 is not 2233911910911542107 (squares on the sides of a right triangle); #84 is a PDF with two proofs of its own; #86, #88, #90, #91 are solutions of live problem posts that have no solution, they are kept with the statement added and get a link from the problem post (un6_live_D.md).

## 75 — smallest circle around three squares
OLD:
```
alt="Ο ελάχιστος κύκλος που περιέχει τρία μοναδιαία τετράγωνα 🔵📐"
```
NEW:
```
alt="Κίτρινο και μπλε τετράγωνο δίπλα δίπλα και πάνω τους, στη μέση, ένα τρίτο τετράγωνο, μισό κόκκινο και μισό πράσινο"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
που μπορεί να περιέχει <strong data-end="325" data-start="313">ολόκληρο</strong> το σχήμα.</div>
```
NEW:
```
που μπορεί να περιέχει <strong data-end="325" data-start="313">ολόκληρο</strong> το σχήμα. Δύο τετράγωνα βρίσκονται το ένα δίπλα στο άλλο και το τρίτο πατά ακριβώς στη μέση τους (στην εικόνα είναι μισό κόκκινο και μισό πράσινο).</div>
```
Evidence: The picture: top square from x = −1/2 to 1/2 over two unit squares; the text did not say how the squares lie.

OLD:
```
</div><p></p>
</article>
```
NEW:
```
</div><p></p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Βάζουμε άξονες με αρχή το μέσο της κάτω πλευράς του σχήματος. Οι πιο απομακρυσμένες κορυφές είναι οι $(\pm1,0)$ κάτω και οι $(\pm\tfrac12,2)$ πάνω.</p>
<p style="text-align: justify;">Λόγω συμμετρίας το κέντρο του κύκλου είναι ένα σημείο $(0,y)$. Ο μικρότερος κύκλος περνά και από τις τέσσερις κορυφές, άρα $$1+y^2=\tfrac14+(2-y)^2.$$ Από εδώ $y=\dfrac{13}{16}$.</p>
<p style="text-align: justify;">Επομένως $$R=\sqrt{1+\left(\tfrac{13}{16}\right)^2}=\frac{5\sqrt{17}}{16}\approx1{,}288.$$ Οι υπόλοιπες κορυφές, οι $(\pm1,1)$, απέχουν από το κέντρο περίπου $1{,}017$, άρα είναι μέσα στον κύκλο.</p>
</details>
</article>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: «75 r= 5*sqrt(17)/16 1.288470508», numerical minimisation over the centre: (0, 0.8125), 1.28847050801; distance of (±1,1) = 1.01743.

## 79 — IMO Shortlist 2001 G5
OLD:
```
Έστω ένα οξυγώνιο τρίγωνο ABC. Πάνω στις πλευρές του κατασκευάζουμε εξωτερικά ισοσκελή τρίγωνα DAC,EAB,FBC με DA=DC,EA=EB,FB=FC, τέτοια ώστε</div><span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">∠</mi><mi>A</mi><mi>D</mi><mi>C</mi><mo>=</mo><mn>2</mn><mi mathvariant="normal">∠</mi><mi>B</mi><mi>A</mi><mi>C</mi><mo separator="true">,</mo><mspace width="1em"></mspace><mi mathvariant="normal">∠</mi><mi>B</mi><mi>E</mi><mi>A</mi><mo>=</mo><mn>2</mn><mi mathvariant="normal">∠</mi><mi>A</mi><mi>B</mi><mi>C</mi><mo separator="true">,</mo><mspace width="1em"></mspace><mi mathvariant="normal">∠</mi><mi>C</mi><mi>F</mi><mi>B</mi><mo>=</mo><mn>2</mn><mi mathvariant="normal">∠</mi><mi>A</mi><mi>C</mi><mi>B</mi><mi mathvariant="normal">.</mi></mrow><annotation encoding="application/x-tex">\angle ADC = 2\angle BAC, \quad 
\angle BEA = 2\angle ABC, \quad 
\angle CFB = 2\angle ACB.</annotation></semantics></math></span></span></span>
```
NEW:
```
Έστω οξυγώνιο τρίγωνο $ABC$. Πάνω στις πλευρές του κατασκευάζουμε εξωτερικά τα ισοσκελή τρίγωνα $DAC$, $EAB$, $FBC$ με $DA=DC$, $EA=EB$, $FB=FC$, τέτοια ώστε</div><div>$$\begin{aligned}\angle ADC&amp;=2\angle BAC,\\ \angle BEA&amp;=2\angle ABC,\\ \angle CFB&amp;=2\angle ACB.\end{aligned}$$</div>
```
Evidence: Same statement as before in LaTeX instead of leftover MathML/KaTeX markup.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjP3ellV5t6IMDMpZoz1D_DGyA027i9lzGi2CmLZ9JViEP93jssdlOn-mSgo90WA0xqNgqhL8T0a9yinO_lTZ32hR9xwfhYXB9Iuipk5ulct0VK6u37sWU2S2_IuaIs5hAX2aJB-42iA5ZErDO1xa0OYwIcAZ0chXUiBycc1gzTW_hme5ZqJrD6WLUFwGM/s388/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" imageanchor="1" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:380px;max-width:100%;" border="0" data-original-height="285" data-original-width="388" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjP3ellV5t6IMDMpZoz1D_DGyA027i9lzGi2CmLZ9JViEP93jssdlOn-mSgo90WA0xqNgqhL8T0a9yinO_lTZ32hR9xwfhYXB9Iuipk5ulct0VK6u37sWU2S2_IuaIs5hAX2aJB-42iA5ZErDO1xa0OYwIcAZ0chXUiBycc1gzTW_hme5ZqJrD6WLUFwGM/s1600/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" alt="Εξωτερικά Ισοσκελή και Ένα Σταθερό Άθροισμα"/></a></div>
```
NEW:
```
<div style="text-align: center;"><svg viewBox="0 0 350 420" width="350" style="max-width:100%;height:auto;" role="img" aria-label="Τρίγωνο ABC, τα εξωτερικά ισοσκελή τρίγωνα DAC, EAB, FBC, το τρίγωνο DEF και τα σημεία D′, E′, F′" xmlns="http://www.w3.org/2000/svg" font-family="Arial,sans-serif" font-size="16"><polygon points="127.7,25.0 25.0,306.2 306.2,306.2" fill="#fff3c4" stroke="#263238" stroke-width="2"/><line x1="127.7" y1="25.0" x2="325.0" y2="97.1" stroke="#1565c0" stroke-width="2"/><line x1="325.0" y1="97.1" x2="306.2" y2="306.2" stroke="#1565c0" stroke-width="2"/><line x1="25.0" y1="306.2" x2="25.0" y2="146.9" stroke="#1565c0" stroke-width="2"/><line x1="25.0" y1="146.9" x2="127.7" y2="25.0" stroke="#1565c0" stroke-width="2"/><line x1="306.2" y1="306.2" x2="165.6" y2="395.5" stroke="#1565c0" stroke-width="2"/><line x1="165.6" y1="395.5" x2="25.0" y2="306.2" stroke="#1565c0" stroke-width="2"/><line x1="325.0" y1="97.1" x2="25.0" y2="146.9" stroke="#c62828" stroke-width="2"/><line x1="25.0" y1="146.9" x2="165.6" y2="395.5" stroke="#c62828" stroke-width="2"/><line x1="165.6" y1="395.5" x2="325.0" y2="97.1" stroke="#c62828" stroke-width="2"/><line x1="325.0" y1="97.1" x2="25.0" y2="306.2" stroke="#607d8b" stroke-width="1.5" stroke-dasharray="6 4"/><line x1="25.0" y1="146.9" x2="306.2" y2="306.2" stroke="#607d8b" stroke-width="1.5" stroke-dasharray="6 4"/><line x1="165.6" y1="395.5" x2="127.7" y2="25.0" stroke="#607d8b" stroke-width="1.5" stroke-dasharray="6 4"/><circle cx="127.7" cy="25.0" r="3.5" fill="#263238"/><text x="127.7" y="16.0" text-anchor="middle">A</text><circle cx="25.0" cy="306.2" r="3.5" fill="#263238"/><text x="12.0" y="312.2" text-anchor="middle">B</text><circle cx="306.2" cy="306.2" r="3.5" fill="#263238"/><text x="320.2" y="314.2" text-anchor="middle">C</text><circle cx="325.0" cy="97.1" r="3.5" fill="#263238"/><text x="338.0" y="97.1" text-anchor="middle">D</text><circle cx="25.0" cy="146.9" r="3.5" fill="#263238"/><text x="12.0" y="146.9" text-anchor="middle">E</text><circle cx="165.6" cy="395.5" r="3.5" fill="#263238"/><text x="167.6" y="415.5" text-anchor="middle">F</text><circle cx="89.6" cy="261.2" r="3.5" fill="#263238"/><text x="85.6" y="281.2" text-anchor="middle">D′</text><circle cx="234.9" cy="265.8" r="3.5" fill="#263238"/><text x="254.9" y="271.8" text-anchor="middle">E′</text><circle cx="138.3" cy="128.1" r="3.5" fill="#263238"/><text x="150.3" y="118.1" text-anchor="middle">F′</text></svg></div>
```
Evidence: AoPS wiki lists the text as «2001 IMO Shortlist Problems/G5» (https://artofproblemsolving.com/wiki/index.php/2001_IMO_Shortlist_Problems/G5) and the other one as «2001 IMO Problems/Problem 5». The picture is a black card «IMO 2001 Problem 5», which is wrong: Problem 5 of IMO 2001 is another problem (triangle with ∠BAC = 60°, bisectors AP, BQ, AB + BP = AQ + QB); this one is G5 of the 2001 shortlist. It is replaced by an exact figure computed from coordinates (un6D_build.py prints the sum for the drawn figure); kalva solution page sh01g5: «Answer: 4.».

OLD:
```
<ul style="text-align: left;"><li>$D′ = DB∩EF$</li><li>$E′ = EC∩DF$</li><li>$F′ = FA∩DE$</li></ul>
```
NEW:
```
<ul style="text-align: left;"><li>$D'=DB\cap EF$</li><li>$E'=EC\cap DF$</li><li>$F'=FA\cap DE$</li></ul>
```
Evidence: Formulas in LaTeX like the rest.

OLD:
```
<span class="katex-display"><span class="katex"><span class="katex-mathml">Να βρείτε την τιμή του αθροίσματος<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mrow><mi>D</mi><mi>B</mi></mrow><mrow><mi>D</mi><msup><mi>D</mi><mo lspace="0em" mathvariant="normal" rspace="0em">′</mo></msup></mrow></mfrac><mtext>  </mtext><mo>+</mo><mtext>  </mtext><mfrac><mrow><mi>E</mi><mi>C</mi></mrow><mrow><mi>E</mi><msup><mi>E</mi><mo lspace="0em" mathvariant="normal" rspace="0em">′</mo></msup></mrow></mfrac><mtext>  </mtext><mo>+</mo><mtext>  </mtext><mfrac><mrow><mi>F</mi><mi>A</mi></mrow><mrow><mi>F</mi><msup><mi>F</mi><mo lspace="0em" mathvariant="normal" rspace="0em">′</mo></msup></mrow></mfrac><mtext> </mtext><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span>
```
NEW:
```
Να βρείτε την τιμή του αθροίσματος $$\frac{DB}{DD'}+\frac{EC}{EE'}+\frac{FA}{FF'}.$$
```
Evidence: Same expression, LaTeX instead of MathML.

OLD:
```
<b>IMO 2001/G5</b></div></div>
```
NEW:
```
<b>IMO Shortlist 2001, G5</b></div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Επειδή το τρίγωνο είναι οξυγώνιο, οι γωνίες $\angle ADC$, $\angle BEA$, $\angle CFB$ είναι μικρότερες από $180^\circ$ και έχουν άθροισμα $2\cdot180^\circ=360^\circ$. Επίσης $\angle DAC=90^\circ-\angle A$ και $\angle EAB=90^\circ-\angle B$, οπότε $\angle DAE=180^\circ-\angle B\lt180^\circ$. Όμοια για τις άλλες κορυφές, άρα το $DAEBFC$ είναι κυρτό εξάγωνο.</p>
<p style="text-align: justify;">Γράφουμε τους κύκλους με κέντρα $D$, $E$, $F$ που περνούν από τα ζεύγη $A,C$ · $A,B$ · $B,C$. Αφού οι τρεις επίκεντρες γωνίες έχουν άθροισμα $360^\circ$, οι κύκλοι περνούν από ένα κοινό σημείο $O$. Το $O$ είναι το συμμετρικό του $A$ ως προς την $DE$, του $B$ ως προς την $EF$ και του $C$ ως προς την $DF$.</p>
<p style="text-align: justify;">Επομένως $$\begin{aligned}\frac{DB}{DD'}&amp;=1+\frac{D'B}{DD'}=1+\frac{(EFB)}{(EFD)}\\ &amp;=1+\frac{(OEF)}{(DEF)}.\end{aligned}$$ Με τον ίδιο τρόπο βρίσκουμε τους άλλους δύο λόγους και προσθέτουμε: $$3+\frac{(OEF)+(ODF)+(ODE)}{(DEF)}=4.$$</p>
</details></div>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: three random acute triangles give 4.0, 4.0, 4.0. Shortlist numbering: the angle problem of IMO 2001 day 2 is a different one (see above).

## 80 — similar isosceles triangles
OLD:
```
Τα ισοσκελή $(OA=OS=a, OB=OT=b, a&gt;b)$&nbsp;τρίγωνα $OAS, OBT$&nbsp;είναι όμοια.</div>
```
NEW:
```
Τα ισοσκελή τρίγωνα $OAS$ και $OBT$, με $OA=OS=a$, $OB=OT=b$ και $a\gt b$, είναι όμοια. Το $B$ βρίσκεται πάνω στην πλευρά $OA$ και το $T$ πάνω στην $OS$, όπως στο σχήμα.</div>
```
Evidence: The figure cannot be loaded (next edit), so the position of the points has to be in words. The claims α and β depend on it: with ∠BOS smaller than the common angle they can fail.

OLD:
```
<div class="separator" style="clear: both; text-align: center;">
<a href="https://www.mathematica.gr/forum/download/file.php?id=82413" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" border="0" src="https://www.mathematica.gr/forum/download/file.php?id=82413" alt="Όμοια ισοσκελή"/></a></div>
```
NEW:
```
<div style="text-align: center;"><svg viewBox="0 0 340 242" width="340" style="max-width:100%;height:auto;" role="img" aria-label="Ισοσκελή τρίγωνα OAS και OBT με κοινή γωνία O και το τμήμα BS" xmlns="http://www.w3.org/2000/svg" font-family="Arial,sans-serif" font-size="16"><line x1="25.0" y1="212.4" x2="305.0" y2="212.4" stroke="#263238" stroke-width="2"/><line x1="25.0" y1="212.4" x2="233.1" y2="25.0" stroke="#263238" stroke-width="2"/><line x1="305.0" y1="212.4" x2="233.1" y2="25.0" stroke="#1565c0" stroke-width="2"/><line x1="175.0" y1="212.4" x2="136.5" y2="112.0" stroke="#1565c0" stroke-width="2"/><line x1="175.0" y1="212.4" x2="233.1" y2="25.0" stroke="#c62828" stroke-width="2.5"/><circle cx="25.0" cy="212.4" r="3.5" fill="#263238"/><text x="19.0" y="232.4" text-anchor="middle">O</text><circle cx="305.0" cy="212.4" r="3.5" fill="#263238"/><text x="305.0" y="232.4" text-anchor="middle">A</text><circle cx="175.0" cy="212.4" r="3.5" fill="#263238"/><text x="175.0" y="232.4" text-anchor="middle">B</text><circle cx="233.1" cy="25.0" r="3.5" fill="#263238"/><text x="247.1" y="27.0" text-anchor="middle">S</text><circle cx="136.5" cy="112.0" r="3.5" fill="#263238"/><text x="128.5" y="104.0" text-anchor="middle">T</text></svg></div>
```
Evidence: https://www.mathematica.gr/forum/download/file.php?id=82413 returns to a direct request an HTML page «Just a moment…» (browser check), not a picture, so an <img> pointing to it stays empty. New exact figure drawn.

OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2ea5dc79c1be201bf87175214d8e04aa.png" alt="Όμοια ισοσκελή - Εικόνα 2"/>
```
NEW:
```
$BS\gt BT$.
```
Evidence: Formula picture read: BS > BT.

OLD:
```
&nbsp;&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d07a3fa286877b3b1410a00fa4dc6316.png" alt="Όμοια ισοσκελή - Εικόνα 3"/>
```
NEW:
```
$$BS\gt\frac{BT+AS}{2}.$$
```
Evidence: Formula picture read: BS > (BT+AS)/2.

OLD:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f1fe06abb8d6c2b79729130349029283.png" alt="Όμοια ισοσκελή - Εικόνα 4"/>;</div>
```
NEW:
```
$BS=AS$;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Έστω $\theta$ η κοινή γωνία $O$ και $s=\sin\dfrac{\theta}{2}$, με $0\lt s\lt1$. Τότε $BT=2bs$ και $AS=2as$, ενώ από τον νόμο των συνημιτόνων στο τρίγωνο $OBS$ $$BS^2=(a-b)^2+4abs^2.$$</p>
<p style="text-align: justify;">α) Αφού $a\gt b$, είναι $BS^2\gt4abs^2\gt4b^2s^2=BT^2$.</p>
<p style="text-align: justify;">β) Ο μέσος όρος των $BT$ και $AS$ είναι $(a+b)s$. Έχουμε $$BS^2-(a+b)^2s^2=(a-b)^2(1-s^2)\gt0.$$</p>
<p style="text-align: justify;">γ) Ναι. Η $BS=AS$ γράφεται $(a-b)^2=4a(a-b)s^2$, δηλαδή $$\sin\frac{\theta}{2}=\frac12\sqrt{1-\frac ba}.$$ Για κάθε $a\gt b$ υπάρχει ακριβώς μία τέτοια γωνία $\theta$. Για παράδειγμα, αν $a=2b$, τότε $\theta\approx41{,}4^\circ$.</p>
</details>
```
Evidence: Formula picture read: BS = AS. /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: random a, b, θ give True for α and β; for a = 2, b = 1, θ = 41.40962210927086° BS = AS = 1.4142135623730951.

## 81 — similar triangles in a rhombus
OLD:
```
alt="Όμοια τρίγωνα"
```
NEW:
```
alt="Ρόμβος ADFG με τις διαγωνίους AF και DG και το ύψος AE. Το τρίγωνο ABC είναι πράσινο"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
αι το $AE$ είναι ένα ύψος του ρόμβου.&nbsp;</div>
```
NEW:
```
αι το $AE$ είναι ένα ύψος του ρόμβου. Οι διαγώνιοι $AF$ και $DG$ τέμνονται στο $C$, και η $DG$ τέμνει το ύψος $AE$ στο $B$.</div>
```
Evidence: B and C appear only in the picture (read there).

OLD:
```
(Ε) $8$</div>
```
NEW:
```
(Ε) $8$</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Οι διαγώνιοι του ρόμβου τέμνονται κάθετα, άρα το $ABC$ είναι ορθογώνιο στο $C$. Έστω $\angle ADC=\theta$, η μισή γωνία του ρόμβου. Από το ορθογώνιο τρίγωνο $ADC$ είναι $\angle DAF=\angle AFD=90^\circ-\theta$, οπότε από το ορθογώνιο $AEF$ προκύπτει $\angle BAC=\theta$. Το $ABC$ έχει λοιπόν γωνίες $\theta$, $90^\circ-\theta$, $90^\circ$.</p>
<p style="text-align: justify;">Τις ίδιες γωνίες έχουν:</p>
<ul><li>τα τέσσερα ίσα τρίγωνα των διαγωνίων: $ACD$, $CDF$, $CFG$, $ACG$,</li><li>το $AEF$,</li><li>το $BDE$, με ορθή γωνία στο $E$,</li><li>το $ABG$, με ορθή γωνία στο $A$, αφού $AE\perp DF$ και $AG\parallel DF$.</li></ul>
<p style="text-align: justify;">Είναι $7$ τρίγωνα: σωστή απάντηση η (Δ).</p>
</details>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py enumerates all triangles of the figure (θ = 31°): similar are ACD, ACG, CDF, CFG, AEF, BDE, ABG, 7 besides ABC.

## 82 — loci of C and D
OLD:
```
δύο σημεία $Α$ και $Β$ στο επίπεδο, με $ΑΒ = 5$. Επιλέγουμε τα σημεία $C$ και $D$ του επιπέδου, έτσι ώστε στο&nbsp;<div
```
NEW:
```
δύο σημεία $A$ και $B$ στο επίπεδο, με $AB = 5$.<div
```
Evidence: Greek letters Α, Β in math; the picture (a decoration) cut the sentence in two.

OLD:
```
alt="Περιεκτικές καμπύλες"
```
NEW:
```
alt="Σκίτσο: γέρος καθηγητής σκέφτεται μπροστά σε πίνακα που γράφει «Τι κάνουμε τώρα;»"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
>τετράπλευρο $ABCD$ που προκύπτει να έχουμε&nbsp;</div>
```
NEW:
```
>Επιλέγουμε τα σημεία $C$ και $D$ του επιπέδου, έτσι ώστε στο τετράπλευρο $ABCD$ που προκύπτει να έχουμε</div>
```
Evidence: The sentence put together again.

OLD:
```
τις δυνατές θέσεις των $C$ και $D$.</div>
```
NEW:
```
τις δυνατές θέσεις των $C$ και $D$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Αφού $DA=1$, το $D$ βρίσκεται στον κύκλο με κέντρο $A$ και ακτίνα $1$. Αφού $BC=6$, το $C$ βρίσκεται στον κύκλο με κέντρο $B$ και ακτίνα $6$. Μένει να ελέγξουμε την απόσταση $CD=4$.</p>
<p style="text-align: justify;"><b>Το $D$.</b> Για κάθε σημείο του κύκλου $(A,1)$ είναι $4\le BD\le6$. Τότε υπάρχει πάντα σημείο $C$ με $BC=6$ και $CD=4$, γιατί $6-4\lt BD\lt6+4$. Άρα το $D$ διαγράφει ολόκληρο τον κύκλο.</p>
<p style="text-align: justify;"><b>Το $C$.</b> Από την τριγωνική ανισότητα στα $A$, $D$, $C$ πρέπει $4-1\le AC\le4+1$, δηλαδή $3\le AC\le5$. Από τον νόμο των συνημιτόνων στο $ABC$ $$\cos\angle ABC=\frac{61-AC^2}{60},$$ οπότε η γωνία $ABC$ παίρνει τιμές από περίπου $29{,}93^\circ$ ως $53{,}13^\circ$. Το $C$ διαγράφει δύο τόξα του κύκλου $(B,6)$, συμμετρικά ως προς την $AB$.</p>
<div style="text-align: center;"><svg viewBox="0 0 350 300" width="350" style="max-width:100%;height:auto;" role="img" aria-label="Μπλε κύκλος με κέντρο A και ακτίνα 1 για το D και δύο κόκκινα τόξα του κύκλου με κέντρο B και ακτίνα 6 για το C" xmlns="http://www.w3.org/2000/svg" font-family="Arial,sans-serif" font-size="16"><circle cx="200" cy="150" r="132" fill="none" stroke="#90a4ae" stroke-width="1.5" stroke-dasharray="6 4"/><circle cx="90" cy="150" r="22" fill="none" stroke="#1565c0" stroke-width="4"/><path d="M 85.6 84.1 A 132 132 0 0 1 120.8 44.4" fill="none" stroke="#c62828" stroke-width="5"/><path d="M 85.6 215.9 A 132 132 0 0 0 120.8 255.6" fill="none" stroke="#c62828" stroke-width="5"/><line x1="90.0" y1="150.0" x2="200.0" y2="150.0" stroke="#263238" stroke-width="2"/><circle cx="90.0" cy="150.0" r="3.5" fill="#263238"/><circle cx="200.0" cy="150.0" r="3.5" fill="#263238"/><text x="98.0" y="145.0" text-anchor="middle">A</text><text x="212.0" y="168.0" text-anchor="middle">B</text><text x="45.0" y="155.0" text-anchor="middle">D</text><text x="87.2" y="56.5" text-anchor="middle">C</text><text x="87.2" y="253.5" text-anchor="middle">C</text></svg></div>
<p style="text-align: justify;">Στις ακραίες θέσεις, όπου τρία σημεία γίνονται συνευθειακά, το τετράπλευρο εκφυλίζεται.</p>
</details>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: AC = 3 → 29.926434866614244° (cos 52/60), AC = 5 → 53.13010235415599° (cos 36/60). The curves of the figure are computed from these cosines.

## 83 — rhombus on two hyperbolas
OLD:
```
<p data-end="627" data-start="533">Στο σχήμα, οι <strong data-end="574" data-start="563">κορυφές</strong> του <strong data-end="598" data-start="579">ρόμβου <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>A</mi><mi>B</mi><mi>C</mi><mi>D</mi></mrow><annotation encoding="application/x-tex">ABCD</annotation></semantics></math></span></span></strong>&nbsp;κείνται πάνω στις καμπύλες</p><p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>y</mi><mo>=</mo><mfrac><msub><mi>k</mi><mn>1</mn></msub><mi>x</mi></mfrac><mspace width="1em"></mspace><mtext>και</mtext><mspace width="1em"></mspace><mi>y</mi><mo>=</mo><mfrac><msub><mi>k</mi><mn>2</mn></msub><mi>x</mi></mfrac><mi mathvariant="normal">.</mi></mrow><annotation encoding="application/x-tex">y=\frac{k_1}{x}\quad \text{και}\quad y=\frac{k_2}{x}.</annotation></semantics></math></span></span></span></p><p data-end="785" data-start="688"></p>
```
NEW:
```
<p>Στο σχήμα, οι κορυφές του ρόμβου $ABCD$ βρίσκονται πάνω στις καμπύλες $$y=\frac{k_1}{x}\quad\text{και}\quad y=\frac{k_2}{x},$$ τα $B$ και $D$ στην πρώτη, τα $A$ και $C$ στη δεύτερη.</p>
```
Evidence: Same sentence in LaTeX instead of leftover MathML; which vertices lie on which curve is read from the picture (y = k₁/x in quadrants I and III carries D and B).

OLD:
```
alt="Ρόμβος με Κορυφές σε Υπερβολές"
```
NEW:
```
alt="Δύο υπερβολές, y = k₁/x στο 1ο και 3ο τεταρτημόριο και y = k₂/x στο 2ο και 4ο, και ρόμβος ABCD με κορυφές πάνω τους"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
Αν <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi mathvariant="normal">∣</mi><mi mathvariant="normal">∠</mi><mi>B</mi><mi>C</mi><mi>D</mi><mi mathvariant="normal">∣</mi><mo>=</mo><msup><mn>120</mn><mo>∘</mo></msup></mrow><annotation encoding="application/x-tex">|\angle BCD|=120^\circ</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord">∣</span></span></span></span>, να προσδιοριστεί η τιμή του <strong data-end="784" data-start="747"><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo fence="true">∣</mo><mstyle displaystyle="true" scriptlevel="0"><mfrac><msub><mi>k</mi><mn>1</mn></msub><msub><mi>k</mi><mn>2</mn></msub></mfrac></mstyle><mo fence="true">∣</mo></mrow><annotation encoding="application/x-tex">\left|\dfrac{k_1}{k_2}\right|</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="minner"><span class="mclose"><span class="delimsizing mult"><span class="vlist-t vlist-t2"><span class="vlist-r"><span class="vlist-s">​</span></span><span class="vlist-r"><span class="vlist"></span></span></span></span></span></span></span></span></span></strong>.<p></p>
```
NEW:
```
<p>Αν $\angle BCD=120^\circ$, να βρεθεί η τιμή του $\left|\dfrac{k_1}{k_2}\right|$.</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Το κέντρο του ρόμβου είναι η αρχή $O$.</b> Έστω $a,b,c,d$ οι τετμημένες των κορυφών. Οι διαγώνιοι διχοτομούνται, άρα $a+c=b+d=s$ και $$\frac{k_2\,s}{ac}=\frac{k_1\,s}{bd}.$$ Όμως $k_1\gt0$, $k_2\lt0$, $ac\lt0$, $bd\lt0$, οπότε οι λόγοι $\dfrac{k_2}{ac}$ και $\dfrac{k_1}{bd}$ έχουν αντίθετα πρόσημα. Άρα $s=0$ και το κέντρο είναι το $O$.</p>
<p style="text-align: justify;">Οι διαγώνιοι είναι κάθετες και η $CA$ διχοτομεί τη γωνία $C$. Στο ορθογώνιο τρίγωνο $OCD$ είναι $\angle OCD=60^\circ$, άρα $OD=\sqrt3\,OC$.</p>
<p style="text-align: justify;">Αν η $OD$ σχηματίζει γωνία $\varphi$ με τον άξονα $x$, τότε $k_1=OD^2\sin\varphi\cos\varphi$. Η $OC$ είναι κάθετη στην $OD$, άρα $k_2=-OC^2\sin\varphi\cos\varphi$. Επομένως $$\left|\frac{k_1}{k_2}\right|=\frac{OD^2}{OC^2}=3.$$</p>
</details>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: tan²60° = 2.9999999999999982 = OD²/OC². The figure is a sketch, its angle C is not 120°.

## 84 — Basel problem, magazine article
OLD:
```
📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a></p>
```
NEW:
```
📄 Άνοιγμα του αρχείου σε νέα καρτέλα</a></p>
<div style="text-align: justify;"><p>Δισέλιδο άρθρο των Θάνου Μπεσλίκα και Θανάση Κουρούπη, προπτυχιακών φοιτητών Μαθηματικού, από τη στήλη «[Παρα-Λ{ο}γισμός]²» του περιοδικού «the prime magazine» (σελίδες 137 και 139). Αποδεικνύει με δύο τρόπους ότι $$\sum_{n=1}^{\infty}\frac1{n^2}=\frac{\pi^2}{6}.$$</p>
<ol><li><b>Με Λογισμό ΙΙ:</b> από τη δυναμοσειρά του $\arcsin x$ και το ολοκλήρωμα $$\int_0^1\frac{\arcsin x}{\sqrt{1-x^2}}\,dx=\frac{\pi^2}{8}$$ προκύπτει το άθροισμα των $\dfrac1{(2n+1)^2}$ και από αυτό το ζητούμενο.</li><li><b>Με Μιγαδική Ανάλυση:</b> ολοκληρώνεται η $f(z)=\dfrac{\pi\cot(\pi z)}{z^2}$ πάνω σε τετράγωνα που μεγαλώνουν και εφαρμόζεται το θεώρημα των υπολοίπων, με $\operatorname{Res}(f,0)=-\dfrac{\pi^2}{3}$.</li></ol>
<p>Στη δεύτερη απόδειξη τα αθροίσματα από $-\infty$ ως $+\infty$ εννοούνται χωρίς τον όρο $n=0$, και στην τελευταία ισότητα το άθροισμα αρχίζει από $n=1$.</p></div>
```
Evidence: The PDF was downloaded and both pages were read: authors, column title, pages «the prime magazine_137» and «_139», the two proofs. sympy: ∫₀¹ arcsin x/√(1−x²) dx = π²/8, residue at 0 = −π²/3. On p. 139 the sums Σ 1/n² from −∞ to ∞ and Σ from n=0 contain the undefined term n = 0.

## 85 — ratio BE:EC solved with a centroid
OLD:
```
Δείτε εδώ το πρόβλημα.<br />
```
NEW:
```
<b>Το πρόβλημα.</b> Σε τρίγωνο $ABC$ το σημείο $F$ της $AC$ είναι τέτοιο ώστε $FC=2AF$, και το $G$ είναι το μέσο του $BF$. Η $AG$ τέμνει τη $BC$ στο $E$. Να βρεθεί ο λόγος $\dfrac{BE}{EC}$.<br /><br /><b>Λύση.</b><br />
```
Evidence: There was no link behind «εδώ» and the problem post is not on the blog (search in all5.json by title and by BE/EC, AF, FC). The data are those used in the solution, and they agree with the picture (pixels A(167,33), F(332,108), C(662,257), G(190,183)).

OLD:
```
alt="Λύση στο πρόβλημα: Λόγοι"
```
NEW:
```
alt="Τρίγωνο ABC με F στην AC, G μέσο του BF, M μέσο του BC και το παραλληλόγραμμο AGMF με κέντρο Z"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
θα είναι $GM// = \dfrac{{FC}}{2}$ δηλαδή $GM// = AF$ .
```
NEW:
```
θα είναι $GM\parallel FC$ και $GM=\dfrac{FC}{2}$, γιατί το $G$ είναι μέσο του $BF$. Άρα $GM$ και $AF$ είναι ίσα και παράλληλα.
```
Evidence: The sign «// =» (parallel and equal) written in words; the reason added.

OLD:
```
είναι βαρύκεντρο  του
```
NEW:
```
είναι βαρύκεντρο του
```
Evidence: Double space. /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: numerically BE/EC = 0.33333333333333326.

## 86 — P + Q, solution
OLD:
```
<div class="separator" style="clear: both; text-align: left;">
<span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22.17599868774414px;">Δείτε&nbsp;</span><a href="http://eisatopon.blogspot.gr/2014/05/pq.html" style="background-color: #ffe599; color: #2a7700; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22.17599868774414px; text-decoration: none;">εδώ</a><span style="background-color: #ffe599; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22.17599868774414px;">&nbsp;το πρόβλημα.</span></div>
```
NEW:
```
<div style="text-align: justify;"><b><a href="https://www.eisatopon.gr/2014/05/pq.html">Το πρόβλημα</a></b> (AHSME 1971). Από σημείο $P$ έξω από κύκλο φέρνουμε δύο ευθείες που τον τέμνουν στα $A$, $B$ και στα $C$, $D$. Το $Q$ είναι σημείο του τόξου $BD$, με $\overset{\frown}{BQ}=42^\circ$ και $\overset{\frown}{QD}=38^\circ$. Να βρεθεί το άθροισμα των γωνιών $\widehat P$ και $\widehat Q$ των $BPD$ και $AQC$.</div>
```
Evidence: Statement from the live problem post 310645799270948773 and the picture (inscribed angles 21° and 19°); link to the present address (200).

OLD:
```
alt="Λύση στο πρόβλημα $P+Q = ?$"
```
NEW:
```
alt="Κύκλος με τις τέμνουσες PAB και PCD, το σημείο Q και τις εγγεγραμμένες γωνίες 21° και 19° στο C"
```
Evidence: The picture was viewed; the old alt text repeated the old title. LaTeX in the alt text.

OLD:
```
είναι εξωτερική&nbsp; και άρα <span class="MTConvertedEquation">\[D\widehat CB = \widehat x + {\widehat y_1}
\Rightarrow \widehat x + \widehat y = {40^0}\]</span>
```
NEW:
```
είναι εξωτερική και ισούται με $21^\circ+19^\circ=40^\circ$, το μισό του τόξου $BD$. Άρα <span class="MTConvertedEquation">\[D\widehat CB = \widehat x + {\widehat y_1}\Rightarrow \widehat x + \widehat y = 40^\circ.\]</span>
```
Evidence: 42/2 = 21, 38/2 = 19, sum 40; the 40° was not explained.

## 87 — CD in a semicircle
OLD:
```
<div style="text-align: left;">
Δείτε εδώ το πρόβλημα. &nbsp; και άλλες λύσεις&nbsp;<a href="http://mathematica.gr/forum/viewtopic.php?f=22&amp;t=35161&amp;p=162043#p162043">ακόμα</a></div>
```
NEW:
```
<div style="text-align: justify;"><b>Το πρόβλημα.</b> Τετράπλευρο $ABCD$ είναι εγγεγραμμένο σε ημικύκλιο με διάμετρο $AD=4$, και $AB=BC=1$. Να βρεθεί το μήκος της $CD$. Υπάρχουν και <a href="https://www.mathematica.gr/forum/viewtopic.php?f=22&amp;t=35161&amp;p=162043#p162043">άλλες λύσεις στο mathematica.gr</a>.</div>
```
Evidence: There was no link behind «εδώ»; the data are read from the picture (AB = 1, BC = 1, AD = 4, right angle at B). The problem post is not on the blog (searched in all5.json).

OLD:
```
alt="Λύση στο πρόβλημα CD=?"
```
NEW:
```
alt="Ημικύκλιο με διάμετρο AD = 4, χορδές AB = BC = 1 και το σημείο S όπου τέμνονται οι προεκτάσεις των AB και DC"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
Έστω $S$ το σημείο τομής των $BA,DC$ . επειδή
```
NEW:
```
<b>Λύση.</b> Έστω $S$ το σημείο τομής των $AB$, $DC$. Επειδή
```
Evidence: Punctuation and capital letter.

OLD:
```
A\widehat BD = {90^0}
```
NEW:
```
A\widehat BD = 90^\circ
```
Evidence: Degree sign written as exponent 0.

OLD:
```
<span style="text-align: center;">θα ισχύουν $SD \cdot SC = SB \cdot SA \Rightarrow y(x + y) = 2$&nbsp;</span>και αφού
```
NEW:
```
θα ισχύει $SD\cdot SC=SB\cdot SA$, δηλαδή $y(x+y)=2$, και αφού
```
Evidence: Layout only: the long formula is split.

OLD:
```
$(4 - x)4 = 2 \Rightarrow 2(4 - x) = 1 \Rightarrow 8 - 2x = 1$&nbsp;<span style="text-align: center;">και άρα $x = \dfrac{7}{2}$.</span>
```
NEW:
```
$$4(4-x)=2\Rightarrow 8-2x=1,$$ άρα $x=\dfrac{7}{2}$.
```
Evidence: SD·SC = 4·y, SB·SA = 1·2 = 2, y = 1/2, x = 7/2.

## 88 — angles C and D
OLD:
```
Δείτε το πρόβλημα <a href="http://eisatopon.blogspot.gr/2014/04/cd.html">εδώ</a>.</div>
```
NEW:
```
<b><a href="https://www.eisatopon.gr/2014/04/cd.html">Το πρόβλημα.</a></b> Σε κυρτό τετράπλευρο $ABCD$ είναι $\angle DAC=20^\circ$, $\angle CAB=60^\circ$, $\angle ABD=50^\circ$ και $\angle DBC=30^\circ$. Να βρεθούν οι γωνίες $C$ και $D$ του τετραπλεύρου.</div>
```
Evidence: Statement of the live problem post 6774546828295588008; link to the present address (200).

OLD:
```
alt="Απάντηση στο πρόβλημα ευρέσεως των γωνιών $C$ και $D$."
```
NEW:
```
alt="Τετράπλευρο ABCD με το σημείο K της BC για το οποίο AK = AB, και το σκιασμένο τρίγωνο ADK"
```
Evidence: The picture was viewed; the old alt text repeated the old title. LaTeX in the alt text.

OLD:
```
Αν  $K$ σημείο του τμήματος $BC$ για το οποίο $AK = AB$ τότε το τρίγωνο $AKB({20^0}{,80^0}{,80^0})$ και αναγκαστικά το τρίγωνο $ABK$ είναι ισόπλευρο . Έτσι όμως  τώρα το τρίγωνο $KBC$ είναι ισοσκελές με κορυφή το $K$ και γωνία κορυφής $D\widehat KC = {180^0} - {80^0} - {60^0} = {40^0}$. Μετά απ’ αυτά θα έχουμε $D\widehat CB = {70^0}
```
NEW:
```
<b>Λύση.</b> Έστω $K$ το σημείο του τμήματος $BC$ για το οποίο $AK=AB$. Το τρίγωνο $AKB$ έχει γωνίες $20^\circ$, $80^\circ$, $80^\circ$. Στο τρίγωνο $ABD$ είναι $\angle DAB=80^\circ$ και $\angle ABD=50^\circ$, άρα $\angle ADB=50^\circ$ και $AD=AB=AK$. Αφού $\angle DAK=60^\circ$, το τρίγωνο $ADK$ είναι ισόπλευρο. Στο τρίγωνο $AKC$ είναι $\angle KAC=\angle KCA=40^\circ$, άρα $KC=KA=KD$. Το τρίγωνο $KDC$ είναι λοιπόν ισοσκελές με κορυφή το $K$ και γωνία κορυφής $$\begin{aligned}D\widehat KC&amp;=180^\circ-80^\circ-60^\circ\\ &amp;=40^\circ.\end{aligned}$$ Επομένως $D\widehat CB=70^\circ
```
Evidence: Two wrong names of triangles: «ABK ισόπλευρο» (it has angles 20, 80, 80; the equilateral one is ADK, shaded in the picture) and «KBC ισοσκελές» (K, B, C are collinear; it is KDC). /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: ∠DCB = 70.00000000000001, ∠ADC = 130.0, ∠ACB = 40.00000000000001, ∠ADB = 50.00000000000001.

OLD:
```
\,\,\kappa \alpha \iota \,\,A\widehat {DC} = {60^0} + {70^0} = {130^0}$.
```
NEW:
```
$ και $A\widehat DC=60^\circ+70^\circ=130^\circ$.
```
Evidence: «και» was typed letter by letter inside the formula; degree signs.

## 90 — maximum area of a parallelogram
OLD:
```
Το πρόβλημα: <span style="font-size: large;"><a href="http://eisatopon.blogspot.gr/2014/04/blog-post_7387.html">Μέγιστο εμβαδόν</a></span><br />
Στο πρώτο σχήμα:<br />
```
NEW:
```
<div style="text-align: justify;"><b><a href="https://www.eisatopon.gr/2014/04/blog-post_7387.html">Το πρόβλημα.</a></b> Ένα σημείο $P$ στο εσωτερικό παραλληλογράμμου απέχει από τις κορυφές του $1$, $4$, $7$ και $8$. Ποιο είναι το μέγιστο εμβαδόν του παραλληλογράμμου;</div><br /><b>Λύση του Νίκου Φραγκάκη.</b> Στο πρώτο σχήμα:<br />
```
Evidence: Statement of the live problem post 7365325997163949768; link to the present address (200).

OLD:
```
alt="Απάντηση στο πρόβλημα: Μέγιστο εμβαδόν (του Νίκου Φραγκάκη)"
```
NEW:
```
alt="Παραλληλόγραμμο ABCD με PA = 4, PB = 7, PC = 8, PD = 1 και εμβαδόν περίπου 35,98"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
alt="Απάντηση στο πρόβλημα: Μέγιστο εμβαδόν (του Νίκου Φραγκάκη) - Εικόνα 2"
```
NEW:
```
alt="Παραλληλόγραμμο ABCD εμβαδού 36, όπου το τετράπλευρο PBTC είναι εγγεγραμμένο σε κύκλο"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
alt="Απάντηση στο πρόβλημα: Μέγιστο εμβαδόν (του Νίκου Φραγκάκη) - Εικόνα 3"
```
NEW:
```
alt="Παραλληλόγραμμο ABCD χωρισμένο από σημείο K της AB σε τέσσερα τρίγωνα, ανά δύο ίσα"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$PB = 8,BT = 4,TC = 1,CP = 8$
```
NEW:
```
$PB = 7$, $BT = 4$, $TC = 1$, $CP = 8$
```
Evidence: The picture has PB = 7 and only this gives the stated area: triangles 7, 4, 8 and 1, 8, 8 have area √3135/4 and √255/4 (/tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: sum 17.98994753).

OLD:
```
εγράψιμμο</b>&nbsp;η
```
NEW:
```
εγγράψιμο</b>, η
```
Evidence: Typo.

OLD:
```
$BA//
= TP\,\,\kappa \alpha \iota \,\,AD// = BC$
```
NEW:
```
$BA$ ίσο και παράλληλο με $TP$ και $AD$ ίσο και παράλληλο με $BC$
```
Evidence: The sign «// =» and the letters «κ α ι» inside the formula written as text.

OLD:
```
$(PBTC)
= \dfrac{{\sqrt {3135}&nbsp; + \sqrt {255}
}}{4}$
```
NEW:
```
$(PBTC)=\dfrac{\sqrt{3135}+\sqrt{255}}{4}$
```
Evidence: Same formula without non-breaking spaces inside.

OLD:
```
$(ABCD) = 2(PBTC) = \dfrac{{\sqrt {3135}&nbsp; + \sqrt {255} }}{2}$</span>.
```
NEW:
```
$$\begin{aligned}(ABCD)&amp;=2(PBTC)\\ &amp;=\dfrac{\sqrt{3135}+\sqrt{255}}{2}\approx35{,}98.\end{aligned}$$</span>
```
Evidence: Same formula on two lines for the phone; value 35.97989507, picture 35,979895.

OLD:
```
εγγράψιμμο</b>.</div>
```
NEW:
```
εγγράψιμο</b>. Από όλα τα κυρτά τετράπλευρα με δεδομένα μήκη πλευρών, το μεγαλύτερο εμβαδόν έχει το εγγράψιμο σε κύκλο. Για πλευρές $7,4,1,8$ η ημιπερίμετρος είναι $10$ και ο τύπος του Βραχμαγκούπτα δίνει $\sqrt{3\cdot6\cdot9\cdot2}=18$.</div>
```
Evidence: Typo; and the reason why 36 is the maximum was missing. Wikipedia, Brahmagupta's formula: «the area of a cyclic quadrilateral is the maximum possible area for any quadrilateral with the given side lengths». /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: √((10−7)(10−4)(10−1)(10−8)) = 18.

OLD:
```
Με τη βοήθεια&nbsp;
και&nbsp; του θεωρήματος του Πτολεμαίου
```
NEW:
```
Με τη βοήθεια του θεωρήματος του Πτολεμαίου
```
Evidence: Leftover «&nbsp; και&nbsp;».

OLD:
```
$(PCTB) = (PCB)
+ (CBT) = 18 \Rightarrow (ABCD) = 36$.</span>
```
NEW:
```
$$\begin{aligned}(PCTB)&amp;=(PCB)+(CBT)=18\\ &amp;\Rightarrow(ABCD)=36.\end{aligned}$$</span>
```
Evidence: Two lines for the phone. /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: CB² = 113 − 112·(4/5) = 17 + 8·(4/5) = 117/5 = (3√65/5)².

## 91 — AIME 2014, area of the square
OLD:
```
<a href="http://eisatopon.blogspot.gr/2014/09/abcd.html">Δείτε εδώ την εκφώνηση</a><br />
```
NEW:
```
<div style="text-align: justify;"><b><a href="https://www.eisatopon.gr/2014/09/abcd.html">Το πρόβλημα</a></b> (AIME I 2014). Στο τετράγωνο $ABCD$ τα κάθετα τμήματα $EG$ και $FH$, με άκρα στις πλευρές και $EG=FH=34$, τέμνονται στο $P$. Τα εμβαδά των $AEPH$, $BFPE$, $CGPF$, $DHPG$ είναι ανάλογα των $269$, $275$, $405$, $411$. Να βρεθεί το εμβαδόν του τετραγώνου.</div>
```
Evidence: Statement of the live problem post 8998756351014311535; link to the present address (200).

OLD:
```
alt="Απάντηση  (ABCD)= ?"
```
NEW:
```
alt="Τετράγωνο ABCD με τα κάθετα τμήματα EG και HF, το κέντρο K και την κάθετη TS από το K"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
$(AEGD) = EG \cdot {M_4}Z \Rightarrow 269k +
411k = 34{M_4}Z$
```
NEW:
```
$$\begin{aligned}(AEGD)&amp;=EG\cdot M_4Z\\ &amp;\Rightarrow 269k+411k=34\,M_4Z.\end{aligned}$$
```
Evidence: Two lines for the phone; 680/34 = 20.

OLD:
```

. </span><span lang="EN-US"><o:p></o:p></span></div>
</div>
<div class="MsoNormal">
<div style="text-align: justify;">
Και άρα
```
NEW:
```
</span></div>
</div>
<div class="MsoNormal">
<div style="text-align: justify;">
Και άρα
```
Evidence: Full stop already in the formula.

OLD:
```
$16k\,\,\kappa \alpha \iota \,\,\,24k$
```
NEW:
```
$16k$ και $24k$
```
Evidence: «και» typed as Greek mathematical letters. 544/34 = 16, 816/34 = 24.

OLD:
```
από την <span class="MTConvertedEquation">$FG$</span> πάλι
```
NEW:
```
από την <span class="MTConvertedEquation">$EG$</span> πάλι
```
Evidence: (BFPE + CGPF)/EG = (275+405)k/34 = 20k: the distance is from EG; FG is not a line of the figure.

OLD:
```
ότι το εμβαδόν του <span class="MTConvertedEquation">$(ABCD) = (269 + 275 + 405 +
411)k = 1360k$</span> Αν
```
NEW:
```
ότι $$\begin{aligned}(ABCD)&amp;=(269+275+405+411)k\\ &amp;=1360k.\end{aligned}$$ Αν
```
Evidence: Missing full stop, two lines for the phone; sum 1360.

OLD:
```
$EG\,\,\,\kappa \alpha \iota \,\,\,TS$
```
NEW:
```
$EG$, $TS$
```
Evidence: «και» typed as Greek mathematical letters.

OLD:
```
$(TKPH) = \dfrac{{TK + PH}}{2}PK \Rightarrow 71k =
\dfrac{{17 + PH}}{2}4k$</span> .
```
NEW:
```
$$\begin{aligned}(TKPH)&amp;=\dfrac{TK+PH}{2}\cdot PK\\ &amp;\Rightarrow 71k=\dfrac{17+PH}{2}\cdot4k.\end{aligned}$$</span>
```
Evidence: Two lines for the phone; PH = 37/2.

OLD:
```
$HT\sqrt {1360k}&nbsp; = 34 \cdot 4k \Rightarrow \boxed{HT =
\dfrac{{2\sqrt {85k} }}{5}}$</span>. Τέλος
```
NEW:
```
$$\begin{aligned}&amp;HT\sqrt{1360k}=34\cdot4k\\ &amp;\Rightarrow\boxed{HT=\dfrac{2\sqrt{85k}}{5}}.\end{aligned}$$</span> Τέλος
```
Evidence: (136k)²/(1360k) = 13.6k = 4·85k/25.

OLD:
```
${(\dfrac{{2\sqrt
{85k} }}{5})^2} = \dfrac{9}{4} + 16{k^2} \Leftrightarrow 320{k^2} - 272k + 45 =
0$</span>, με ρίζες
```
NEW:
```
$$\begin{aligned}&amp;\left(\dfrac{2\sqrt{85k}}{5}\right)^2=\dfrac94+16k^2\\ &amp;\Leftrightarrow 320k^2-272k+45=0,\end{aligned}$$</span> με ρίζες
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: roots 9/40, 5/8.

OLD:
```
δεν μπορεί να ξεπεράσει to&nbsp;
```
NEW:
```
δεν μπορεί να ξεπεράσει το 
```
Evidence: Latin «to».

OLD:
```
είναι πάντα μεγαλύτερο του <span class="MTConvertedEquation">$578$</span>.
```
NEW:
```
είναι πάντα μεγαλύτερο του <span class="MTConvertedEquation">$578$</span>. Δεκτή είναι μόνο η πρώτη τιμή: <span class="MTConvertedEquation">$\boxed{(ABCD)=850}$</span>.
```
Evidence: The conclusion was missing. 850 > 578 > 306; AIME I 2014, Problem 13: answer 850 (https://wiki.artofproblemsolving.com/wiki/index.php/2014_AIME_I_Problems/Problem_13).

## 92 — inequalities from a graph
OLD:
```
alt="Λύση από διάγραμμα [1]"
```
NEW:
```
alt="Οι γραφικές παραστάσεις των y = |2x − 4| − 2 και y = −|x + 2| + 8, που τέμνονται στα (−8/3, 22/3) και (4, 2)"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
<p>Mε βάση το παραπάνω διάγραμμα να λυθούν οι ανισώσεις:
```
NEW:
```
<p>Στο διάγραμμα είναι οι γραφικές παραστάσεις των $y=|2x-4|-2$ και $y=-|x+2|+8$. Με βάση αυτό να λυθούν οι ανισώσεις:
```
Evidence: Latin M; the two functions stand only in the picture.

OLD:
```
$2|x -2|+|x +2| \leq 10$ </p>
```
NEW:
```
$2|x -2|+|x +2| \leq 10$</p>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">i) Γράφουμε την ανίσωση $|2x-4|-2\le6$. Ζητάμε πού η γραφική παράσταση της $y=|2x-4|-2$ δεν ξεπερνά την ευθεία $y=6$. Την τέμνει για $x=-2$ και $x=6$, άρα $-2\le x\le6$.</p>
<p style="text-align: justify;">ii) Αφού $2|x-2|=|2x-4|$, η ανίσωση γράφεται $$|2x-4|-2\le-|x+2|+8.$$ Ζητάμε πού η πρώτη γραφική παράσταση δεν είναι πάνω από τη δεύτερη. Οι δύο γραφικές παραστάσεις τέμνονται στα $\left(-\tfrac83,\tfrac{22}{3}\right)$ και $(4,2)$, άρα $-\dfrac83\le x\le4$.</p>
</details>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: grid check gives [-2, 6] and [-2.6666, 4]. Values at the ends: 2·(14/3)+2/3 = 10, 2·2+6 = 10.

## 93 — broken pole
OLD:
```
alt="Κεραυνός σε κολώνα"
```
NEW:
```
alt="Σχέδιο σπασμένου στύλου: το κάτω μέρος μένει όρθιο και η κορυφή του επάνω μέρους ακουμπά στο έδαφος"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
(Ε) $\dfrac{11}{32}$ του ύψους προς τα πάνω&nbsp;</div>
```
NEW:
```
(Ε) $\dfrac{11}{32}$ του ύψους προς τα πάνω&nbsp;</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Παίρνουμε το αρχικό ύψος ίσο με $1$ και έστω $x$ το ύψος όπου έσπασε. Το όρθιο κομμάτι, το έδαφος και το πεσμένο κομμάτι σχηματίζουν ορθογώνιο τρίγωνο με κάθετες πλευρές $x$, $\tfrac12$ και υποτείνουσα $1-x$. Από το Πυθαγόρειο θεώρημα $$x^2+\tfrac14=(1-x)^2.$$ Άρα $2x=\tfrac34$ και $x=\tfrac38$: σωστή απάντηση η (Γ).</p>
</details>
```
Evidence: x² + 1/4 = 1 − 2x + x² → x = 3/8; check: (3/8)² + (1/2)² = 25/64 = (5/8)².

## 95 — area ratio with a circle
OLD:
```
alt="Υπολογίστε το λόγο"
```
NEW:
```
alt="Ισοσκελές τρίγωνο ABC και κύκλος διαμέτρου AC που τέμνει την AB στο S και τη BC στο T. Πράσινο το BST, κόκκινο το ASTC"
```
Evidence: The picture was viewed; the old alt text repeated the old title.

OLD:
```
Υπολογίστε το λόγο $\dfrac{(BST)}{(ASTC)}$.</div>
```
NEW:
```
Υπολογίστε τον λόγο $\dfrac{(BST)}{(ASTC)}$ συναρτήσει των $a$ και $b$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η $AC$ είναι διάμετρος, άρα $AT\perp BC$ και, αφού $AB=AC$, το $T$ είναι το μέσο της $BC$: $BT=\dfrac a2$.</p>
<p style="text-align: justify;">Από τη δύναμη του σημείου $B$ είναι $BS\cdot BA=BT\cdot BC=\dfrac{a^2}{2}$, άρα $BS=\dfrac{a^2}{2b}$. (Το $S$ είναι εσωτερικό σημείο της $AB$ όταν η γωνία $A$ είναι οξεία, δηλαδή $a\lt b\sqrt2$, όπως στο σχήμα.)</p>
<p style="text-align: justify;">Τα τρίγωνα $BST$ και $BAC$ έχουν κοινή τη γωνία $B$, οπότε $$\frac{(BST)}{(ABC)}=\frac{BS\cdot BT}{BA\cdot BC}=\frac{a^2}{4b^2}.$$ Επομένως $$\frac{(BST)}{(ASTC)}=\frac{a^2}{4b^2-a^2}.$$</p>
</details>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: for a = 1.3, b = 1.7 both sides 0.17122593718338402. S is on AB when BS < b, i.e. a² < 2b².

## 96 — PB : PA in the 6-8-10 triangle
OLD:
```
alt="Λόγο $PB:PA$"
```
NEW:
```
alt="Ορθογώνιο τρίγωνο ABC με ορθή γωνία C και εσωτερικό σημείο P. Το τρίγωνο ABP είναι κόκκινο"
```
Evidence: The picture was viewed; the old alt text repeated the old title. LaTeX in the alt text.

OLD:
```
Υπολογίστε τον λόγο $PB:PA$.</div>
```
NEW:
```
Υπολογίστε τον λόγο $PB:PA$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Το $P$ είναι σημείο τομής διχοτόμων, άρα το έγκεντρο του τριγώνου. Η ακτίνα του εγγεγραμμένου κύκλου είναι $$r=\frac{6+8-10}{2}=2.$$</p>
<p style="text-align: justify;">Το $P$ απέχει $2$ από τις πλευρές $AC$ και $BC$. Η προβολή του στην $AC$ απέχει από το $A$ απόσταση $6-2=4$ και η προβολή του στη $BC$ απέχει από το $B$ απόσταση $8-2=6$. Άρα $$PA=\sqrt{4^2+2^2}=2\sqrt5,$$ $$PB=\sqrt{6^2+2^2}=2\sqrt{10}.$$</p>
<p style="text-align: justify;">Επομένως $PB:PA=\sqrt2$.</p>
</details>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: √(40/20) = 1.4142135623730951.

## 98 — angle DMU
OLD:
```
$ACB = 60◦$. Ο κύκλος που διέρχεται από τα σημεία $B$ και $C$ που εφάπτεται στο $AB$ έχει
```
NEW:
```
$\angle ACB = 60^\circ$. Ο κύκλος που διέρχεται από τα σημεία $B$ και $C$ και εφάπτεται στην $AB$ στο $B$ έχει
```
Evidence: The sign ◦ inside math; wording («που … που»). The picture shows the tangency at B.

OLD:
```
alt="Γωνία $DMU$."
```
NEW:
```
alt="Κύκλος κέντρου O που εφάπτεται στην AB στο B και περνά από τα C και D, με τα σημεία U, V και το μέσο M του CV"
```
Evidence: The picture was viewed; the old alt text repeated the old title. LaTeX in the alt text.

OLD:
```
Να υπολογιστεί η γωνία $DMU$.</div>
```
NEW:
```
Να υπολογιστεί η γωνία $DMU$.</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;">Η $AB$ εφάπτεται στον κύκλο, άρα $AB^2=AD\cdot AC$. Επίσης $\angle ABV=90^\circ$, γιατί η ακτίνα $BO$ είναι κάθετη στην εφαπτομένη, και το $BU$ είναι ύψος του ορθογωνίου τριγώνου $ABV$. Άρα $AB^2=AU\cdot AV$.</p>
<p style="text-align: justify;">Επομένως $AD\cdot AC=AU\cdot AV$ και τα σημεία $D$, $C$, $V$, $U$ ανήκουν στον ίδιο κύκλο. Αφού $\angle VUC=90^\circ$, η $CV$ είναι διάμετρος αυτού του κύκλου και το $M$ είναι το κέντρο του.</p>
<p style="text-align: justify;">Η $\angle DMU$ είναι η επίκεντρη γωνία που αντιστοιχεί στην εγγεγραμμένη $\angle DCU=\angle ACB=60^\circ$. Άρα $\angle DMU=120^\circ$.</p>
</details>
```
Evidence: /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: for B = 75°, 82°, 88° the angle DMU is 120.00000000000001 each time.

## 99 — Cyprus selection test 2022
OLD:
```
Πρόβλημα 1:&nbsp;<div><a href="https://blogger.googleusercontent.com/img/a/AVvXsEi6VNQscFUThRZGNexmmnF8xZSrCTH4qg6DxtPl6H3CnF-U9cf10occsVCfeQRrusvlkZQVtWQeCehdx2MVvYrdPaYl6NurIH1INVdDry5G5TWox97xJgLfVjkpJAzDuhgpLyQDchvKkH4Khq3A-T8Fv4hQQJXaCi1M4wP-SmlVcDwRlfZedwj_PJZq=s149" style="clear: left; float: left; margin-bottom: 1em; margin-right: 1em; text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:148px;max-width:100%;" border="0" data-original-height="149" data-original-width="148" src="https://blogger.googleusercontent.com/img/a/AVvXsEi6VNQscFUThRZGNexmmnF8xZSrCTH4qg6DxtPl6H3CnF-U9cf10occsVCfeQRrusvlkZQVtWQeCehdx2MVvYrdPaYl6NurIH1INVdDry5G5TWox97xJgLfVjkpJAzDuhgpLyQDchvKkH4Khq3A-T8Fv4hQQJXaCi1M4wP-SmlVcDwRlfZedwj_PJZq" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022"/></a>Να βρείτε όλα τα ζευγάρια πραγματικών αριθμών <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/90cbc22edf225adf8a68974f51227f05.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 2"/> για τα οποία<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/e435a5490513128363a119576ed7bc52.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 3"/><br /><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d9b3e93a400026ea925c860e8327e76f.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 4"/><br /><br />Πρόβλημα 2:&nbsp;<div>Δίνονται θετικοί ακέραιοι αριθμοί <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2f764463e078a325899f5570f3d0b522.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 5"/> για τους οποίους ισχύει ότι<br /><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/3e658ddbd1b09f3daf51dbc647c92fd3.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 6"/><br />(α) Να αποδείξετε ότι η διαφορά <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/d733fd8595bd7313c92223e51e3ce3a8.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 7"/> είναι τέλειο τετράγωνο κάποιου θετικού ακεραίου.<br />(β) Να βρείτε ένα ζευγάρι θετικών ακεραίων <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/51553a1e146efbf4fe5839129fa0c3c5.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 8"/> για τους οποίους ισχύει η παραπάνω σχέση.<span><!--more--></span><br /><br />Πρόβλημα 3:&nbsp;</div><div>Δίνεται οξυγώνιο τρίγωνο <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8c87eaf3800d2c49078e68d09e4f2d80.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 9"/> με <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/a743cd9314f9e38ad183c7df1d89bfe6.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 10"/> και έστω <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2756d240dd4ae4350bb92e09ce95797f.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 11"/> ο περιγεγραμμένος κύκλος του με κέντρο <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f186217753c37b9b9f958d906208506e.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 12"/>. Ονομάζουμε <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 13"/> το μέσο του <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/138494fe5d80dd5befc23a28802c2466.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 14"/>. Η προέκταση της <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/25ec916d56b8212e569dbf2e4e4b51d4.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 15"/> τέμνει ξανά τον κύκλο <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2756d240dd4ae4350bb92e09ce95797f.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 16"/> στο σημείο <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/6961766c64f1b89161b790215df32de1.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 17"/>. Ο περιγεγραμμένος κύκλος <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9fca20c9e2de8c2dcec68846cfd0e56b.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 18"/> του τριγώνου <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/2715caccbe43047eb077dafd6447a17f.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 19"/> τέμνει την ευθεία <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f87a7f634901c431d245d71d186c588d.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 20"/> στα σημεία <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dd1d5e95087b594ca6c255da21e0b564.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 21"/> και <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/dd7536794b63bf90eccfd37f9b147d7f.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 22"/> και ο περιγεγραμμένος κύκλος <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fb7839f6b790f9847d5da81f89a3e49a.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 23"/> του τριγώνου <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9458d49c357742d1760ddbbd6d463703.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 24"/> τέμνει την ευθεία <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/b86fc6b051f63d73de262d4c34e3a0a9.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 25"/> στα σημεία <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/7fc56270e7a70fa81a5935b72eacbe29.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 26"/> και <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/21c2e59531c8710156d34a3c30ac81d5.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 27"/>.<br /><br />Αν <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/8d9c307cb7f3c4a32822a51922d1ceaa.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 28"/> το ίχνος της κάθετης από το <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9d5ed678fe57bcca610140957afab571.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 29"/> πάνω στην <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/f87a7f634901c431d245d71d186c588d.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 30"/> και <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44c29edb103a2872f519ad0c9a0fdaaa.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 31"/> το δεύτερο σημείο τομής της ευθείας <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/55d322e798c152c1623a52b1fd1d107e.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 32"/> με τον <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/fb7839f6b790f9847d5da81f89a3e49a.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 33"/>, να αποδείξετε ότι το τετράπλευρο με κορυφές τα σημεία <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/776de5b5512c753e6902140ba668a4a9.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 34"/> και <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/69691c7bdcc3ce6d5d8a1361f22d04ac.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 35"/> είναι παραλληλόγραμμο.<br /><br />Πρόβλημα 4:&nbsp;</div><div>Δίνονται θετικοί ακέραιοι αριθμοί&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/05791934f40a51c096001c8b416d99ee.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 36"/>&nbsp;με&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/48574888561da3083126521f8d1b6682.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 37"/>&nbsp;και μια σκακιέρα&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/607acaa73c762411b20745149a11e90b.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 38"/>&nbsp;από την οποία έχει αφαιρεθεί το άνω αριστερά&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/83cbdc58ff095507f7db50d875c0815b.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 39"/>&nbsp;κομμάτι της. Ένα παράδειγμα τέτοιας σκακιέρας για&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/44d21af66b0874d9b45905ea79807cb3.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 40"/>&nbsp;και&nbsp;<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/9db69d5e593037ce789f9befbb30b353.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 41"/>&nbsp;φαίνεται παρακάτω.</div><div><div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/a/AVvXsEgV0JAoK5MBcHyU97FkzMQFScPKeFD9BIHHltrw8uPiwCwXaCWlF49MYK6_sdXUViPItPEK8iikJ_4IZvRFK8e9fUGx2Ixn1j4fyNxHycOYgEnoubD2nkq4O5Fm6T4OyZ2RkVNo8Nvno9ZaulZYSRT5sMs9pyA_1xYCrA5Nw2_0SZuLb9uSrhpU8DlI=s316" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:316px;max-width:100%;" border="0" data-original-height="283" data-original-width="316" src="https://blogger.googleusercontent.com/img/a/AVvXsEgV0JAoK5MBcHyU97FkzMQFScPKeFD9BIHHltrw8uPiwCwXaCWlF49MYK6_sdXUViPItPEK8iikJ_4IZvRFK8e9fUGx2Ixn1j4fyNxHycOYgEnoubD2nkq4O5Fm6T4OyZ2RkVNo8Nvno9ZaulZYSRT5sMs9pyA_1xYCrA5Nw2_0SZuLb9uSrhpU8DlI" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 42"/></a></div>Να εξεταστεί για ποια ζεύγη <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/422caf3757f024878096a25b901b1095.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 43"/> η συγκεκριμένη σκακιέρα μπορεί να καλυφθεί με πλακίδια της μορφής <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,480px);" src="https://www.mathematica.gr/forum/ext/geomar/texintegr/latexrender/pictures/0efd3343decb848c4227385ab4562f86.png" alt="A' Παγκύπριος Διαγωνισμός Επιλογής για EGMO+BMO+IMO 2022 - Εικόνα 44"/>. Κάθε πλακίδιο μπορεί να τοποθετηθεί οριζόντια ή κάθετα ώστε να καλύπτει ακριβώς τρία τετραγωνάκια της σκακιέρας. Τα πλακίδια δεν επιτρέπεται να αλληλοκαλύπτονται και δεν επιτρέπεται να καλύπτουν τετράγωνα εκτός της σκακιέρας.</div></div>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:148px;max-width:100%;" border="0" data-original-height="149" data-original-width="148" src="https://blogger.googleusercontent.com/img/a/AVvXsEi6VNQscFUThRZGNexmmnF8xZSrCTH4qg6DxtPl6H3CnF-U9cf10occsVCfeQRrusvlkZQVtWQeCehdx2MVvYrdPaYl6NurIH1INVdDry5G5TWox97xJgLfVjkpJAzDuhgpLyQDchvKkH4Khq3A-T8Fv4hQQJXaCi1M4wP-SmlVcDwRlfZedwj_PJZq" alt="Έμβλημα της Κυπριακής Μαθηματικής Εταιρείας, 1983"/></div>
<div style="text-align: justify;">
<p><b>Πρόβλημα 1.</b> Να βρείτε όλα τα ζευγάρια πραγματικών αριθμών $(x,y)$ για τα οποία $$\begin{aligned}x^2+y^2+xy&amp;=133,\\ x+y+\sqrt{xy}&amp;=19.\end{aligned}$$</p>
<!--more-->
<p><b>Πρόβλημα 2.</b> Δίνονται θετικοί ακέραιοι αριθμοί $n,m$ για τους οποίους ισχύει ότι $$n(4n+1)=m(5m+1).$$ (α) Να αποδείξετε ότι η διαφορά $n-m$ είναι τέλειο τετράγωνο κάποιου θετικού ακεραίου.<br />(β) Να βρείτε ένα ζευγάρι θετικών ακεραίων $(n,m)$ για τους οποίους ισχύει η παραπάνω σχέση.</p>
<p><b>Πρόβλημα 3.</b> Δίνεται οξυγώνιο τρίγωνο $AB\Gamma$ με $AB\lt A\Gamma$ και έστω $(c)$ ο περιγεγραμμένος κύκλος του με κέντρο $O$. Ονομάζουμε $M$ το μέσο του $B\Gamma$. Η προέκταση της $AM$ τέμνει ξανά τον κύκλο $(c)$ στο σημείο $\Delta$. Ο περιγεγραμμένος κύκλος $(c_1)$ του τριγώνου $M\Delta\Gamma$ τέμνει την ευθεία $A\Gamma$ στα σημεία $\Gamma$ και $I$, και ο περιγεγραμμένος κύκλος $(c_2)$ του τριγώνου $AMI$ τέμνει την ευθεία $AB$ στα σημεία $A$ και $Z$.</p>
<p>Αν $N$ το ίχνος της κάθετης από το $B$ πάνω στην $A\Gamma$ και $P$ το δεύτερο σημείο τομής της ευθείας $ZN$ με τον $(c_2)$, να αποδείξετε ότι το τετράπλευρο με κορυφές τα σημεία $N,P,I$ και $M$ είναι παραλληλόγραμμο.</p>
<p><b>Πρόβλημα 4.</b> Δίνονται θετικοί ακέραιοι αριθμοί $m,n$ με $m\lt n$ και μια σκακιέρα $n\times n$ από την οποία έχει αφαιρεθεί το άνω αριστερά $m\times m$ κομμάτι της. Ένα παράδειγμα τέτοιας σκακιέρας για $n=5$ και $m=2$ φαίνεται παρακάτω.</p>
</div>
<div class="separator" style="clear: both; text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:316px;max-width:100%;" border="0" data-original-height="283" data-original-width="316" src="https://blogger.googleusercontent.com/img/a/AVvXsEgV0JAoK5MBcHyU97FkzMQFScPKeFD9BIHHltrw8uPiwCwXaCWlF49MYK6_sdXUViPItPEK8iikJ_4IZvRFK8e9fUGx2Ixn1j4fyNxHycOYgEnoubD2nkq4O5Fm6T4OyZ2RkVNo8Nvno9ZaulZYSRT5sMs9pyA_1xYCrA5Nw2_0SZuLb9uSrhpU8DlI" alt="Σκακιέρα 5 × 5 από την οποία λείπει το επάνω αριστερά τετράγωνο 2 × 2"/></div>
<div style="text-align: justify;">
<p>Να εξεταστεί για ποια ζεύγη $(m,n)$ η συγκεκριμένη σκακιέρα μπορεί να καλυφθεί με πλακίδια της μορφής $3\times1$. Κάθε πλακίδιο μπορεί να τοποθετηθεί οριζόντια ή κάθετα ώστε να καλύπτει ακριβώς τρία τετραγωνάκια της σκακιέρας. Τα πλακίδια δεν επιτρέπεται να αλληλοκαλύπτονται και δεν επιτρέπεται να καλύπτουν τετράγωνα εκτός της σκακιέρας.</p>
</div>
<details><summary>Απάντηση</summary>
<p style="text-align: justify;"><b>Πρόβλημα 1.</b> Θέτουμε $s=x+y$ και $p=\sqrt{xy}$. Οι σχέσεις γίνονται $s^2-p^2=133$ και $s+p=19$, άρα $s-p=7$. Έτσι $s=13$, $p=6$, δηλαδή $x+y=13$ και $xy=36$. Οι λύσεις είναι $(4,9)$ και $(9,4)$.</p>
<p style="text-align: justify;"><b>Πρόβλημα 2.</b> (α) Η σχέση γράφεται $$(n-m)(4n+4m+1)=m^2.$$ Άρα $n\gt m$. Αν ένας πρώτος $q$ διαιρεί και τους δύο παράγοντες, τότε διαιρεί τον $m$, άρα και τον $n$, οπότε και τη μονάδα, άτοπο. Οι παράγοντες είναι πρώτοι μεταξύ τους με γινόμενο τέλειο τετράγωνο, άρα ο καθένας είναι τέλειο τετράγωνο.<br />(β) Ένα ζευγάρι είναι το $(38,34)$: $$38\cdot153=34\cdot171=5814$$ και $38-34=2^2$.</p>
<p style="text-align: justify;"><b>Πρόβλημα 3.</b> Το $MI\Gamma\Delta$ είναι εγγράψιμο, άρα $\angle AIM=\angle M\Delta\Gamma=\angle AB\Gamma$. Το $AZMI$ είναι εγγράψιμο, άρα $\angle BZM=\angle AIM=\angle AB\Gamma$ και επομένως $MZ=MB=M\Gamma$. Άρα $\angle BZ\Gamma=90^\circ$, δηλαδή η $\Gamma Z$ είναι ύψος.<br />Τα $Z$ και $N$ είναι ίχνη υψών, οπότε το $BZN\Gamma$ είναι εγγράψιμο και $\angle ANZ=\angle AB\Gamma=\angle AIM$. Άρα $ZN\parallel MI$.<br />Οι παράλληλες χορδές $ZP$ και $MI$ του $(c_2)$ σχηματίζουν ισοσκελές τραπέζιο, άρα $\angle IPZ=\angle MZP$. Επειδή $MN=MZ$ (και τα δύο ίσα με $\tfrac12B\Gamma$), είναι $\angle MNZ=\angle MZN$. Άρα $\angle MNZ=\angle IPZ$ και $MN\parallel IP$. Οι απέναντι πλευρές του $NPIM$ είναι παράλληλες, άρα είναι παραλληλόγραμμο.</p>
<p style="text-align: justify;"><b>Πρόβλημα 4.</b> Ακριβώς όταν ο $n-m$ είναι πολλαπλάσιο του $3$.<br />Αν $3\mid n-m$, χωρίζουμε τη σκακιέρα σε δύο ορθογώνια, $(n-m)\times n$ κάτω και $m\times(n-m)$ επάνω δεξιά. Το καθένα έχει μία διάσταση πολλαπλάσιο του $3$, άρα καλύπτεται.<br />Για το αντίστροφο αριθμούμε γραμμές και στήλες από το $0$, με αρχή την επάνω αριστερά γωνία, και βάφουμε το τετραγωνάκι $(i,j)$ με το χρώμα $i+j$ modulo $3$. Κάθε πλακίδιο καλύπτει ένα τετραγωνάκι από κάθε χρώμα, άρα τα χρώματα πρέπει να εμφανίζονται ισάριθμα. Σε ολόκληρο τετράγωνο πλευράς $k$ τα χρώματα είναι ισάριθμα αν $3\mid k$, το χρώμα $0$ έχει ένα τετραγωνάκι παραπάνω αν $k\equiv1$, και το χρώμα $1$ ένα παραπάνω αν $k\equiv2\pmod3$. Στη σκακιέρα που μένει τα χρώματα είναι ισάριθμα μόνο όταν οι $n$ και $m$ αφήνουν το ίδιο υπόλοιπο με το $3$.</p>
</details>

```
Evidence: All 42 formula pictures (hot-linked from mathematica.gr) were read and typed in LaTeX; the words are the same. /tmp/claude-0/s/436192197584/scratchpad/un6D_calc.py: P1 (4,9), (9,4) satisfy both; P2 smallest pair (38, 34), next (12276, 10980); P3 with coordinates: M(0.6, 0), N(0.7514, 0.5806), I(1.0680, 0.1708), P(1.2194, 0.7514), N + I = M + P, and Z coincides with the foot of the altitude from Γ; P4 exhaustive tiling search for all 1 ≤ m < n ≤ 10: tilable exactly when 3 | n − m («exceptions []»).

OLD:
```
forum/viewtopic.php?f=58&amp;t=71039">mathematica</a>
```
NEW:
```
forum/viewtopic.php?f=58&amp;t=71039">mathematica.gr</a>
```
Evidence: Name of the site.

## TITLE 75: Ο μικρότερος κύκλος που χωρά τρία μοναδιαία τετράγωνα: Βρείτε την ακτίνα του
## TITLE 79: Εξωτερικά ισοσκελή τρίγωνα και το άθροισμα DB/DD′ + EC/EE′ + FA/FF′ (IMO Shortlist 2001)
## TITLE 80: Δύο όμοια ισοσκελή τρίγωνα με κοινή κορυφή: Αποδείξτε ότι BS > (BT + AS)/2
## TITLE 81: Ρόμβος με διαγωνίους και ύψος: Πόσα τρίγωνα είναι όμοια με το ABC;
## TITLE 82: Τετράπλευρο με πλευρές 5, 6, 4, 1: Πού μπορούν να βρίσκονται οι κορυφές C και D;
## TITLE 83: Ρόμβος με κορυφές σε δύο υπερβολές y = k₁/x και y = k₂/x: Ο λόγος |k₁/k₂|
## TITLE 84: Πρόβλημα της Βασιλείας: Δύο αποδείξεις, με τη σειρά του arcsin και με υπόλοιπα (PDF)
## TITLE 85: Ο λόγος BE/EC σε τρίγωνο με FC = 2AF: Λύση με βαρύκεντρο και παραλληλόγραμμο
## TITLE 86: Άθροισμα των γωνιών P και Q από δύο τόξα κύκλου: Λύση με εξωτερική γωνία τριγώνου
## TITLE 87: Τετράπλευρο σε ημικύκλιο με AB = BC = 1 και AD = 4: Υπολογισμός της πλευράς CD
## TITLE 88: Λύση χωρίς τριγωνομετρία: Οι γωνίες C και D τετραπλεύρου με βοηθητικό ισόπλευρο
## TITLE 90: Μέγιστο εμβαδόν παραλληλογράμμου με αποστάσεις 1, 4, 7, 8: Λύση με εγγράψιμο τετράπλευρο
## TITLE 91: Εμβαδόν τετραγώνου από δύο κάθετα τμήματα μήκους 34: Αναλυτική λύση (AIME 2014)
## TITLE 92: Ανισώσεις με απόλυτες τιμές από γραφική παράσταση: |2x − 4| ≤ 8 και 2|x − 2| + |x + 2| ≤ 10
## TITLE 93: Κεραυνός σπάει τηλεφωνικό στύλο: Σε ποιο κλάσμα του ύψους έγινε το σπάσιμο;
## TITLE 95: Ισοσκελές τρίγωνο και κύκλος διαμέτρου AC: Ο λόγος των εμβαδών (BST)/(ASTC)
## TITLE 96: Διχοτόμοι σε ορθογώνιο τρίγωνο με πλευρές 6, 8, 10: Βρείτε τον λόγο PB : PA
## TITLE 98: Οξυγώνιο τρίγωνο με γωνία C = 60° και κύκλος εφαπτόμενος στην AB: Βρείτε τη γωνία DMU
## TITLE 99: Παγκύπριος Διαγωνισμός Επιλογής 2022 για EGMO, BMO και IMO: Τα 4 προβλήματα με λύσεις

## LABELS
- 75: Γεωμετρία | Κύκλος | Τετράγωνα
- 79: Μαθηματικές Ολυμπιάδες | Γεωμετρία | Τρίγωνα
- 80: Γεωμετρία | Τρίγωνα
- 81: Γεωμετρία | Τρίγωνα | Μαθηματικοί διαγωνισμοί
- 82: Γεωμετρία | Κύκλος
- 83: Αναλυτική Γεωμετρία | Κωνικές τομές
- 84: Σειρές | Μιγαδικοί αριθμοί | Αριθμός π
- 85: Γεωμετρία | Τρίγωνα | Α Λυκείου
- 86: Γεωμετρία | Κύκλος | Μαθηματικοί διαγωνισμοί
- 87: Γεωμετρία | Κύκλος
- 88: Γεωμετρία | Τρίγωνα
- 90: Γεωμετρία | εμβαδόν
- 91: Γεωμετρία | Μαθηματικοί διαγωνισμοί | εμβαδόν
- 92: Ανισότητες | Συναρτήσεις | Άλγεβρα
- 93: Γρίφοι | Πυθαγόρειο θεώρημα
- 95: Γεωμετρία | Τρίγωνα | εμβαδόν
- 96: Γεωμετρία | Τρίγωνα | Πυθαγόρειο θεώρημα
- 98: Γεωμετρία | Κύκλος | Τρίγωνα
- 99: Κυπριακή Μαθηματική εταιρεία | Μαθηματικοί διαγωνισμοί

## DESC
- 75: Τρία μοναδιαία τετράγωνα, δύο κάτω και ένα στη μέση επάνω: ποια είναι η ακτίνα του μικρότερου κύκλου που τα περιέχει όλα; Με αναλυτική απάντηση.
- 79: Πρόβλημα G5 της IMO Shortlist 2001: εξωτερικά ισοσκελή τρίγωνα σε οξυγώνιο τρίγωνο ABC και το άθροισμα τριών λόγων, με νέο σχήμα και απόδειξη.
- 80: Δύο όμοια ισοσκελή τρίγωνα OAS και OBT με κοινή κορυφή O: δύο ανισότητες για το τμήμα BS και η ερώτηση αν μπορεί να είναι BS = AS.
- 81: Σε ρόμβο ADFG με ύψος AE ζητείται πόσα τρίγωνα του σχήματος είναι όμοια με το ABC. Πέντε επιλογές και η λύση με όλα τα τρίγωνα.
- 82: Με AB = 5, BC = 6, CD = 4 και DA = 1, σχεδιάζουμε όλες τις δυνατές θέσεις των κορυφών C και D ενός τετραπλεύρου. Λύση με σχήμα.
- 83: Οι κορυφές ρόμβου με γωνία 120° βρίσκονται σε δύο υπερβολές y = k₁/x και y = k₂/x. Ζητείται η απόλυτη τιμή του λόγου k₁/k₂.
- 84: Δισέλιδο άρθρο σε PDF με δύο αποδείξεις για το άθροισμα των 1/n²: με τη σειρά του arcsin και με το θεώρημα των υπολοίπων.
- 85: Σε τρίγωνο ABC με FC = 2AF και G μέσο του BF, η AG τέμνει τη BC στο E. Λύση για τον λόγο BE/EC με γνώσεις Α΄ Λυκείου.
- 86: Λύση προβλήματος της AHSME 1971: από δύο τόξα 42° και 38° βρίσκουμε το άθροισμα δύο γωνιών με εγγεγραμμένες και μία εξωτερική γωνία.
- 87: Τετράπλευρο ABCD σε ημικύκλιο διαμέτρου AD = 4 με AB = BC = 1: η πλευρά CD υπολογίζεται με ισοσκελές τρίγωνο και τέμνουσες κύκλου.
- 88: Γεωμετρική λύση για τις γωνίες C και D κυρτού τετραπλεύρου με δεδομένες γωνίες 20°, 60°, 50° και 30°, με βοηθητικό ισόπλευρο τρίγωνο.
- 90: Σημείο μέσα σε παραλληλόγραμμο απέχει 1, 4, 7 και 8 από τις κορυφές. Λύση για το μέγιστο εμβαδόν με εγγράψιμο τετράπλευρο και τρία σχήματα.
- 91: Δύο κάθετα τμήματα μήκους 34 χωρίζουν τετράγωνο σε τέσσερα μέρη με γνωστούς λόγους εμβαδών. Αναλυτική λύση για το εμβαδόν (AIME 2014).
- 92: Δύο ανισώσεις με απόλυτες τιμές λύνονται από τις γραφικές παραστάσεις των y = |2x − 4| − 2 και y = −|x + 2| + 8.
- 93: Ένας στύλος έσπασε και η κορυφή του άγγιξε το έδαφος σε απόσταση ίση με το μισό του αρχικού ύψους. Σε ποιο ύψος έγινε το σπάσιμο;
- 95: Κύκλος με διάμετρο την πλευρά AC ισοσκελούς τριγώνου ABC τέμνει τις AB και BC στα S και T. Ο λόγος (BST)/(ASTC) με τη βοήθεια των a, b.
- 96: Στο ορθογώνιο τρίγωνο με πλευρές 6, 8, 10 οι διχοτόμοι των γωνιών A και B τέμνονται στο P. Υπολογισμός του λόγου PB : PA.
- 98: Οξυγώνιο τρίγωνο με γωνία C = 60°, κύκλος που εφάπτεται στην AB στο B και το μέσο M του CV: η γωνία DMU βρίσκεται με εγγράψιμο τετράπλευρο.
- 99: Τα τέσσερα προβλήματα του Α΄ Παγκύπριου Διαγωνισμού Επιλογής 2022 για EGMO, BMO και IMO, με σύντομες λύσεις για το καθένα.

## NOTES
- 79: the old picture («IMO 2001 Problem 5») was a wrong attribution and is replaced by an SVG. The value 4 is proved in the answer and confirmed numerically.
- 80: the original figure on mathematica.gr could not be seen (browser check). The new SVG puts B on OA and T on OS; this position is my reading of the text (a > b, one common letter O) and makes α, β, γ correct. If the owner still has the original figure, compare.
- 82: the cartoon of the post is only decoration; kept.
- 83: the figure is a sketch, its angle C is not 120°; the text is right.
- 84: the PDF has small slips (terms n = 0 in the last sums); they are named in the text. The PDF calls the closed form of Σ1/n³ an open problem, which is right.
- 86, 88, 90, 91: old blogspot.gr links redirect properly; replaced by the present addresses.
- 99: the formula pictures were hot-linked from mathematica.gr; only the emblem and the board, on blogger.googleusercontent.com, stay.
- Outside the batch: 2470135239495154426 (2024/04) and 5723026493189551048 (2015/06) are the same problem with the same figure (a/b, two right triangles and a pentagon). Not decided here.

## UNVERIFIED
Nothing left open except the original figure of #80 (see NOTES).
