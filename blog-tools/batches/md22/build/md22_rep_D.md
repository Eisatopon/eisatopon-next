## 17 — Mathematics and Youth 2019
OLD:
```
#mym499-510 .note{border-left:3px solid #b58a49;background:#fff8ea;padding:9px 12px;font-size:14px;margin:10px 0}
```
NEW:
```

```
Evidence: CSS class of the removed editorial notes

## 17 — Mathematics and Youth 2019
OLD:
```
 Ορισμένα σημεία της αρχικής ηλεκτρονικής μεταγραφής χρειάζονται έλεγχο στα πρωτότυπα τεύχη.
```
NEW:
```

```
Evidence: editorial residue; the points are now repaired or removed

## 17 — Mathematics and Youth 2019
OLD:
```
Can a square of side 2019 be partitioned into \(n\) triangles such that
```
NEW:
```
Is there a positive integer \(n\) such that a square of side 2019 can be partitioned into \(n\) triangles so that
```
Evidence: 499: molympiad.net source page «Does there exist a positive integer n and a decomposition of this square into n triangles satisfying…» (the quantifier on n was lost)

## 17 — Mathematics and Youth 2019
OLD:
```
<li>For triangle \(ABC\), with sides \(a,b,c\) and altitudes \(h_a,h_b,h_c\), prove the inequality stated in the source:
\[
\frac a{h_c}+\frac b{h_b}+\frac c{h_c}
\geq2\left(\tan\frac A2+\tan\frac B2+\tan\frac C2\right).
\]
<div class="note">The first denominator is printed as \(h_c\) rather than \(h_a\) in the source.</div></li>
```
NEW:
```
<li>For triangle \(ABC\), with sides \(a,b,c\) and altitudes \(h_a,h_b,h_c\), prove
\[
\frac a{h_a}+\frac b{h_b}+\frac c{h_c}
\geq2\left(\tan\frac A2+\tan\frac B2+\tan\frac C2\right).
\]</li>
```
Evidence: 500: the printed a/h_c+b/h_b+c/h_c is false (random triangles: margin down to −8.07 with R=1/2); with h_a (the «altitudes and the corresponding sides» of the source, as the terms b/h_b, c/h_c) 400000 random triangles give margin ≥0, equality for the equilateral triangle

## 17 — Mathematics and Youth 2019
OLD:
```
<li>Sequences \((x_n),(y_n)\) have initial values in
\[
\left[\frac12,\frac{\sqrt3}{2}\right]
\]
and satisfy the transcribed recurrences
\[
x_{n+1}=\sqrt{1-y_2^2},\qquad
y_{m+}=\frac1{\sqrt{21}}\sqrt{9-5x_n^2}.
\]
Prove convergence and find their limits.
<div class="note">Both recurrence indices need verification in the source.</div></li>
```
NEW:
```
<li>Sequences \((x_n),(y_n)\) have initial values in
\[
\left[\frac12,\frac{\sqrt3}{2}\right]
\]
and satisfy
\[
x_{n+1}=\sqrt{1-y_n^2},\qquad
y_{n+1}=\frac1{\sqrt{21}}\sqrt{9-5x_n^2}\qquad(n\geq1).
\]
Prove convergence and find their limits.</li>
```
Evidence: 500: source prints y_2, y_{m+} «for all n»: general recurrence, indices n and n+1. Check: with Y=y², X=x², X=1−Y, 21Y=9−5X gives y=1/2, x=√3/2, the endpoints of the given interval; the map keeps the interval and contracts (factor √(5/21))

## 17 — Mathematics and Youth 2019
OLD:
```
Find nonnegative pairs \((x,y)\) satisfying
```
NEW:
```
Find all pairs \((x,y)\) of nonnegative integers satisfying
```
Evidence: 501: for real numbers every x≥0 gives a solution y, so the pairs must be integers; computation x≤199: only x=1, 1+9+54=4³

## 17 — Mathematics and Youth 2019
OLD:
```
<li>For triangle \(ABC\), denote its exradii by \(r_a,r_b,r_c\). Prove the inequality given in the source:
\[
\frac{r_a}{r_b}+\frac{r_b}{r_e}+\frac{r_c}{r_o}
\geq\frac ab+\frac bc+\frac ca.
\]
<div class="note">The symbols \(r_e,r_o\) are undefined and must be checked.</div></li>
```
NEW:
```
<li>For triangle \(ABC\), denote its exradii by \(r_a,r_b,r_c\). Prove
\[
\frac{r_a}{r_b}+\frac{r_b}{r_c}+\frac{r_c}{r_a}
\geq\frac ab+\frac bc+\frac ca.
\]</li>
```
Evidence: 501: only r_a,r_b,r_c are defined; the cyclic reading r_a/r_b+r_b/r_c+r_c/r_a holds for 400000 random triangles (margin ≥0, equality for the equilateral)

## 17 — Mathematics and Youth 2019
OLD:
```
A=10^{10}+10^{10^1}+10^{10^2}
```
NEW:
```
A=10^{10}+10^{10^2}+10^{10^3}
```
Evidence: 502: 10^{10^k}≡4 (mod 7) for every k≥1. Printed: 11 terms, A≡44−5≡4 (mod 7), so false; 10^{10} and 10^{10^1} are the same number written twice. Without the repetition: 10 terms, A≡40−5=35≡0 (mod 7)

## 17 — Mathematics and Youth 2019
OLD:
```
<li>Externally to cyclic quadrilateral \(ABCD\), draw squares \(ABMN,BCPQ,CDRS,DAUV\). Let \(B'=PQ\cap MN\), \(D'=UV\cap RS\). Prove the midpoint of \(B'D'\) lies on \(BD\).
<div class="note">The final point labels are corrupted in the source.</div></li>
```
NEW:
```
<li>Externally to cyclic quadrilateral \(ABCD\), draw squares \(ABMN,BCPQ,CDRS,DAUV\). Let \(B'=PQ\cap MN\), \(D'=UV\cap RS\). Prove the midpoint of \(B'D'\) lies on \(BD\).</li>
```
Evidence: 502: the statement as it stands (midpoint of B'D' on BD) checked numerically on random cyclic quadrilaterals, error 1e-15; only the note goes

## 17 — Mathematics and Youth 2019
OLD:
```
In a semicircle of diameter \(AB=2R\),
```
NEW:
```
In a semicircle with center \(O\) and diameter \(AB=2R\),
```
Evidence: 503: molympiad.net source page «a half circle with the center O and the diameter AB=2R»; O was used but not defined

## 17 — Mathematics and Youth 2019
OLD:
```
<li>From \(K\) outside circle \((O)\), draw tangents \(KI,KJ\). Choose the center \(O'\) on the opposite ray of \(IO\) as described in the source. A second circle centered at \(O'\), passing through \(J\), meets \((O)\) again at \(A\). Line \(AI\) meets the second circle at \(D\); the line through \(K\) perpendicular to \(O'D\) meets it at \(B,C\). Prove \(I\) is the incenter of \(ABC\).
<div class="note">The choice of \(O'\) is mistyped in the original.</div></li>
```
NEW:
```
<li>From \(K\) outside circle \((O)\), draw tangents \(KI,KJ\). Choose any point \(O'\) on the opposite ray of \(IO\). A second circle centered at \(O'\), passing through \(J\), meets \((O)\) again at \(A\). Line \(AI\) meets the second circle at \(D\); the line through \(K\) perpendicular to \(O'D\) meets it at \(B,C\). Prove \(I\) is the incenter of \(ABC\).</li>
```
Evidence: 503: molympiad.net source page «On the opposite ray of IO take an arbitrary point O. The circle with center O' radius O'J…» (missing prime); numerically I is the incenter of ABC for random O' on that ray (error 1e-16)

## 17 — Mathematics and Youth 2019
OLD:
```
choose interior \(H\) with
```
NEW:
```
choose \(H\) inside angle \(A\) with
```
Evidence: 506: molympiad.net source page «the point in the interior domain determined by the angle A»; H lies outside triangle ABC (HB⊥BA, HC⊥CA). ∠HMN=90° numerically

## 17 — Mathematics and Youth 2019
OLD:
```
<li>Find positive integers \(x,y\) satisfying
\[
1+5^x=2^y+5\cdot2^2.
\]</li>
```
NEW:
```
<li>Find positive integers \(x,y,z\) satisfying
\[
1+5^x=2^y+5\cdot2^z.
\]</li>
```
Evidence: 507: printed 5·2² gives no solution (mod 4 forces y=1, then 5^x=21) and nobody writes 20 as 5·2²; with 5·2^z the exponent z was read as 2: search x<40, y,z<95 gives exactly one solution (2,4,1): 1+25=16+10

## 17 — Mathematics and Youth 2019
OLD:
```
<li>For \(a,b,c\geq0\), with at most one zero, prove for positive integer \(n\) the inequality in the source:
\[
\begin{aligned}
&amp;\frac{a^{2^2}+b^{2^n}}{a^{2^2}+c^{2^n}}
+\frac{b^{2^n}+c^{2^n}}{b^{2^n}+a^{2^n}}
+\frac{c^{2^n}+a^{2^n}}{c^{2^n}+b^{2^n}}\\
&amp;\geq\frac{a+b}{a+c}+\frac{b+c}{b+a}+\frac{c+a}{c+b}.
\end{aligned}
\]
<div class="note">The source uses \(2^2\) in two places where \(2^n\) may have been intended.</div></li>
```
NEW:
```

```
Evidence: 508, REMOVED: the misprint 2^2 cannot be cured: even with 2^n the inequality is false. n=1, (a,b,c)=(0,15,14), exact fractions: left − right = −0.00289; for n=2,3 random search also gives negative margins (−0.0027, −0.0013)

## 17 — Mathematics and Youth 2019
OLD:
```
<li>For triangle angles \(A,B,C\), find the value of
\[
\sin A+\sin B+\sin C-\sin A\sin B\sin C.
\]</li>
```
NEW:
```

```
Evidence: 508, REMOVED: «find the value» of a quantity that is not constant: 1.949 for the equilateral, 1.914 for the isosceles right triangle; range (0,2) with no maximum or minimum attained

## 17 — Mathematics and Youth 2019
OLD:
```
<li>Let acute triangle \(ABC\) be inscribed in circle \((\Omega)\). Choose \(E\in CA,F\in AB\) so that \(BCEF\) is cyclic. The perpendicular bisector of \(CE\) meets \(BC,EF\) at \(N,R\); that of \(BF\) meets \(BC,EF\) at \(M,Q\). Reflect \(E\) in \(RM\) to \(K\), and \(F\) in \(QN\) to \(L\). Define \(S=RK\cap QB\), \(T=QL\cap RC\).
<p>a) Prove \(Q,R,S,T\) are concyclic on circle \((\omega)\).</p>
<p>b) Prove \((\omega)\) and \((\Omega)\) are tangent.</p>
<div class="note">The source prints \(Q^B\) in the construction of \(S\); it requires verification.</div></li>
```
NEW:
```
<li>Let acute triangle \(ABC\) be inscribed in circle \((\Omega)\). Choose \(E\in CA,F\in AB\) so that \(BCEF\) is cyclic. The perpendicular bisector of \(CE\) meets \(BC,EF\) at \(N,R\); that of \(BF\) meets \(BC,EF\) at \(M,Q\). Reflect \(E\) in \(RM\) to \(K\), and \(F\) in \(QN\) to \(L\). Define \(S=RK\cap QB\), \(T=QL\cap RC\).
<p>a) Prove \(Q,R,S,T\) are concyclic on circle \((\omega)\).</p>
<p>b) Prove \((\omega)\) and \((\Omega)\) are tangent.</p></li>
```
Evidence: 510: S=RK∩QB: with this reading both claims hold numerically (Q,R,S,T concyclic, ω tangent to Ω, errors 1e-16), so Q^B in the source is just QB

## 17 — Mathematics and Youth 2019
OLD:
```
<strong>144 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>130 μαθηματικών προβλημάτων</strong>
```
Evidence: script count of <li>: now 132, after the edits 130

## 18 — Mathematics and Youth 2018
OLD:
```
#mym487-498 .note{border-left:3px solid #b58a49;background:#fff8ea;padding:9px 12px;font-size:14px;margin:10px 0}
```
NEW:
```

```
Evidence: CSS class of the removed editorial notes

## 18 — Mathematics and Youth 2018
OLD:
```
 Σε ορισμένα σημεία η ηλεκτρονική μεταγραφή της αρχικής πηγής παρουσιάζει ασάφειες.
```
NEW:
```

```
Evidence: editorial residue

## 18 — Mathematics and Youth 2018
OLD:
```
<li>Given positive \(a_1,\ldots,a_n\), find \(\lambda\in\mathbb R\) such that for every real \(x\),
\[
a_1^x+a_2^x+\cdots+a_n^x\geq n+\lambda x.
\]
<div class="note">The original transcription repeats \(a_2^x\) in its final term.</div></li>
```
NEW:
```
<li>Given positive \(a_1,\ldots,a_n\), find \(\lambda\in\mathbb R\) such that for every real \(x\),
\[
a_1^x+a_2^x+\cdots+a_n^x\geq n+\lambda x.
\]</li>
```
Evidence: 487: the statement already has the right last term a_n^x (λ=ln(a_1…a_n)); only the note goes

## 18 — Mathematics and Youth 2018
OLD:
```
<li>Let nonzero triples \((a,b,c)\), \((x,y,z)\) satisfy
\[
a+b+c=x+y+z=ax+by+cz=0.
\]
Prove that
\[
P=\frac{(b+c)^2}{ab+bc+ca}
+\left(\frac{y+z}{xy+yz+zx}\right)^2
\]
is constant.
<div class="note">The placement of the square in the second term requires checking against the original.</div></li>
```
NEW:
```
<li>Let nonzero triples \((a,b,c)\), \((x,y,z)\) satisfy
\[
a+b+c=x+y+z=ax+by+cz=0.
\]
Prove that
\[
P=\frac{(b+c)^2}{ab+bc+ca}
+\frac{(y+z)^2}{xy+yz+zx}
\]
is constant.</li>
```
Evidence: 488: with (y+z)²/(xy+yz+zx), P=−2a²/(a²+b²+c²)−2x²/(x²+y²+z²)=−2·(1−1/3)=−4/3, because the two triples and (1,1,1) are orthogonal; the version of the post is not homogeneous in (x,y,z), so it is not constant

## 18 — Mathematics and Youth 2018
OLD:
```
x_0=\cos\frac\pi{21}+
```
NEW:
```
x_0=\cos\frac{2\pi}{21}+
```
Evidence: 488: printed x_0: 4x³+2x²−7x−5=0.7511≠0, false. Search over all cos(iπ/21)+cos(jπ/21)+cos(kπ/21): the only sum containing 8π/21 and 10π/21 that is a root is with 2π/21 (value 0 to 1e-10)

## 18 — Mathematics and Youth 2018
OLD:
```
<li>Let \(ABC\) be isosceles at \(A\), with \(BC=a\), \(AC=b\), and the apex angle given as \(180^\circ\). Externally construct isosceles triangle \(ABD\) at \(A\), with \(\angle BAD=36^\circ\). Find its perimeter.
<div class="note">The stated apex angle \(180^\circ\) makes triangle \(ABC\) degenerate; verify the original.</div></li>
```
NEW:
```
<li>Let \(ABC\) be isosceles at \(A\), with \(BC=a\), \(AC=b\), and \(\angle A=108^\circ\). Externally construct isosceles triangle \(ABD\) at \(A\), with \(\angle BAD=36^\circ\). Find the perimeter of \(ABD\) in terms of \(a,b\).</li>
```
Evidence: 491: 180° is degenerate; digits transposed from 108°: then a=2b·sin54°, BD=2b·sin18°=a−b, so the perimeter is b+b+(a−b)=a+b, «in terms of a and b» as the source asks

## 18 — Mathematics and Youth 2018
OLD:
```
In a quadrilateral \(ABCD\) inscribed in the circle with diameter \(AC\),
```
NEW:
```
In a quadrilateral \(ABCD\) inscribed in the circle \((O)\) with diameter \(AC\),
```
Evidence: 492: (O) was used without definition; identity verified numerically

## 18 — Mathematics and Youth 2018
OLD:
```
<li>Let \(p\) be an odd prime and \(a_1,\ldots,a_p\) an arithmetic progression with difference \(d\), \(p\nmid d\). Prove the divisibility statement involving
\[
\prod_{i=1}^p\left(a_i+a_1a_2\cdots a_p\right)
\]
and \(p^2\).
<div class="note">The original ends with a colon and \(p^2\); the exact divisibility relation needs verification.</div></li>
```
NEW:
```
<li>Let \(p\) be an odd prime and \(a_1,\ldots,a_p\) an arithmetic progression with difference \(d\), \(p\nmid d\). Prove that
\[
\prod_{i=1}^p\left(a_i+a_1a_2\cdots a_p\right)
\]
is divisible by \(p^2\).</li>
```
Evidence: 492: the colon of the source is the Vietnamese sign ⋮ «divisible by». Computation p=3,5,7,11, a_1=−20..19, d=1..29, p∤d: always divisible by p², not always by p³

## 18 — Mathematics and Youth 2018
OLD:
```
<li>In a right prism with equilateral bases \(ABC,A'B'C'\), let \(\alpha\) be the angle between line \(BC\) and plane \((A'BC)\). Prove
\[
\sin\alpha\leq2\sqrt3-3.
\]
<div class="note">Line \(BC\) lies in the stated plane; the original geometric specification is inconsistent.</div></li>
```
NEW:
```
<li>In a right prism with equilateral bases \(ABC,A'B'C'\), let \(\alpha\) be the angle between line \(BC'\) and plane \((A'BC)\). Prove
\[
\sin\alpha\leq2\sqrt3-3.
\]</li>
```
Evidence: 493: BC lies in the plane (α=0). For BC' (side 1, height h): sin α=(√3/2)h/√((h²+3/4)(h²+1)), maximum (√3/2)/(1+√3/2)=2√3−3, exactly the stated bound

## 18 — Mathematics and Youth 2018
OLD:
```
<li>Find the greatest positive \(k\) such that for all \(a,b,c&gt;0\),
\[
a^2+b^2+c^2+k(a+b+c)
\geq3+k(ab+bc+ca).
\]</li>
```
NEW:
```

```
Evidence: 493, REMOVED: no such k exists: a=b=c=t gives 3(t−1)(t+1−kt)≥0 for all t>0, impossible (k≠2: sign change at t=1; k=2: −3(t−1)²<0). A condition on a,b,c is missing also in the source, not recoverable uniquely

## 18 — Mathematics and Youth 2018
OLD:
```
A class has \(n\) students attending \(n-1\) clubs.
```
NEW:
```
A class has \(n\) students and \(n-1\) clubs, and every student attends at least one club.
```
Evidence: 494: without this the claim is false: n=2, one club attended by only one student (the only group of two has 1 member in the club). With it linear algebra mod 2 gives a nonempty group, and a single student is excluded

## 18 — Mathematics and Youth 2018
OLD:
```
<li>For \(x,y,z\geq0\), prove
\[
[(x+y)(y+z)(z+x)]^2
\geq xyz(2x+y+z)(2y+z+x)(2z+x+y).
\]
<div class="note">The final factor in the original is corrupted; verify it before publishing.</div></li>
```
NEW:
```
<li>For \(x,y,z\geq0\), prove
\[
[(x+y)(y+z)(z+x)]^2
\geq xyz(2x+y+z)(2y+z+x)(2z+x+y).
\]</li>
```
Evidence: 496: factor (2z+x+y) is right: source «(2z+x)+y)» with a stray bracket; 400000 random triples: margin ≥0, equality x=y=z

## 18 — Mathematics and Youth 2018
OLD:
```
<li>In semicircle \((O;R)\) with diameter \(AB\), let \(Ax\) be its tangent at \(A\), and choose \(K\in Ax\) with \(AK=R\). Circle \((K;R)\) meets \(KB\) at \(I\); circle \((B;BI)\) meets \((O)\) at \(E\). Ray \(BE\) meets \(Ax\) at \(C\). Prove the median of \(BC\) is tangent to \((O)\).
<div class="note">The construction does not identify the triangle associated with the median.</div></li>
```
NEW:
```
<li>In semicircle \((O;R)\) with diameter \(AB\), let \(Ax\) be its tangent at \(A\), and choose \(K\in Ax\) with \(AK=R\). Circle \((K;R)\) meets \(KB\) at \(I\); circle \((B;BI)\) meets \((O)\) at \(E\). Ray \(BE\) meets \(Ax\) at \(C\). Prove that the perpendicular bisector of \(BC\) is tangent to \((O)\).</li>
```
Evidence: 496: R=1: BI=BE=√5−1, cos∠ABC=(√5−1)/2, BC=√5+1; the perpendicular bisector of BC is at distance (√5+1)/2−(√5−1)/2=1=R from O. «Median of a segment» = its perpendicular bisector

## 18 — Mathematics and Youth 2018
OLD:
```
In cyclic quadrilateral \(ABCD\), let \(E=AC\cap BD\), \(F=AD\cap BC\).
```
NEW:
```
Let \(ABCD\) be a quadrilateral inscribed in circle \((O)\), and let \(E=AC\cap BD\), \(F=AD\cap BC\).
```
Evidence: 496: molympiad.net source page «quadrilateral ABCD inscribed in circle (O)»; (O) was undefined. Claim verified numerically

## 18 — Mathematics and Youth 2018
OLD:
```
</ol></section></article>
<p>b) Prove \(RT\) passes through a fixed point.</p>
```
NEW:
```
<li>Triangle \(ABC\), with \(AB\lt AC\), is inscribed in a fixed circle \((O)\); points \(B,C\) are fixed and \(A\) varies, with \(A\) and \(O\) always on the same side of \(BC\). Circle \((O')\) is internally tangent to \((O)\) at \(T\), and tangent to \(AB,AC\) at \(P,Q\). Line \(PQ\) meets \(BC\) at \(R\). Lines \(TB,TC\) meet \((O')\) again at \(E,F\).
<p>a) Prove \(EF\parallel BC\).</p>
<p>b) Prove \(RT\) passes through a fixed point.</p></li>
```
Evidence: 498: the first half of problem 8 was lost and the list, section and article were closed too early. Text from the source page (Issue 498, 8th problem: «Given a triangle ABC (AB<AC), inscribed in a given circle (O)… a) EF ∥ BC b) RT always passes through a fixed point»). b) checked numerically (error 1e-16), a) by the homothety at T

## 18 — Mathematics and Youth 2018
OLD:
```
a+b+c+2=2abc,
```
NEW:
```
a+b+c+2=abc,
```
Evidence: 498: printed 2abc is false (margin −0.083, e.g. a=b=c≈1.476 gives 2.08>2); with abc 400000 random triples hold, equality exactly at a=b=c=2, 3·4/√36=2

## 18 — Mathematics and Youth 2018
OLD:
```
<li>People sit on a bench, one by one. Each person avoids seats adjacent to anyone already seated whenever possible, and otherwise chooses any empty seat. Count the possible arrangements.
<div class="note">The number of seats and people is absent from the original statement.</div></li>
```
NEW:
```

```
Evidence: 498, REMOVED: number of seats and people missing in the source too, cannot be answered

## 18 — Mathematics and Youth 2018
OLD:
```
Find equality cases.</li>



<p style="border-top: 1px solid rgb(214, 226, 234); color: #60717b; font-size: 14px; padding-top: 16px;">
<strong>Πηγή:</strong> Mathematics and Youth Magazine Problems – Issues 487–498 (2018).</p>
```
NEW:
```
Find equality cases.</li>
</ol>
</section>



<p style="border-top: 1px solid rgb(214, 226, 234); color: #60717b; font-size: 14px; padding-top: 16px;">
<strong>Πηγή:</strong> Mathematics and Youth Magazine Problems – Issues 487–498 (2018).</p>

</article>
```
Evidence: 498: closing tags of the list, section and article put in their right place

## 18 — Mathematics and Youth 2018
OLD:
```
<strong>138 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>137 μαθηματικών προβλημάτων</strong>
```
Evidence: script count of <li>: now 138, after the edits 137

## 25 — Mathematics and Youth 2009
OLD:
```
<p><strong>Εκδοτική σημείωση:</strong> Ορισμένα σημεία της μεταγραφής είναι ελλιπή ή ασαφή. Διατηρούνται ως έχουν, έως ότου ελεγχθούν στο πρωτότυπο.</p>
```
NEW:
```

```
Evidence: editorial residue

## 25 — Mathematics and Youth 2009
OLD:
```
six hemispheres whose diameters are the edges
```
NEW:
```
six balls whose diameters are the edges
```
Evidence: 379: a hemisphere is not determined by a diameter; for the balls the claim is true: if every edge were seen from an interior point at an angle <90°, 0 could not be a positive combination of the four vectors to the vertices

## 25 — Mathematics and Youth 2009
OLD:
```
<li>In triangle \(ABC\), choose \(A_1,A_2\in BC\), \(B_1,B_2\in CA\), \(C_1,C_2\in AB\), so that \(A_1A_2B_1B_2C_1C_2\) is a convex hexagon with equal opposite sides and triangles \(AA_1A_2\), \(BB_1B_2\), \(CC_1C_2\) have equal areas. Prove that lines \(A_1B_2,B_1C_2,C_1A_2\) are collinear.</li>
```
NEW:
```
<li>In triangle \(ABC\), choose \(A_1,A_2\in BC\), \(B_1,B_2\in CA\), \(C_1,C_2\in AB\), so that \(A_1A_2B_1B_2C_1C_2\) is a convex hexagon with equal opposite sides and triangles \(AA_1A_2\), \(BB_1B_2\), \(CC_1C_2\) have equal areas. Prove that lines \(A_1B_2,B_1C_2,C_1A_2\) are concurrent.</li>
```
Evidence: 379: six random hexagons satisfying all the conditions (solved numerically): the three lines always pass through one point (error 1e-11) and never coincide

## 25 — Mathematics and Youth 2009
OLD:
```
\(\sqrt[3]{32}m\)
```
NEW:
```
\(\dfrac{m}{\sqrt[3]{16}}\)
```
Evidence: 379: m=2.6538; numerical minimum of P is 1.05319=m/∛16, whereas ∛32·m=8.4255. At a=b=c=t/(3∛2) the condition becomes t³+54t−162=0 and P=3a/2=t/∛16

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Find all functions continuous on \([0,1]\), differentiable on \((0,1)\), satisfying
\[f(0)=f(1)=\frac{2009}{11},\qquad
20f(x)+11f(x)+2009\leq0.\]
<strong>Editorial note:</strong> The differential condition may be corrupted in the source.</li>
```
NEW:
```

```
Evidence: 379, REMOVED: as printed 20f+11f+2009≤0 contradicts f(0)>0 and continuity; with 20f′ there is still no solution (e^{11x/20}(f+2009/11) would have to decrease from its value at 0, but it is larger at 1); the original condition is not recoverable

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Let \(x_0=a\) and
\[x_{n+1}=x_n+\sin x+2\pi,\]
where \(a,x\in\mathbb R\). Find
\[\lim_{n\to\infty}\frac{x_1+\cdots+x_n}{n^2}.\]
<strong>Editorial note:</strong> The recurrence uses \(x\) rather than \(x_n\), as printed in the available transcription.</li>
```
NEW:
```
<li>Let \(x_0=a\) and
\[x_{n+1}=x_n+\sin x+2\pi\quad(n\geq0),\]
where \(a,x\) are fixed real numbers. Find
\[\lim_{n\to\infty}\frac{x_1+\cdots+x_n}{n^2}.\]</li>
```
Evidence: 380: the source says explicitly «where a, x ∈ ℝ»: x is a fixed parameter, x_n=a+n(sin x+2π) and the limit is (sin x+2π)/2; the statement is correct, only the note goes

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Let \(AH\) be the altitude of triangle \(ABC\). Choose \(D\) in the half-plane of \(BC\) containing \(A\), such that
\[DB=DC=\frac{AB}{\sqrt2}.\]
Prove that \(BD,DH,HA\) are side lengths of a right triangle.</li>
```
NEW:
```

```
Evidence: 382, REMOVED: false: for C=(2c,0), A=(h,k), B=O we get DH²=BD²+h²−2hc, so a right triangle arises only under an extra condition (∠A=90°, or AB=AC). e.g. AB²=5, h=1,k=2,c=1.5: BD²=2.5, DH²=0.5, HA²=4 — not right-angled. The condition is missing in the source and is not unique; Vietnamese original not found

## 25 — Mathematics and Youth 2009
OLD:
```
For triangle side lengths \(a,b,c\) with \(abc=1\),
```
NEW:
```
For the side lengths \(a,b,c\) of an acute triangle with \(abc=1\),
```
Evidence: 383: for obtuse triangles a denominator 2ac·cosB changes sign and T→−∞ (numerically −918084), no minimum; all denominators are positive exactly for acute triangles, and there the minimum is 6 (equilateral)

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Replace distinct letters with distinct digits so that
\[\mathrm{VE}+\mathrm{TRUONG}+\mathrm{SA}=22\cdot12\cdot2009.\]</li>
```
NEW:
```

```
Evidence: 384, REMOVED: no solution: ten different letters use all digits 0–9, so the left side ≡45≡0 (mod 9), while 22·12·2009=530376≡6 (mod 9); full search confirms

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Inside a square \(ABCD\), choose points \(P,Q\) such that \(BP\parallel DQ\) and
\[BP^2+DO^2=PQ^2.\]
Find \(\angle PAQ\). <strong>Editorial note:</strong> Point \(O\) is undefined in the source.</li>
```
NEW:
```
<li>Inside a square \(ABCD\), choose points \(P,Q\) such that \(BP\parallel DQ\) and
\[BP^2+DQ^2=PQ^2.\]
Find \(\angle PAQ\).</li>
```
Evidence: 385: O is undefined, DQ is the segment of the hypothesis BP∥DQ; with DQ random configurations always give ∠PAQ=45°

## 25 — Mathematics and Youth 2009
OLD:
```
For \(a\leq b\leq c\) satisfying
```
NEW:
```
For \(0\lt a\leq b\leq c\) satisfying
```
Evidence: 386: without positivity there is no minimum: a=−1, b=1/c satisfies the condition and P=−c→−∞

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Let
\[x_1=a&gt;1,\quad x_2=1,\quad x_{n+2}=x_n-\ln x_n.\]
Define
\[S_n=\sum_{k=5}^{n-1}(n-k)\ln\sqrt{x_{2k-1}}.\]
Find \(\lim_{n\to\infty}S_n/n\).</li>
```
NEW:
```
<li>Let
\[x_1=a&gt;1,\quad x_2=1,\quad x_{n+2}=x_n-\ln x_n.\]
Define
\[S_n=\sum_{k=1}^{n-1}(n-k)\ln\sqrt{x_{2k-1}}\quad(n\geq2).\]
Find \(\lim_{n\to\infty}S_n/n\).</li>
```
Evidence: 386: the source defines S_n for n≥2, which needs the lower index 1; then ln x_{2k−1}=x_{2k−1}−x_{2k+1} telescopes and the limit is (a−1)/2, while from k=5 it would be (x_9−1)/2, not expressible simply

## 25 — Mathematics and Youth 2009
OLD:
```
as the midpoints of chords \(AB,AC\) containing \(P\), on the circumcircles
```
NEW:
```
as the midpoints of the arcs \(AB,AC\) containing \(P\) of the circumcircles
```
Evidence: 387: a chord AB does not contain P; with the arcs the circles (BPS),(CPR) are tangent (4 random configurations, error 1e-16)

## 25 — Mathematics and Youth 2009
OLD:
```
\geq\frac{6rr'}{R'}
```
NEW:
```
\geq\frac{12rr'}{R'}
```
Evidence: 387: minimum of (left side)·R'/(rr') by optimisation over both triangles and P is 12.0000, attained for two equilateral triangles and P the centre; with 6 equality never occurs, although the problem asks for the equality case

## 25 — Mathematics and Youth 2009
OLD:
```
<li>In a right triangle \(ABC\) at \(A\), choose \(D,E,F\) on \(AB,BC,C'A\), respectively, such that \(DE\perp BC\), \(DE=DF\). Let \(M\) be the midpoint of \(EF\). Prove \(\angle BCM=\angle BFE\). <strong>Editorial note:</strong> The point \(C'\) is not defined in the source.</li>
```
NEW:
```
<li>In a right triangle \(ABC\) at \(A\), choose \(D,E,F\) on \(AB,BC,CA\), respectively, such that \(DE\perp BC\), \(DE=DF\). Let \(M\) be the midpoint of \(EF\). Prove \(\angle BCM=\angle BFE\).</li>
```
Evidence: 389: C' is not defined; with F on side CA the equality ∠BCM=∠BFE holds numerically (error 1e-15)

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Solve the equation (as transcribed):
\[\sqrt[3]{x^2+4x+3}+\sqrt[3]{4x^2-9x-3}
-\sqrt[3]{3x^2-2x+2}
+\sqrt[3]{2x^2-3x-2}.\]
<strong>Editorial note:</strong> The right-hand side of the equation is missing.</li>
```
NEW:
```
<li>Solve the equation
\[\sqrt[3]{x^2+4x+3}+\sqrt[3]{4x^2-9x-3}
=\sqrt[3]{3x^2-2x+2}
+\sqrt[3]{2x^2-3x-2}.\]</li>
```
Evidence: 389: the sign «=» was printed as «−»: (x²+4x+3)+(4x²−9x−3)=5x²−5x=(3x²−2x+2)+(2x²−3x−2), so the radicands balance; real roots exist (x=0, x=1, …)

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Let \(p\) be prime, and \(m,n,q\) natural numbers with \(2\leq n\leq m\), \(\gcd(p,q)=1\). Prove the given divisibility property of
\[\binom{qp^n}{n}\]
by \(p^{n+n+1}\).
<strong>Editorial note:</strong> The indices and exponent are unclear in the available transcription.</li>
```
NEW:
```
<li>Let \(p\) be prime, and \(m,n,q\) natural numbers with \(2\leq n\leq m\), \(\gcd(p,q)=1\). Prove that
\[\binom{qp^m}{n}\]
is divisible by \(p^{m-n+1}\).</li>
```
Evidence: 389: printed version is false (p=n=2, q=1: C(4,2)=6, not divisible by 32) and never uses m. C(qp^m,n) divisible by p^{m−n+1}: verified p=2,3,5, q≤7, 2≤n≤m≤5, sharp for p=n=2; v_p=m−v_p(n)≥m−n+1

## 25 — Mathematics and Youth 2009
OLD:
```
Let \(G,I\) be the centroid and incenter of triangle \(ABC\).
```
NEW:
```
Let \(G,I\) be the centroid and incenter of triangle \(ABC\), with \(AB\ne AC\).
```
Evidence: 390: the condition is (c−b)(c+b)=2a(c−b); for AB=AC it always holds and GI⊥BC, so the claim fails; for AB≠AC it gives b+c=2a, i.e. GI∥BC

## 25 — Mathematics and Youth 2009
OLD:
```
<li>For a positive integer \(m\), find all injective functions \(f:\mathbb N\to\mathbb N\) such that, for all \(x,y\in\mathbb N\), the \(m\)-fold iterate of \(f\) equals \(x+y\).
<strong>Editorial note:</strong> The iteration equation in the source does not specify its argument.</li>
```
NEW:
```

```
Evidence: 390, REMOVED: the functional equation has no argument in the source (f(f(f(…)))=x+y), not recoverable

## 25 — Mathematics and Youth 2009
OLD:
```
<li>Let \(f\) be continuous on \([0,1]\), differentiable on \((0,1)\), with \(f(0)=0,f(1)=1\). Prove that for any real \(k_1,k_2\), there exist distinct \(a,b\in(0,1)\) such that
\[\frac{k_1}{f(a)}+\frac{k_2}{f(b)}=k_1+k_2.\]</li>
```
NEW:
```
<li>Let \(f\) be continuous on \([0,1]\), differentiable on \((0,1)\), with \(f(0)=0,f(1)=1\). Prove that for any positive \(k_1,k_2\), there exist distinct \(a,b\in(0,1)\) such that
\[\frac{k_1}{f'(a)}+\frac{k_2}{f'(b)}=k_1+k_2.\]</li>
```
Evidence: 390: printed version is false: f(x)=x, k_1=k_2=1 gives 1/a+1/b>2 on (0,1). With f' (the only use of differentiability) and k_1,k_2>0: take f(c)=k_1/(k_1+k_2) and apply the mean value theorem on [0,c],[c,1]. Positivity is needed: f=x², k_1=1, k_2=−1 would give 1/(2a)=1/(2b), a=b

## TITLE 17: 🏆 Mathematics and Youth – 130 Μαθηματικά Προβλήματα (Issues 499–510)

## TITLE 18: 🏆 Mathematics and Youth – 137 Μαθηματικά Προβλήματα (Issues 487–498)

## TITLE 25: 🏆 Mathematics and Youth – 115 Μαθηματικά Προβλήματα (Issues 379–390)

## NOTES
- Sources found: 2009 = https://www.molympiad.net/2022/04/blog-post_133.html , 2018 = https://www.molympiad.net/2022/03/mathematics-and-youth-magazine-problems_5.html , 2019 = https://www.molympiad.net/2022/03/mathematics-and-youth-magazine-problems.html (plain text: /tmp/claude-0/s/436192197584/scratchpad/md22D_src/2009.txt, 2018.txt, 2019.txt). Every problem of the three posts was compared with them.
- Counts after the edits (script): #17 130 (post says 144, really 132 now), #18 137 (title/intro say 138, 138 <li> now; 2 removed, 1 restored: problem 498.8), #25 115 (title says 122, really 119 now).
- The posts omit about 20 problems of the source pages without saying so (nobody claims completeness); I did not add them, except 498.8 whose part b) was already in the post.
- Changes that rest on computation only (the source has the same defect): #17 500.6, 500.8, 501.8, 502.1, 507.2; #18 488.3, 488.7, 491.2, 493.8, 494.11, 496.4, 498 (abc); #25 379.8–10, 383.6, 385.2, 386.4, 386.12, 387.12, 389.4, 389.6, 389.12, 390.3, 390.11. The least certain are 383.6 («acute» added), 387.12 (constant 12) and 390.11 (two changes); if you prefer, remove them instead (then lower the count of #25).
- Left unchanged, correct but unusual: 498.7 (logarithmic equation) has no real solution: the sum of roots is ≥√5, the fraction ≥−1.62; 502 problem 6 prints (1/4)²+1, probably (1/4)^y+1, but as printed it is solvable; 387.11 has limit +∞.
- Problem numbers in this report are positions inside the CURRENT post, not in the magazine.
- Images agree with the posts (titles only: 2019, 2018, 2009). No links in the posts besides the anchors, which all work.

## UNVERIFIED
- Not proved, only compared with the source: existence/extremum type problems 487 (max antichain), 495 (Pythagorean subset), 501.10, 501.11, 504.11, 500.9 (tetrahedron, |X|), 383.3, 383.5, 387.6, 390.9.
- Searched on the web without result: the Vietnamese originals of issue 382 problem 5 and issue 383 problem 6.

## DESC
- 17: Συλλογή 130 μαθηματικών προβλημάτων από τα τεύχη 499–510 του Mathematics and Youth, με αγγλικές εκφωνήσεις χωρίς λύσεις.
- 18: Συλλογή 137 μαθηματικών προβλημάτων από τα τεύχη 487–498 του Mathematics and Youth, με αγγλικές εκφωνήσεις χωρίς λύσεις.
- 25: Συλλογή 115 προβλημάτων Άλγεβρας, Γεωμετρίας, Θεωρίας Αριθμών και Ανάλυσης από τα τεύχη 379–390 του Mathematics and Youth, χωρίς λύσεις.
