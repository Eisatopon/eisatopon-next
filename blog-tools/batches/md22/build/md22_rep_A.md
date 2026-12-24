## 6 — count (alt)
OLD:
```
συλλογή 137 προβλημάτων
```
NEW:
```
συλλογή 136 προβλημάτων
```
Evidence: li count by script after edits

## 6 — count (intro)
OLD:
```
<strong>137 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>136 μαθηματικών προβλημάτων</strong>
```
Evidence: li count by script after edits

## 6 — 391.11
OLD:
```
<li>A sequence \((x_n)\) is given in the source by
\[
x_0=\alpha,\qquad
x_n=\sqrt{1+\frac1{x_n+1}},
\]
where \(\alpha&gt;1\). Determine its limit.
<p><em>The recurrence index is inconsistent in the original transcription.</em></p></li>
```
NEW:
```
<li>A sequence \((x_n)\) is given by
\[
x_0=\alpha,\qquad
x_{n+1}=\sqrt{1+\frac1{x_n+1}}\quad(n\geq0),
\]
where \(\alpha&gt;1\). Determine its limit.</li>
```
Evidence: source gives "x_0=α, x_n=√(1+1/(x_n+1)), n=0,1,…"; with n starting at 0 and x_0 already given the recurrence can only define x_{n+1}. Computation: converges (limit 1.20557, the real root of x³+x²−x−2=0).

## 6 — 392.3
OLD:
```
<li>Let positive integers \(a,b,c,x,y,z\) satisfy
\[
\begin{cases}
\dfrac1x+\dfrac1y+\dfrac1z=2010,\\
ax^3=by^3=cz^3.
\end{cases}
\]
Prove
\[
x+y+z\geq\frac3{670}.
\]</li>
```
NEW:
```
<li>Let positive real numbers \(a,b,c,x,y,z\) satisfy
\[
\begin{cases}
\dfrac1x+\dfrac1y+\dfrac1z=2010,\\
ax^3=by^3=cz^3.
\end{cases}
\]
Prove
\[
x+y+z\geq\frac3{670}.
\]</li>
```
Evidence: for positive integers 1/x+1/y+1/z ≤ 3 < 2010, so the hypothesis is never satisfied; for positive reals x+y+z ≥ 9/2010 = 3/670 (Cauchy) is exactly the claimed bound.

## 6 — 392.9
OLD:
```
<li>Prove that the equation \(P(x)=2^x\), where \(P\) is a polynomial of degree \(n\), has fewer than \(n+1\) roots.</li>
```
NEW:
```
<li>Prove that the equation \(P(x)=2^x\), where \(P\) is a polynomial of degree \(n\), has at most \(n+1\) real roots.</li>
```
Evidence: "fewer than n+1" is false: n=1, P(x)=x+1 has the two roots x=0, x=1 of x+1=2^x. n+1 differentiations give 2^x(ln2)^{n+1}≠0, so by Rolle at most n+1 roots.

## 6 — 392.11
OLD:
```
<li>Let \(I,R\) be the incenter and circumradius of triangle \(ABC\). Lines \(IA,IB,IC\) meet the circumcircle at \(A_1,B_1,C_1\). Prove
\[
2R+\frac{LA+IB+IC}{3}
\leq LA_1+IB_1+IC_1
\leq\frac52R+\frac{IA+IB+IC}{6}.
\]
<p><em>The symbol L is undefined in the source.</em></p></li>
```
NEW:
```
<li>Let \(I\) be the incenter and \(R\) the circumradius of triangle \(ABC\). Lines \(IA,IB,IC\) meet the circumcircle at \(A_1,B_1,C_1\). Prove
\[
2R+\frac{IA+IB+IC}{3}
\leq IA_1+IB_1+IC_1
\leq\frac52R+\frac{IA+IB+IC}{6}.
\]</li>
```
Evidence: right-hand side of the same formula has IA+IB+IC; 400000 random triangles: both inequalities hold (min difference 1e-14, equality for equilateral).

## 6 — 393.6
OLD:
```
<li>For positive \(a,b,c\) satisfying
\[
\frac1{a+b+1}+\frac1{b+c+1}+
\frac1{c+a+1}\geq1,
\]
prove
\[
a+b+c=ab+bc+ca.
\]</li>
```
NEW:
```
<li>For positive \(a,b,c\) satisfying
\[
\frac1{a+b+1}+\frac1{b+c+1}+
\frac1{c+a+1}\geq1,
\]
prove
\[
a+b+c\geq ab+bc+ca.
\]</li>
```
Evidence: printed equality is false (random a,b,c satisfying the condition give differences up to 10.8); ≥ holds for all random triples (min 8.6e-8).

## 6 — 394.7
OLD:
```
<li>In triangle \(ABC\), \(BC=a,CA=b,AB=c\), a line \(d\) through the incenter meets lines \(AB,AC,BC\) at \(M,N,P\). Prove
\[
\frac a{\overline{BP}\cdot\overline{PC}}+
\frac b{CN\cdot NA}+
\frac c{\overline{AM}\cdot\overline{MB}}
=\frac{(a+b+c)^2}{abc}.
\]</li>
```
NEW:
```
<li>In triangle \(ABC\), \(BC=a,CA=b,AB=c\), a line \(d\) through the incenter meets lines \(AB,AC,BC\) at \(M,N,P\). Prove
\[
\frac a{\overline{BP}\cdot\overline{PC}}+
\frac b{\overline{CN}\cdot\overline{NA}}+
\frac c{\overline{AM}\cdot\overline{MB}}
=\frac{(a+b+c)^2}{abc}.
\]</li>
```
Evidence: the other two terms are signed; numerically the identity holds for every line through I with all three products signed.

## 6 — 395.3
OLD:
```
<li>Find positive \(a,b\) such that
\[
\frac{a^2+b}{b^2-a}
\quad\text{and}\quad
\frac{b^2+a}{a^2-b}
\]
are both integers.</li>
```
NEW:
```
<li>Find positive integers \(a,b\) such that
\[
\frac{a^2+b}{b^2-a}
\quad\text{and}\quad
\frac{b^2+a}{a^2-b}
\]
are both integers.</li>
```
Evidence: the source prints "positive numbers"; for reals there are infinitely many solutions, e.g. a=b=(k+1)/(k−1) makes both fractions equal to k for every integer k≥2; the "both integers" question makes sense only for integers.

## 6 — 396.6 (remove)
OLD:
```
<li>For positive \(a,b,c\) with \(a^2+b^2+c^2=1\), prove
\[
\frac1{1-ab}+\frac1{1-bc}+\frac1{1-ca}
\leq\frac9{2(1+9abc-a-b-c)}.
\]</li>
```
NEW:
```

```
Evidence: false: for a=b→1/√2, c→0 (a²+b²+c²=1) the factor 1+9abc−a−b−c tends to 1−√2<0, so RHS<0<LHS. Random test: denominator reaches −0.40. No unique correction.

## 6 — 396.12
OLD:
```
<li>For acute triangle \(ABC\) with orthocenter \(H\), circumradius \(R\) and inradius \(r\), prove the inequality recorded in the source:
\[
\max\left\{
\frac{HB}{HC}+\frac{HC}{HB'}+
\frac{HC}{HA}+\frac{HA}{HC'}+
\frac{HA}{HB}+\frac{HB}{HA}
\right\}
\geq\frac{2R}{r}-2.
\]
<p><em>The points \(B',C'\) and the maximum's indexing are not defined in the source.</em></p></li>
```
NEW:
```
<li>For acute triangle \(ABC\) with orthocenter \(H\), circumradius \(R\) and inradius \(r\), prove
\[
\max\left\{
\frac{HB}{HC}+\frac{HC}{HB},\
\frac{HC}{HA}+\frac{HA}{HC},\
\frac{HA}{HB}+\frac{HB}{HA}
\right\}
\geq\frac{2R}{r}-2.
\]</li>
```
Evidence: the third pair HA/HB+HB/HA fixes the pattern (primes are stray, max{…} needs separate entries); 400000 random acute triangles: max−(2R/r−2) ≥ 5e-11, equality for equilateral.

## 6 — 397.6
OLD:
```
<li>Circles \((O_1),(O_2)\) intersect at \(K,L\), with centers on the same side of \(KL\). The tangent at \(K\) to \((O_1)\) meets \((O_2)\) at \(A\); the tangent to \((O_2)\) meets \((O_1)\) at \(B\). If
\[
AL=3,\ BL=6,\quad
\tan\angle AKB=-\frac12,
\]
find area \(AKB\).</li>
```
NEW:
```
<li>Circles \((O_1),(O_2)\) intersect at \(K,L\), with centers on the same side of \(KL\). The tangent at \(K\) to \((O_1)\) meets \((O_2)\) at \(A\); the tangent at \(K\) to \((O_2)\) meets \((O_1)\) at \(B\). If
\[
AL=3,\ BL=6,\quad
\tan\angle AKB=-\frac12,
\]
find area \(AKB\).</li>
```
Evidence: source mym-2010.txt: "The tangent line to (O_2) at K meets (O_1) at B".

## 6 — 398.5
OLD:
```
<li>In triangle \(ABC\), \(\angle ACB=70^\circ\), \(\angle ABC=50^\circ\). Let \(D\) midpoint of \(BC\), \(E\) midpoint of \(AD\), and \(EF\perp BC\). Choose \(M\in EF\), let \(N,P\) be its projections on \(AC,AB\). If \(N,E,P\) are collinear, find \(\angle MAB\).</li>
```
NEW:
```
<li>In triangle \(ABC\), \(\angle ACB=70^\circ\), \(\angle ABC=50^\circ\). Let \(D\) midpoint of \(BC\), \(E\) midpoint of \(AD\), and \(EF\perp BC\) with \(F\in BC\). Choose \(M\in EF\), let \(N,P\) be its projections on \(AC,AB\). If \(N,E,P\) are collinear, find \(\angle MAB\).</li>
```
Evidence: source mym-2010.txt: "Draw EF perpendicular to BC (F is on BC)".

## 6 — 398.8
OLD:
```
<li>A line meets \(BC,CA,AB\) of triangle \(ABC\) at \(A',B',C'\). Reflect those points through \(A,B,C\) to \(A'',B'',C''\). Prove the statement concerning the area of triangle \(ABC\).
<p><em>The original source ends here without stating the required area relation.</em></p></li>
```
NEW:
```
<li>A line meets \(BC,CA,AB\) of triangle \(ABC\) at \(A',B',C'\). Reflect those points through \(A,B,C\) to \(A'',B'',C''\). Prove that the area of triangle \(A''B''C''\) is six times the area of triangle \(ABC\).</li>
```
Evidence: sympy with A=(0,0), B=(1,0), C=(0,1) and an arbitrary transversal (parameters s,t, Menelaus): [A''B''C'']/[ABC] simplifies to the constant 6, so the missing area relation is determined.

## 6 — 399.2
OLD:
```
<li>In triangle \(ABC\), altitudes \(AH,BH\) have lengths 6 cm, 3 cm, and
\[
\angle CAH=3\angle BAH.
\]
Find its area.</li>
```
NEW:
```
<li>In triangle \(ABC\), the altitude \(AH\) has length 6 cm, \(BH=3\) cm, and
\[
\angle CAH=3\angle BAH.
\]
Find its area.</li>
```
Evidence: H is the foot of the altitude from A, so BH is a segment of BC, not an altitude; tan BAH=1/2, tan CAH=11/2, area 108 cm².

## 6 — 399.5 restored + broken HTML
OLD:
```
</ol></section></article>
<p>b) \(H\) is midpoint of \(BK\).</p>
```
NEW:
```
<li>In right triangle \(ABC\) at \(A\), \(AB\lt AC\), let \(H\) be the projection of \(A\) onto \(BC\), and \(M\) the reflection of \(H\) across \(AB\). Line \(MC\) meets the circumcircle of \(ABH\) at \(P\ne M\), and line \(HP\) meets the circumcircle of \(APC\) at \(N\ne P\). Let \(E\ne A\) and \(K\ne C\) be the second intersections of \(AB\) and \(BC\), respectively, with the circumcircle of \(APC\). Prove:
<p>a) \(EN\parallel BC\).</p>
<p>b) \(H\) is midpoint of \(BK\).</p></li>
```
Evidence: source mym-2010.txt: issue 399, "Let ABC be a right triangle with right angle at A and AB<AC …"; both claims verified numerically. The post kept only part b) and closed list, section and article in the middle of the issue.

## 6 — 399.6
OLD:
```
<li>Find the integer part of
\[
A=\sqrt2+\sqrt[3]{\frac32}
+\sqrt[4]{\frac43}+\cdots+
2010\sqrt{\frac{2010}{2009}}.
\]
<p><em>The last radical is inconsistent in the original source.</em></p></li>
```
NEW:
```
<li>Find the integer part of
\[
A=\sqrt2+\sqrt[3]{\frac32}
+\sqrt[4]{\frac43}+\cdots+
\sqrt[2010]{\frac{2010}{2009}}.
\]</li>
```
Evidence: general term is the (k+1)-th root of (k+1)/k; the last one is the 2010th root of 2010/2009. Computed sum 2009.87.

## 6 — 399.8
OLD:
```
<li>In triangle \(ABC\), for a point \(M\) not on its sides, prove the following powers of points are equal if and only if \(M\) is the centroid:
\[
P_{A/(MCB)}=P_{B/(MCA)}=P_{A/(MAB)}.
\]
<p><em>The last power notation repeats \(A\) in the source.</em></p></li>
```
NEW:
```
<li>In triangle \(ABC\), let \(M\) be a point not on its side lines and not on its circumcircle. Denote by \(P_{T/(XYZ)}\) the power of point \(T\) with respect to the circle through \(X,Y,Z\). Prove that
\[
P_{A/(MBC)}=P_{B/(MCA)}=P_{C/(MAB)}
\]
if and only if \(M\) is the centroid of triangle \(ABC\).</li>
```
Evidence: A lies on circle (MAB), so the printed last power is 0; the cyclic pattern gives C. Numerically (5 random triangles, 300 starts each) the solutions are the centroid and all points of the circumcircle (there all three circles coincide and all powers are 0), hence the added exclusion. Definition of P_{T/(XYZ)} from the source.

## 6 — 399.9
OLD:
```
<li>A circle cuts sides \(BC,CA,AB\) of triangle \(ABC\) at pairs \((M,N),(P,Q),(S,T)\). Let
\[
K=SN\cap QM,\quad
H=QM\cap TP,\quad
L=TP\cap SN.
\]
Prove \(AK,BH,CL\) concur.</li>
```
NEW:
```
<li>A circle cuts sides \(BC,CA,AB\) of triangle \(ABC\) at pairs \((M,N),(P,Q),(S,T)\), respectively, where \(M\) lies between \(B,N\), \(P\) between \(C,Q\), and \(S\) between \(A,T\). Let
\[
K=SN\cap QM,\quad
H=QM\cap TP,\quad
L=TP\cap SN.
\]
Prove \(AK,BH,CL\) concur.</li>
```
Evidence: source mym-2010.txt: "where M lies between B and N; P lies between C and Q, and S lies between A and T"; concurrency verified numerically.

## 6 — 399.10
OLD:
```
<li>Sequence \((a_n)\) is given by
\[
a_0=10,\qquad
(6-a_n)(16+a_{n-1})=96,
\]
with indexing as in the source. Find
\[
S=\frac1{a_0}+\frac1{a_1}+\cdots+\frac1{a_{2010}}.
\]</li>
```
NEW:
```
<li>Sequence \((a_n)\) is given by
\[
a_0=10,\qquad
(6-a_n)(16+a_{n-1})=96\quad(n\geq1).
\]
Find
\[
S=\frac1{a_0}+\frac1{a_1}+\cdots+\frac1{a_{2010}}.
\]</li>
```
Evidence: a_0 is given and a_{n−1} appears, so n≥1; the relation becomes 1/a_n=1/6+(8/3)/a_{n−1}.

## 6 — issue 400 missing closing tags
OLD:
```
<section id="i400">
```
NEW:
```
</ol>
</section>

<section id="i400">
```
Evidence: tag balance: the list and section of issue 399 were not closed here

## 6 — 400.1
OLD:
```
<li>Given
\[
A=\frac14\cdot\frac36\cdot\frac58
\cdots\frac{995}{998}\cdot\frac{997}{1000}
\]
and
\[
B=\frac25\cdot\frac47\cdot\frac69
\cdots\frac{996}{999}\cdot\frac{998}{1001},
\]
<p>a) Compare \(A,B\).</p>
<p>b) Prove \(A&lt;1\).</p></li>
```
NEW:
```
<li>Given
\[
A=\frac14\cdot\frac36\cdot\frac58
\cdots\frac{995}{998}\cdot\frac{997}{1000}
\]
and
\[
B=\frac25\cdot\frac47\cdot\frac69
\cdots\frac{996}{999}\cdot\frac{998}{1001},
\]
<p>a) Compare \(A,B\).</p>
<p>b) Prove \(A&lt;\dfrac1{12900}\).</p></li>
```
Evidence: source mym-2010.txt: "b) Prove that A<1/12900"; computed A=1/19801.8.

## 6 — 400.11
OLD:
```
<li>In triangle \(ABC\), let \(M\) midpoint of arc \(BC\) of its circumcircle. Let \(I,J,K\) be projections of \(M\) onto \(AB,BC,CA\). Let \(X=BK\cap AJ\), \(L=CX\cap IJ\). The perpendicular to \(MK\) through \(J\) meets \(AL\) at \(T\). Prove
\[
CT\perp IM.
\]
<p><em>The source prints “1J” in the construction of \(L\).</em></p></li>
```
NEW:
```
<li>In triangle \(ABC\), let \(M\) midpoint of arc \(BC\) of its circumcircle. Let \(I,J,K\) be projections of \(M\) onto \(AB,BC,CA\). Let \(X=BK\cap AJ\), \(L=CX\cap IJ\). The perpendicular to \(MK\) through \(J\) meets \(AL\) at \(T\). Prove
\[
CT\perp IM.
\]</li>
```
Evidence: L=CX∩IJ verified numerically: CT⊥IM.

## 6 — 401.6
OLD:
```
<li>In square \(ABCD\), side \(4a\), let \(M,N\) belong to spheres (circles in the plane) \(S(D;a)\), \(S(C;2a)\). Minimize
\[
MA+2NB+4MN.
\]</li>
```
NEW:
```
<li>In square \(ABCD\), side \(4a\), let \(M,N\) be points on the spheres \(S(D;a)\), \(S(C;2a)\), respectively. Minimize
\[
MA+2NB+4MN.
\]</li>
```
Evidence: source mym-2010.txt: "M, N are points on the spheres S(D;a), S(C;2a)".

## 6 — 401.7
OLD:
```
<li>In acute scalene-at-\(A\) triangle \(ABC\), choose interior \(P\) with \(\angle PBA=\angle PCA\). Let \(PM\perp AB,PN\perp AC\), and \(O\) midpoint of \(BC\). Bisectors of \(\angle BAC,\angle MON\) meet at \(R\). Prove circles \(BMR,CNR\) meet again at a point of \(BC\).</li>
```
NEW:
```
<li>In acute triangle \(ABC\) with \(AB\ne AC\), choose interior \(P\) with \(\angle PBA=\angle PCA\). Let \(PM\perp AB,PN\perp AC\), and \(O\) midpoint of \(BC\). Bisectors of \(\angle BAC,\angle MON\) meet at \(R\). Prove circles \(BMR,CNR\) meet again at a point of \(BC\).</li>
```
Evidence: source mym-2010.txt: "acute triangle with AB≠AC"; statement verified numerically.

## 6 — 402.5 (remove)
OLD:
```
<li>Solve
\[
\frac{8x(1-x^2)}{(1+x^2)^2}
-\frac{2\sqrt2\,x(x+3)}{1+x^2}
=5-\sqrt2.
\]</li>
```
NEW:
```

```
Evidence: no real solution: the left side minus the right side has maximum −0.2067 (at x≈−1.478, grid on [−50,50]; limit −2√2−5+√2 at infinity). The equation is damaged in the source as well; no original found.

## 6 — missing </article>
OLD:
```
Issues 391–402</a>.</p>
```
NEW:
```
Issues 391–402</a>.</p>
</article>
```
Evidence: tag balance

## 7 — count (alt)
OLD:
```
συλλογή 137 προβλημάτων
```
NEW:
```
συλλογή 136 προβλημάτων
```
Evidence: li count by script after edits

## 7 — count (intro)
OLD:
```
<strong>137 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>136 μαθηματικών προβλημάτων</strong>
```
Evidence: li count by script after edits

## 7 — 346.11
OLD:
```
<li>Incircle \((I)\) of \(A_1A_2A_3\), radius \(r\), touches the opposite sides at \(M_1,M_2,M_3\). Circles \((I_i)\) touch two specified triangle sides and externally touch \((I)\). Let \(K_i\) be their specified tangency points and \(A_iI_1=a_i\), \(A_iK_i=b_i\). Prove
\[
\frac1r\sum_{i=1}^3(a_i+b_i)\geq2+\sqrt3.
\]
When does equality occur?</li>
```
NEW:
```
<li>Incircle \((I)\) of \(A_1A_2A_3\), radius \(r\), is given. For \(i=1,2,3\), circle \((I_i)\), with center \(I_i\), touches the two sides through \(A_i\) and externally touches \((I)\). Let \(K_1,K_2,K_3\) be the tangency points of \((I_1)\) with \(A_1A_2\), of \((I_2)\) with \(A_2A_3\), and of \((I_3)\) with \(A_3A_1\). Put \(A_iI_i=a_i\), \(A_iK_i=b_i\). Prove
\[
\frac1r\sum_{i=1}^3(a_i+b_i)\geq2+\sqrt3.
\]
When does equality occur?</li>
```
Evidence: source mym-2006.txt: K_1,K_2,K_3 defined as in NEW; a_i = A_iI_i (the source's "A_iI_1" is an index slip). 400000 random triangles: inequality holds, minimum 0 at the equilateral triangle.

## 7 — 347.6
OLD:
```
<li>In quadrilateral \(ABCD\), choose \(M,P\) on the specified sides satisfying
\[
\frac{AM}{AB}=\frac{CP}{CD}.
\]
Find the locus of midpoint \(I\) of \(MP\) as \(M,P\) vary.
<p><em>Note: The source inconsistently places \(P\) on \(AC\) while using \(CD\).</em></p></li>
```
NEW:
```
<li>In quadrilateral \(ABCD\), points \(M\in AB\) and \(P\in CD\) vary so that
\[
\frac{AM}{AB}=\frac{CP}{CD}.
\]
Find the locus of midpoint \(I\) of \(MP\) as \(M,P\) vary.</li>
```
Evidence: the ratio CP/CD requires P on side CD; with t=AM/AB=CP/CD the midpoint of MP moves linearly from the midpoint of AC to the midpoint of BD, a well-posed locus.

## 7 — 347.7
OLD:
```
<li>Let \(ABC\) have \(\angle BAC=135^\circ\), altitudes \(AM,BN\), with \(M\in BC,N\in CA\). Let \(P=MN\cap\) perpendicular bisector of \(AC\). Let \(D,E\) be midpoints of \(NP,BC\). Prove \(ABC\) is a right isosceles triangle.
<p><em>Note: The stated conclusion needs checking against the source.</em></p></li>
```
NEW:
```
<li>Let \(ABC\) have \(\angle BAC=135^\circ\), altitudes \(AM,BN\), with \(M\in BC,N\in CA\). Let \(P=MN\cap\) perpendicular bisector of \(AC\). Let \(D,E\) be midpoints of \(NP,BC\). Prove \(ADE\) is a right isosceles triangle.</li>
```
Evidence: ABC has an angle of 135°, so it cannot be right. Computation for random AB:AC gives angles of ADE = 45°, 90° (at D), 45° every time; D and E are otherwise unused.

## 7 — 347.8
OLD:
```
<li>Given 167 sets \(A_1,\ldots,A_{167}\) with
\[
\sum_{i=1}^{167}|A_i|=2004
\]
and
\[
|A_j|=|A_i\setminus(A_i\cap A_j)|
\quad(i\ne j),
\]
calculate
\[
\left|\bigcup_{i=1}^{67}A_i\right|.
\]
<p><em>Note: The set relation is damaged in the original transcription.</em></p></li>
```
NEW:
```
<li>Given 167 sets \(A_1,\ldots,A_{167}\) with
\[
\sum_{i=1}^{167}|A_i|=2004
\]
and
\[
|A_j|=|A_i|\cdot|A_i\cap A_j|
\quad(i\ne j),
\]
calculate
\[
\left|\bigcup_{i=1}^{67}A_i\right|.
\]</li>
```
Evidence: source LaTeX "|A_{i} \| A_{i} ∩ A_{j}|" is the product |A_i||A_i∩A_j|; by symmetry |A_i∩A_j|=1 and all |A_i|=2004/167=12, consistent; since 167>12²−12+1 there is a common element and the union of 67 sets has 67·11+1=738 elements.

## 7 — 348.2
OLD:
```
<li>In right triangle \(ABC\) at \(A\), choose \(E\in AC\) with
\[
\angle EBC=2\angle ABE.
\]
Choose \(M\in BE\) with \(EM=BC\). Compare \(\angle MBC\) and \(\angle BMC\).</li>
```
NEW:
```
<li>In right triangle \(ABC\) at \(A\), choose \(E\in AC\) with
\[
\angle EBC=2\angle ABE.
\]
On the extension of \(BE\) beyond \(E\), choose \(M\) with \(EM=BC\). Compare \(\angle MBC\) and \(\angle BMC\).</li>
```
Evidence: E lies between A and C, so BE<BC and no M on segment BE has EM=BC. With M beyond E the two angles are equal in every test (both 2∠ABE); beyond B there is no fixed relation.

## 7 — 348.7 restored + broken HTML
OLD:
```
</ol></section></article>
<p>b) If \(AI=d\), prove
\[
IB\cdot IC=|a^2-d^2|.
\]</p>
```
NEW:
```
<li>Let \(ABC\) be a triangle with \(AB=AC=a\). A circle with center \(A\) and radius \(R\lt a\) is drawn. From \(B\) and \(C\) draw tangents \(BM,CN\) to this circle, with tangency points \(M,N\), so that they are not symmetric with respect to the altitude \(AH\) of triangle \(ABC\). Let \(I\) be the intersection of \(BM\) and \(CN\).
<p>a) Find the locus of \(I\) as \(R\) varies.</p>
<p>b) If \(AI=d\), prove
\[
IB\cdot IC=|a^2-d^2|.
\]</p></li>
```
Evidence: source mym-2006.txt: issue 348, "Let ABC be a triangle with AB=AC=a. Construct a circle with center A, with radius R (R<a) …"; b) verified numerically. The post kept only part b) and closed list, section and article there.

## 7 — 348.12 (remove)
OLD:
```
<li>Tetrahedron \(ABCD\) has insphere center \(I\), radius \(r\). Let \(r_A,r_B,r_C,r_D\) be the inradii of \(IBCD,IACD,IABD,IABC\). Prove
\[
\frac1{r_A}+\frac1{r_B}+\frac1{r_C}+\frac1{r_D}
\leq\frac{4+\sqrt6}{r}.
\]</li>
```
NEW:
```

```
Evidence: false already for the regular tetrahedron: r·Σ1/r_A = 4+2√6 = 8.90 > 4+√6 = 6.45, and unbounded for flat tetrahedra; both the direction and the constant would have to change, so no unique repair.

## 7 — issue 349 missing closing tags
OLD:
```
<section id="i349">
```
NEW:
```
</ol>
</section>

<section id="i349">
```
Evidence: tag balance

## 7 — 349.9
OLD:
```
<li>In trihedral angle \(Sxyz\),
\[
\angle xSy=121^\circ,\qquad
\angle xSz=59^\circ.
\]
Choose \(A\in Sx\) with \(OA=a\), and \(B\) on the bisector of \(\angle zSy\), \(SB=a\sqrt3\). Find the angles of \(SAB\).
<p><em>Note: The source uses \(OA\) without defining \(O\).</em></p></li>
```
NEW:
```
<li>In trihedral angle \(Sxyz\),
\[
\angle xSy=121^\circ,\qquad
\angle xSz=59^\circ.
\]
Choose \(A\in Sx\) with \(SA=a\), and \(B\) on the bisector of \(\angle zSy\), \(SB=a\sqrt3\). Find the angles of \(SAB\).</li>
```
Evidence: S is the vertex of the trihedral angle and SB=a√3 is measured from it; with SA=a, cos121°+cos59°=0 gives ∠ASB=90° and angles 90°, 60°, 30°.

## 7 — 351.10 (remove)
OLD:
```
<li>Let continuous \(f:[0,1]\to\mathbb R\) satisfy
\[
f(0)=0,\quad f(1)=1,\quad
6f\left(\frac{2x+y}3\right)=5f(x)+f(y)
\]
for \(0\leq y\leq x\leq1\). Find \(f(8/23)\).</li>
```
NEW:
```

```
Evidence: no such function exists: the condition on the points k/9 with f(0)=0, f(1)=1 is an inconsistent linear system (sympy: no solution; same for grids 12, 18, 23, 27, 69). No original found.

## 7 — 352.11
OLD:
```
<li>In triangle \(ABC\), choose \(A_1\in BC\) such that incircles of \(ABA_1,ACA_1\) have equal radius \(r_A\). Define \(r_B,r_C\) analogously. With semiperimeter \(p\) and altitudes \(h_a,h_b,h_c\), prove
\[
2(r_A+r_B+r_C)+p\leq h_a+h_b+h_c.
\]</li>
```
NEW:
```
<li>In triangle \(ABC\), choose \(A_1\in BC\) such that incircles of \(ABA_1,ACA_1\) have equal radius \(r_A\). Define \(r_B,r_C\) analogously. With semiperimeter \(p\) and altitudes \(h_a,h_b,h_c\), prove
\[
2(r_A+r_B+r_C)+p\geq h_a+h_b+h_c.
\]</li>
```
Evidence: 2r_A=h_a(1−√((p−a)/p)); random triangles violate ≤ (degenerate: altitudes→0, p does not). ≥ is true: h_a≤√(p(p−a)) gives Σh_a√((p−a)/p) ≤ Σ(p−a)=p, equality for equilateral.

## 7 — 354.5
OLD:
```
<li>In square \(ABCD\) of side \(a\), choose \(M\in AD\) with \(AM=3MD\). Ray \(BI\) meets \(CD\) at \(I\), with \(\angle ABM=\angle MBI\). Bisector of \(\angle CBI\) meets \(CD\) at \(N\). Calculate area \(BMN\).</li>
```
NEW:
```
<li>In square \(ABCD\) of side \(a\), choose \(M\in AD\) with \(AM=3MD\). A ray from \(B\) meets \(CD\) at \(I\), with \(\angle ABM=\angle MBI\). Bisector of \(\angle CBI\) meets \(CD\) at \(N\). Calculate area \(BMN\).</li>
```
Evidence: source mym-2006.txt: "Draw the ray Bx cutting the side CD at I such that …".

## 7 — 354.10
OLD:
```
<li>In triangle \(ABC\) with sides \(a,b,c\), inradius \(r\), incenter \(I\), let \(A_1,B_1,C_1\) be incircle tangency points and \(A_2,B_2,C_2\) intersections of rays \(IA,IB,IC\) with incircle. Let \(a_i,b_i,c_i\) denote sides of the corresponding triangles as in the source. Prove
\[
\frac{a_2^3b_2^3c_2^3}{a_1^2b_1^2c_1^2}
\geq\frac{216r^6}{abc}.
\]
Find equality cases.</li>
```
NEW:
```
<li>In triangle \(ABC\) with sides \(a,b,c\), inradius \(r\), incenter \(I\), let \(A_1,B_1,C_1\) be incircle tangency points and \(A_2,B_2,C_2\) intersections of rays \(IA,IB,IC\) with incircle. Put \(B_iC_i=a_i\), \(C_iA_i=b_i\), \(A_iB_i=c_i\) for \(i=1,2\). Prove
\[
\frac{a_2^3b_2^3c_2^3}{a_1^2b_1^2c_1^2}
\geq\frac{216r^6}{abc}.
\]
Find equality cases.</li>
```
Evidence: source mym-2006.txt: "Let B_iC_i=a_1, C_1A_i=b_i, A_iB_i=c_i (i=1,2)" (index slips obvious); inequality verified on 400000 random triangles, equality for equilateral.

## 7 — missing </article>
OLD:
```
Issues 343–354</a>.&nbsp;</p>
```
NEW:
```
Issues 343–354</a>.&nbsp;</p>
</article>
```
Evidence: tag balance

## 8 — unused CSS
OLD:
```
#mym463-474 .source-note{font-size:14px;color:#795548}

```
NEW:
```

```
Evidence: class no longer used

## 8 — count (alt)
OLD:
```
συλλογή 138 προβλημάτων
```
NEW:
```
συλλογή 135 προβλημάτων
```
Evidence: li count by script after edits

## 8 — count (intro)
OLD:
```
<strong>138 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>135 μαθηματικών προβλημάτων</strong>
```
Evidence: li count by script after edits

## 8 — 463.2
OLD:
```
<li>Let \(ABC\) be a triangle with fixed side \(BC\), while \(A\) varies such that the triangle is not isosceles at \(A\). Draw the internal angle bisector \(AD\). On ray \(CA\), choose \(E\) such that \(CE=AB\). Let \(I\) be the midpoint of \(AE\). Prove that the line described in the original statement passes through a fixed point.
<p class="source-note">The source does not specify which line is meant in the conclusion.</p></li>
```
NEW:
```
<li>Let \(ABC\) be a triangle with fixed side \(BC\), while \(A\) varies such that the triangle is not isosceles at \(A\). Draw the internal angle bisector \(AD\). On ray \(CA\), choose \(E\) such that \(CE=AB\). Let \(I\) be the midpoint of \(AE\). Prove that the line through \(I\) parallel to \(AD\) passes through a fixed point.</li>
```
Evidence: CI=(AB+AC)/2, so the line through I parallel to AD always passes through the midpoint of BC (verified numerically); AD and I are defined for no other purpose.

## 8 — 463.11
OLD:
```
<li>For natural \(m,n&gt;2\), prove
\[
\frac{m^{2^n-1}-1}{m-1}
\]
has a divisor of the form \(m^a+1\), with \(a\) natural.</li>
```
NEW:
```
<li>For natural \(m,n&gt;2\), prove
\[
\frac{m^{2^{n-1}}-1}{m-1}
\]
has a divisor of the form \(m^a+1\), with \(a\) natural.</li>
```
Evidence: printed form false: for m=3..7, n=3..5 no divisor m^a+1 exists (m^{odd}≡1 excludes m^a≡−1). With the same symbols as 2^{n−1} it is true: (m^{2^{n−1}}−1)/(m−1)=(m+1)(m²+1)…(m^{2^{n−2}}+1).

## 8 — 464.7 (remove)
OLD:
```
<li>In acute triangle \(ABC\) with circumcenter \(O\), choose \(P\) on its circumcircle, distinct from \(B,C\). The bisectors of \(\angle CPA,\angle APB\) meet \(CA,AB\) at \(E,F\). Let \(I,L,K\) be the incenters of \(PEF,PCA,PAB\), respectively. Prove \(I,K,L\) are collinear.</li>
```
NEW:
```

```
Evidence: false: in random acute triangles, for P on each of the three arcs, the incenters are not collinear (normalised cross products 0.02–0.67); no unique repair.

## 8 — 465.3 (remove)
OLD:
```
<li>Solve
\[
\frac1{\sqrt{x+1}}+
\frac1{\sqrt{2x+1}}+
\frac1{\sqrt{1-2x}}
=\frac{4\sqrt{10}}5.
\]</li>
```
NEW:
```

```
Evidence: no solution: on −1/2<x<1/2, 1/√(1+2x)+1/√(1−2x) ≥ 2 and 1/√(x+1) > √(2/3)=0.816, so LHS > 2.81 > 4√10/5=2.53. Damaged in the source; no original found.

## 8 — 466.3
OLD:
```
<li>In acute triangle \(ABC\) with altitude \(AH\), choose \(E\in AB,F\in AC\) such that \(HE\perp AB\), \(HF\perp AC\). Let \(K=HE\cap BF\), \(G=HF\cap CE\). Choose \(M\in HB,N\in HC\) such that \(EMHK,FNHK\) are cyclic quadrilaterals. Prove
\[
KN=GM.
\]</li>
```
NEW:
```
<li>In acute triangle \(ABC\) with altitude \(AH\), choose \(E\in AB,F\in AC\) such that \(HE\perp AB\), \(HF\perp AC\). Let \(K=HE\cap BF\), \(G=HF\cap CE\). Choose \(M\in HB,N\in HC\) such that \(EMHG,FNHK\) are cyclic quadrilaterals. Prove
\[
KN=GM.
\]</li>
```
Evidence: K lies on line HE, so E,H,K are collinear and EMHK cannot be cyclic; the symmetric counterpart of FNHK is EMHG. With it KN=GM holds in all numerical tests.

## 8 — 466.8
OLD:
```
<li>For real \(a_1,\ldots,a_n\), \(n\geq3\), find
\[
\max\min\left\{
\frac{a_1+a_2}{1+a_3^2},
\frac{a_2+a_3}{1+a_3^2},
\ldots,
\frac{a_{n-1}+a_n}{1+a_1^2},
\frac{a_n+a_1}{1+a_2^2}
\right\}.
\]
<p class="source-note">The indexing of denominators is inconsistent in the original.</p></li>
```
NEW:
```
<li>For real \(a_1,\ldots,a_n\), \(n\geq3\), find
\[
\max\min\left\{
\frac{a_1+a_2}{1+a_3^2},
\ldots,
\frac{a_{n-2}+a_{n-1}}{1+a_n^2},
\frac{a_{n-1}+a_n}{1+a_1^2},
\frac{a_n+a_1}{1+a_2^2}
\right\}.
\]</li>
```
Evidence: source mym-2016.txt: the terms (a_{n−2}+a_{n−1})/(1+a_n²), (a_{n−1}+a_n)/(1+a_1²), (a_n+a_1)/(1+a_2²) fix the pattern (a_i+a_{i+1})/(1+a_{i+2}²); the misprinted second term is covered by the dots.

## 8 — 466.11
OLD:
```
<li>In acute scalene triangle \(ABC\) inscribed in \((O)\), let \(P\) be an interior point with \(AP\perp BC\). Choose \(E,F\) as described in the source. The circumcircle of \(AEF\) meets \((O)\) again at \(G\). Prove \(GP,BE,CF\) concur.
<p class="source-note">The original does not define \(E,F\).</p></li>
```
NEW:
```
<li>In acute scalene triangle \(ABC\) inscribed in \((O)\), let \(P\) be an interior point with \(AP\perp BC\). Let \(E,F\) be the projections of \(P\) onto \(AC,AB\), respectively. The circumcircle of \(AEF\) meets \((O)\) again at \(G\). Prove \(GP,BE,CF\) concur.</li>
```
Evidence: source text is cut ("Let E and F respectively be the circumcircle of…"). With E,F the feet of the perpendiculars from P, GP, BE, CF concur in all numerical tests; taking E,F on BP,CP would make the claim trivial.

## 8 — 467.3
OLD:
```
<li>Let distinct nonzero rational \(a,b,c\) satisfy
\[
\left(\frac a{b-c}\right)^2+
\left(\frac b{c-a}\right)^2+
\left(\frac c{a-b}\right)^2\leq2.
\]
Prove
\[
\sqrt{
\left(\frac{b-c}a\right)^2+
\left(\frac{c-a}b\right)^2+
\left(\frac{c-a}b\right)^2
}
\]
is rational.
<p class="source-note">The last two terms are identical in the original transcription.</p></li>
```
NEW:
```
<li>Let distinct nonzero rational \(a,b,c\) satisfy
\[
\left(\frac a{b-c}\right)^2+
\left(\frac b{c-a}\right)^2+
\left(\frac c{a-b}\right)^2\leq2.
\]
Prove
\[
\sqrt{
\left(\frac{b-c}a\right)^2+
\left(\frac{c-a}b\right)^2+
\left(\frac{a-b}c\right)^2
}
\]
is rational.</li>
```
Evidence: the terms are the reciprocals of those in the hypothesis, so the third is (a−b)/c. Then u=a/(b−c), v=b/(c−a), w=c/(a−b) satisfy uv+vw+wu=−1, the hypothesis forces u+v+w=0, and Σ1/u²=(Σ1/u)² is a rational square.

## 8 — 468.10
OLD:
```
<li>A \(2^n\times2^n\) square board is tiled by dominoes and L-shaped trominoes, leaving exactly one unit square uncovered. Prove any choice of uncovered square admits a tiling with at most \(n\) trominoes.
<p class="source-note">The original description of tile shapes is corrupted.</p></li>
```
NEW:
```
<li>A \(2^n\times2^n\) square board is tiled by \(1\times3\) rectangular tiles and L-shaped tiles of three unit squares, leaving exactly one unit square uncovered. Prove any choice of uncovered square admits a tiling with at most \(n\) L-shaped tiles.</li>
```
Evidence: source mym-2016.txt: "domino shaped tiles or set square shaped tiles which are both 3 unit squares", i.e. 1×3 and L-shaped. Exhaustive search over all uncovered squares: minimum number of L-tiles at most 1, 2, 2 for n=1,2,3.

## 8 — 468.12 (remove)
OLD:
```
<li>Quadrilateral \(ABCD\) circumscribes a circle centered at \(I\). Rays \(AB,CD\) meet at \(E\), and rays \(DA,CB\) at \(F\). Let \(I_1,I_2\) be the incenters of triangles \(EFB,EFD\). Prove
\[
\angle I_1IB=\angle I_2ID.
\]</li>
```
NEW:
```

```
Evidence: impossible/trivial as printed: for a convex ABCD the rays AB and CD never meet (0 cases in 20000 samples); and I, B, I_1 (likewise I, D, I_2) are always collinear on the bisectors at B and D, so the angles are degenerate. Several different corrections are possible.

## 8 — 469.10
OLD:
```
<li>Find the greatest \(n\) for which distinct positive \(x_1,\ldots,x_n\) exist satisfying for all \(i\ne j\),
\[
\frac{x_i}{x_j}+\frac{x_j}{x_i}
+8(\sqrt3-2)
\geq(7-4\sqrt3)
\left(\frac1{x_ix_i}+x_ix_j\right).
\]
<p class="source-note">The source prints \(x_ix_i\), rather than \(x_ix_j\), in the first denominator.</p></li>
```
NEW:
```
<li>Find the greatest \(n\) for which distinct positive \(x_1,\ldots,x_n\) exist satisfying for all \(i\ne j\),
\[
\frac{x_i}{x_j}+\frac{x_j}{x_i}
+8(\sqrt3-2)
\geq(7-4\sqrt3)
\left(\frac1{x_ix_j}+x_ix_j\right).
\]</li>
```
Evidence: only x_ix_j is symmetric in i,j; then the condition is exactly ((x_i−x_j)/(1+x_ix_j))² ≥ (2−√3)² = tan²15°.

## 8 — 471.8
OLD:
```
<li>For acute triangle \(ABC\), prove the inequality transcribed as
\[
\sqrt[3]{\cot A+\cot B}
\geq\frac{16}{3}\cot A\cot B\cot C.
\]</li>
```
NEW:
```
<li>For acute triangle \(ABC\), prove
\[
\sqrt[3]{\cot A+\cot B}
\geq\frac{16}{3}\cot A\cot B\cot C.
\]</li>
```
Evidence: inequality verified on random acute triangles (min 1.3e-6), equality at cot A=cot B=1/2.

## 8 — 471.9
OLD:
```
<li>For \(a,b,c&gt;0\) satisfying \(a+b+c=abc\), prove
\[
\begin{aligned}
&amp;\sqrt{(1+a^2)(1+b^2)}
+\sqrt{(1+b^2)(1+c^2)}\\
&amp;+\sqrt{(1+c^2)(1+c^2)}\\
&amp;\geq\sqrt{(1+a^2)(1+b^2)(1+c^2)}+4.
\end{aligned}
\]
<p class="source-note">The third radical repeats \(c\) in the original.</p></li>
```
NEW:
```
<li>For \(a,b,c&gt;0\) satisfying \(a+b+c=abc\), prove
\[
\begin{aligned}
&amp;\sqrt{(1+a^2)(1+b^2)}
+\sqrt{(1+b^2)(1+c^2)}\\
&amp;+\sqrt{(1+c^2)(1+a^2)}\\
&amp;\geq\sqrt{(1+a^2)(1+b^2)(1+c^2)}+4.
\end{aligned}
\]</li>
```
Evidence: cyclic pattern; with a+b+c=abc verified on 400000 random triples, equality at a=b=c=√3 (12=8+4).

## 8 — 472 broken HTML
OLD:
```
</ol></section></article>

<li>Twenty stones
```
NEW:
```
<li>Twenty stones
```
Evidence: list, section and article were closed in the middle of issue 472

## 8 — issue 473 missing closing tags
OLD:
```
<section id="i473">
```
NEW:
```
</ol>
</section>

<section id="i473">
```
Evidence: tag balance

## 8 — 473.2
OLD:
```
<li>Find natural \(n\) satisfying
\[
n^6+8n^3+19n^2-33n-90=0.
\]</li>
```
NEW:
```
<li>Find natural \(n\) satisfying
\[
n^4+8n^3+19n^2-33n-90=0.
\]</li>
```
Evidence: n⁶+8n³+19n²−33n−90 has no natural root (−95 at 1, 48 at 2, increasing). Among all exponents 1–12 in the first term only 4 gives a natural root: n⁴+8n³+19n²−33n−90=(n−2)(n³+10n²+39n+45), consecutive degrees, n=2.

## 8 — missing </article>
OLD:
```
Issues 463–474</a>.&nbsp;</p>
```
NEW:
```
Issues 463–474</a>.&nbsp;</p>
</article>
```
Evidence: tag balance

## TITLE 6: 🏆 Mathematics and Youth – 136 Μαθηματικά Προβλήματα (Issues 391–402)

## TITLE 7: 🏆 Mathematics and Youth – 136 Μαθηματικά Προβλήματα (Issues 343–354)

## TITLE 8: 🏆 Mathematics and Youth – 135 Μαθηματικά Προβλήματα (Issues 463–474)

## UNVERIFIED
- Web searches (Vietnamese keywords) for the magazine originals of 351.10, 393.11, 402.5, 465.3 and 473.2 found nothing; the other repairs rest on the molympiad.net page and computation only.
- Not tested numerically, only compared with the source: 344.11, 345.11, 346.8, 395.10, 395.11, 398.9, 470.11, 471.10, 472.10, 473.10, 474.10 and the "find all functions / find the extremum" questions, for which no answer is claimed in the posts.

## NOTES
- Judgement calls. 402.5 (#6) and 465.3 (#8) are equations with no real solution: "no solution" would be a formally valid answer, but they look damaged, so they are removed like the earlier no-solution posts. If the owner prefers to keep them, drop those two edits and raise the counts by one each.
- 473.2 (#8, exponent 6 to 4), 466.11, 463.2 (#8), 398.8 (#6) and 392.3 (#6) are reconstructions justified by computation, not found in a source.
- 393.11 (#6): with "1+n x_n" as printed (also in the source) the limit is +∞; with a minus sign it would be 1. The printed question is valid, so it was left unchanged.
- The image of #8 reads "Mathematics and Youth Magazine Problems 2008", but issues 463–474 are from 2016 (source page mym-2016). The image needs replacing; text edits cannot fix it. The images of #6 (2010) and #7 (2006) are right.
- 400.7 (#6) and 350.10 (#7) are the same problem in two different posts; the source has both. Kept.
- Issues with fewer than 12 problems omit some source problems (e.g. 465, 349); the posts do not claim completeness.
- The three source links return HTTP 200; all contents anchors work.

## DESC
- 6: Συλλογή 136 μαθηματικών προβλημάτων από τα τεύχη 391–402 του περιοδικού Mathematics and Youth, με εκφωνήσεις στα αγγλικά και χωρίς λύσεις.
- 7: Συλλογή 136 προβλημάτων Άλγεβρας, Γεωμετρίας, Θεωρίας Αριθμών και Συνδυαστικής από τα τεύχη 343–354 του Mathematics and Youth, στα αγγλικά.
- 8: Συλλογή 135 προβλημάτων Άλγεβρας, Γεωμετρίας, Ανάλυσης και Συνδυαστικής από τα τεύχη 463–474 του Mathematics and Youth, στα αγγλικά χωρίς λύσεις.
