## 9 — count
OLD:
```
Μια συλλογή <strong>130 μαθηματικών προβλημάτων</strong>
```
NEW:
```
Μια συλλογή <strong>129 μαθηματικών προβλημάτων</strong>
```
Evidence: 130 <li> before, one removed (358.9) -> 129 by script.

## 9 — 355.4
OLD:
```
\frac{c^4}{2c+a}\geq1.
```
NEW:
```
\frac{c^4a}{2c+a}\geq1.
```
Evidence: cyclic pattern a^4b/(2a+b), b^4c/(2b+c) forces c^4a/(2c+a). Numerically the printed form is false: (a,b,c)=(1.0479,0.97,0.9855), ab+bc+ca=3abc gives LHS-1=-0.0079; the corrected form holds in 40000 random tests, equality at a=b=c=1.

## 9 — 355.5
OLD:
```
Let \(TH,TK\) meet their respective circles again at \(E,F\), and
```
NEW:
```
Let \(TH\) meet \((O_1)\) again at \(E\), let \(TK\) meet \((O_2)\) again at \(F\), and
```
Evidence: source mym-2007: "The line TH cuts (O_1) again at E, the line TK cuts (O_2) again at F". Concurrence verified numerically (40 random cases, error 2e-12).

## 9 — 355.9
OLD:
```
\(N=DE\cap BE\)
```
NEW:
```
\(N=DF\cap BE\)
```
Evidence: DE∩BE is just E, and then the claim is false (numerically, 40 random acute triangles). With N=DF∩BE it holds to 2e-15 in all 40 (symmetric to M=DE∩CF).

## 9 — 356.5
OLD:
```
Let \(D,E,F\) be the excenters of \(AB'C'\), \(BC'A'\), \(CA'B'\) opposite the vertices indicated in the original.
```
NEW:
```
Let \(D\) be the excenter of \(AB'C'\) opposite \(A\), \(E\) the excenter of \(BC'A'\) opposite \(A'\), and \(F\) the excenter of \(CA'B'\) opposite \(A'\).
```
Evidence: source mym-2007: "escribed circles of the triangles AB'C', BC'A', CA'B' opposite A, A', A' respectively". Verified numerically in 40 random triangles, acute and obtuse: circumcenter(DEF)=orthocenter(MNP), error 1e-14 (the choice A,B,C is false).

## 9 — 356.8
OLD:
```


<p><em>Note: The sign in the defining equation differs from the recurrence in the original source.</em></p>
```
NEW:
```

```
Evidence: the note is wrong: a fixed point of u=sin²(u+11)-2007 satisfies exactly sin²(x+11)-x=2007. No discrepancy.

## 9 — 357.2
OLD:
```
Project \(A\) onto \(BI\) at \(E\), then onto \(CE\) at \(F\).
```
NEW:
```
Let \(E\) and \(F\) be the projections of \(A\) onto \(BI\) and \(CI\), respectively.
```
Evidence: the printed "CE" makes the claim false (numerically). With CI: A,E,I,F lie on the circle of diameter AI and angle EIF gives sin 45°, so EF=AI/√2, i.e. 2EF²=AI²; checked numerically (error 1e-15, 40 cases).

## 9 — 358.9 (removed)
OLD:
```
<li>Let continuous \(f:[0,1]\to\mathbb R\) satisfy
\[
f(0)=0,\quad f(1)=1,
\]
\[
6f\left(\frac{2x+y}{3}\right)=5f(x)+f(y)
\quad(0\leq y\leq x\leq1).
\]
Find \(f(8/23)\).</li>
```
NEW:
```

```
Evidence: no such function exists. The equation on the points k/30 (linear system, exact rational elimination) with f(0)=0, f(1)=1 is inconsistent. By hand: write g_k=f(k/7). (x,y)=(1,4/7): 6g6=5+g4; (6/7,0): 6g4=5g6, so g4=25/31, g6=30/31. (1,1/7): 6g5=5+g1; (6/7,3/7): 6g5=5g6+g3, so g3=g1+5/31; (4/7,1/7): 6g3=5g4+g1, so g1=19/31, g3=24/31, g5=29/31; (3/7,0): 6g2=5g3, g2=20/31. Then (5/7,2/7) requires 6g4=5g5+g2, i.e. 150/31=165/31, a contradiction. No other source of the statement found, so not repairable.

## 9 — 358.11
OLD:
```
\geq9IA_2\cdot IB_2\cdot IC_2.
\]
```
NEW:
```
\geq9IA_2\cdot IB_2\cdot IC_2,
\]
where \(R\) is the circumradius of \(ABC\).
```
Evidence: R was undefined; with R = circumradius the inequality holds in 4000 random acute triangles (min 0.26R³, tending to 0 at the equilateral).

## 9 — 360.3
OLD:
```
<p><em>Note: The final radical is corrupted in the original; the displayed version follows the preceding pattern.</em></p>
```
NEW:
```

```
Evidence: the sum has 2006 terms, k=2..2007, term (k-th root of (k+1)/k): the last is the 2007-th root of 2008/2007. The statement is complete (sum=2006.59).

## 9 — 360.7
OLD:
```
Prove the circumcircle of \(II_1I_2\) coincides with the incircle of \(ABC\).
```
NEW:
```
Prove the circumcircle of \(II_1I_2\) has the same radius as the incircle of \(ABC\).
```
Evidence: the circles cannot coincide: I lies on the first and is the center of the second. Numerically the circumradius of II1I2 equals r (error 2e-16, 40 cases).

## 9 — 360.10
OLD:
```
circles \((OAB),(OCB)\) meet again at \(Y\)
```
NEW:
```
circles \((OAD),(OCB)\) meet again at \(Y\)
```
Evidence: (OAB) and (OCB) meet at O and B, so Y would be B and the claim is false numerically; the only other pair of opposite circles is (OAD),(OCB), for which X,Y,Z,T are concyclic (error 4e-16).

## 9 — 361.11
OLD:
```
Let \(x,y,z\) be the angles associated with edges \(AB,BC,CA\) as defined in the source.
```
NEW:
```
Let \(x,y,z\) be the dihedral angles at the edges \(AB,BC,CA\), respectively.
```
Evidence: source mym-2007: "the angles formed from sides AB, BC and CA". For the dihedral angles cos²x+cos²y+cos²z=1 and the inequality becomes ∏(1+1/cos²)≥64, true with equality at 1/3 each (tested on 40000 random triples).

## 9 — 362.5
OLD:
```
\frac{y}{y^2+2x}+
```
NEW:
```
\frac{y}{y^2+zx}+
```
Evidence: cyclic pattern x²+yz, z²+xy; "2 x" is a misread "z x". With zx the maximum is exactly 1/2 at x=y=z=3 (random search 0.49999); with 2x it is a non-closed 0.5378.

## 9 — 363.9
OLD:
```
let \(O\) be the intersection of the lines indicated in the source, and \(I\) the intersection of bisectors of \(\angle DAB,\angle CBA\). Prove the midpoints of \(AB,CD,OI\) are collinear.
<p><em>Note: The source omits the lines defining \(O\).</em></p>
```
NEW:
```
let \(O\) be the intersection of the diagonals \(AC,BD\), and \(I\) the intersection of bisectors of \(\angle DAB,\angle CBA\). Prove the midpoints of \(AB,CD,OI\) are collinear.
```
Evidence: source garbled ("where AD=BC meets at O"). All three possible intersections tested on 40 random quadrilaterals with AD=BC: AC∩BD gives collinearity (error 4e-16); AD∩BC and AB∩CD do not (error 0.25 and 1). Unique reading.

## 9 — 364.2
OLD:
```
\frac{2^{n+1}}{101^{2'}+1}
\]
with \(0.02\).
<p><em>Note: The final exponent is corrupted in the original source.</em></p>
```
NEW:
```
\frac{2^{n+1}}{101^{2^n}+1}
\]
with \(0.02\).
```
Evidence: source mym-2007: "consisting of n+1 terms", numerators 2^{k+1}, k=0..n, so the last denominator is 101^{2^n}+1; it telescopes: S_n = 2/100 - 2^{n+2}/(101^{2^{n+1}}-1) < 0.02 (checked exactly for n=1..6).

## 9 — 364.8
OLD:
```
satisfying the source relation
\[
AM+BN+CP=MR+NC+PA.
\]
```
NEW:
```
satisfying
\[
AM+BN+CP=MB+NC+PA.
\]
```
Evidence: M lies on AB, N on BC, P on CA: the right side is the sum of the complementary segments, so MR=MB. Inequality tested on 40000 random cases: 1/4 - ratio ≥ 9.5e-6 > 0.

## 9 — 364.8 note
OLD:
```

<p><em>Note: Point \(R\) is undefined.</em></p>
```
NEW:
```

```
Evidence: residue, repaired above.

## 9 — 364.10
OLD:
```
Find the limit requested in the source for
\[
(7+4\sqrt3)^n.
\]
<p><em>Note: The original introduces fractional-part notation but omits its use in the limit.</em></p>
```
NEW:
```
Find
\[
\lim_{n\to\infty}\left\{(7+4\sqrt3)^n\right\}.
\]
```
Evidence: source mym-2007: "write {x}=x-[x]. Find the limit lim (7+4√3)^n": the braces were lost in the LaTeX; the notation is defined only for this limit. (7+4√3)^n+(7-4√3)^n is an integer, so the limit exists (=1).

## 9 — 365.5
OLD:
```
\frac{OP}{PN}=\frac{MQ}{Q}.
```
NEW:
```
\frac{OP}{PN}=\frac{MQ}{QO}.
```
Evidence: Q lies on OM, so the missing letter is O. Numerically O,K,P,Q concyclic with MQ/QO (error 2e-13, 40 cases); with the inverse ratio false.

## 9 — 365.5 note
OLD:
```

<p><em>Note: The final denominator in the original is incomplete.</em></p>
```
NEW:
```

```
Evidence: residue, repaired above.

## 9 — 366.1
OLD:
```
a_n+4n+8,&amp;n\text{ odd},\\
a_n+4n+6,&amp;n\text{ even}.
```
NEW:
```
a_n+4n+6,&amp;n\text{ odd},\\
a_n+4n+8,&amp;n\text{ even}.
```
Evidence: the printed rule gives 3,8,15,22,35,44, contradicting the listed terms; with the cases exchanged one gets exactly 3,8,13,24,31,48.

## 9 — 366.3
OLD:
```
{xyz tu}
```
NEW:
```
{xyztu}
```
Evidence: spacing only.

## 9 — 366.9
OLD:
```
\sum_{i=1}^{20}a_i=2017035.
```
NEW:
```
\sum_{i=1}^{2007}a_i=2017035.
```
Evidence: 2+3+...+2008=2017035 exactly, i.e. the sum of all 2007 distinct integers >1 (this forces the set {2,...,2008}).

## 9 — 366.9 exponent
OLD:
```
a_i^{a_ia_i}
```
NEW:
```
a_i^{a_i^2}
```
Evidence: same expression written normally; the problem is well posed (the sum is 3 mod 4, so the answer is no).

## 9 — 366.11
OLD:
```
&amp;+a_1a_2a_3a_5+a_1a_2a_3a_4\\
```
NEW:
```
&amp;+a_1a_2a_4a_5+a_1a_2a_3a_5+a_1a_2a_3a_4\\
```
Evidence: the fifth product of four variables is missing. With all five products a_i=1/5 gives exact equality 5/625=1/256+3275/(256·3125), and the inequality holds in 40000 random tests.

## 10 — 415.5
OLD:
```
Choose \(H\in AB\), \(K\in BC\), such that
```
NEW:
```
Choose points \(H,K\) on the lines \(AB,BC\), respectively, such that
```
Evidence: source mym-2012: "Points H and K are chosen on lines AB and BC". Statement verified numerically.

## 10 — 415.8
OLD:
```
2\sqrt{1+x}+xy\sqrt{4+y^2}=0.
```
NEW:
```
4\sqrt{1+x}+xy\sqrt{4+y^2}=0.
```
Evidence: with coefficient 2 the only root is y=-0.35040801..., with no closed form; with 4 the second equation is equivalent to y=-2/√x and the system has the exact solution (4,-1): 4√5-4√5=0, log₂4=2=2^{1}. The same second equation, 4√(x+1)+xy√(y²+4)=0, appears in diendantoanhoc.org/topic/164881.

## 10 — 416.10
OLD:
```
satisfy the source's rationality condition involving \(f(x)+f(x+1006)\) and
\[f(x+20)+f(x+12)+f(x+2012).\]
Prove
```
NEW:
```
be such that, for every real \(x\), the number \(f(x)+f(x+1006)\) is rational if and only if
\[f(x+20)+f(x+12)+f(x+2012)\]
is irrational. Prove
```
Evidence: source mym-2012: "f(x)+f(x+1006) is a rational number if and only if ... f(x+20)+f(x+12)+f(x+2012) is irrational". Provable: with g,h the two expressions, g+h and g-h are continuous and always irrational, hence constant, so g is constant and f(x)=f(x+2012).

## 10 — 416.10 note
OLD:
```

<p><em>Note: The logical wording of the original condition is incomplete.</em></p>
```
NEW:
```

```
Evidence: residue, repaired above.

## 10 — 416.11
OLD:
```
prove the source inequality
\[\frac{m_a}{h_a}+\frac{m_b}{h_b}
=\frac{m_c}{h_c}\leq1+\frac Rr.\]
<p><em>Note: The equality sign appears in the original transcription and requires verification.</em></p>
```
NEW:
```
prove
\[\frac{m_a}{h_a}+\frac{m_b}{h_b}
+\frac{m_c}{h_c}\leq1+\frac Rr.\]
```
Evidence: "=" is a misprint of "+" (same key): with + the inequality holds in 40000 random triangles, equality 3=3 for the equilateral, where the "=" version reads 2=1.

## 10 — 417.5
OLD:
```
=\frac{HP}{HQ}.\]
```
NEW:
```
=\frac{HQ}{HP}.\]
```
Evidence: numerically (A=(0,0), B=(1,0), C=(0,0.5)): AI/AJ=0.87403, HP/HQ=1.14412=1/0.87403; for C=(0,0.8): 0.95515 and 1.04696=1/0.95515; for C=(0,2): 1.14412 and 0.87403. So the ratio is HQ/HP.

## 10 — 417.12
OLD:
```
circumcenter \(O\) and center \(G\) as named in the source, prove
```
NEW:
```
circumcenter \(O\) and centroid \(G\), prove
```
Evidence: G is the standard letter of the centroid; with OG²=R²-(a²+b²+c²)/9 the inequality holds in 40000 random triangles (equality for the equilateral).

## 10 — 417.12 note
OLD:
```

<p><em>Note: The source identifies \(G\) ambiguously.</em></p>
```
NEW:
```

```
Evidence: residue, repaired above.

## 10 — 418.10
OLD:
```
such that the sum of any two elements is a perfect \(k\)-th power, for fixed \(k\geq2\)?
```
NEW:
```
such that the sum of any number of its elements is a perfect power \(m^k\), with integers \(m\geq1\), \(k\geq2\)?
```
Evidence: source mym-2012: "The sum of any arbitrary elements in X is the k-th power of a positive integer (k≥2)": neither "two" nor "fixed k" is in the source.

## 10 — 420.9
OLD:
```
\gcd(a,b)=\gcd(a-2b,2)=1
```
NEW:
```
\gcd(a,b)=\gcd(a-2,b-2)=1
```
Evidence: source "(a, b)=(a-2 b-2)=1" lost a comma: (a-2, b-2). The printed version is false: S={n≡2 mod 3} is closed under x²-y (4-2=2), contains a=5,b=2 with gcd(5,2)=gcd(1,2)=1, but S≠Z.

## 10 — 422.6
OLD:
```
Prove the vector identity from the source:
```
NEW:
```
With \(a=BC,b=CA,c=AB\), prove
```
Evidence: residue; identity verified numerically (error 2e-15).

## 10 — 423.3
OLD:
```
S=1^2+2^2+3^3+\cdots
```
NEW:
```
S=1^1+2^2+3^3+\cdots
```
Evidence: source mym-2012: general term n^n, so the first term is 1^1.

## 10 — 423.4
OLD:
```
2\sqrt{2x}+2}{x^2}
```
NEW:
```
2\sqrt2\,x+2}{x^2}
```
Evidence: with t=1+√2/x: 2011+t²=(2012x²+2√2·x+2)/x² exactly; √(2x) is not even defined for x<0, while the source says "for all nonzero x".

## 10 — 423.7
OLD:
```
\[3^{3x}+3^x=
```
NEW:
```
\[3^{3^x}+3^x=
```
Evidence: adding x, the equation with 3^{3^x} is g(3^x)=g(2^x+x), g(t)=3^t+t+log₃t increasing, so 3^x=2^x+x with roots x=0,1 (confirmed numerically). With 3^{3x} the numerical roots are -0.46656, 1, 2.00536: lost exponent level.

## 10 — 423.12
OLD:
```
S=C'A\cap AB
```
NEW:
```
S=C'A'\cap AB
```
Evidence: the six points are the intersections of the sides of A'B'C' with the sides of ABC; C'A∩AB would be A. Verified on 20000 random triangles: both inequalities hold.

## 10 — 423.12 note
OLD:
```

<p><em>Note: Some intersection labels are inconsistent in the source.</em></p>
```
NEW:
```

```
Evidence: residue, repaired above.

## 10 — 424.2
OLD:
```
\frac{2^2}{2012^2+1}
```
NEW:
```
\frac{2^2}{2013^2+1}
```
Evidence: pattern 2^{k+1}/(2013^{2^k}+1), k=0..2013; telescopes from 2/(2013-1)=1/1006.

## 10 — 424.11
OLD:
```
has \(n\) distinct roots.
```
NEW:
```
has \(n\) distinct real roots.
```
Evidence: for complex roots it is false: x²+x+1=0 has two distinct roots but 1/2>2 fails; for real roots it follows from the sum of (x_i-x_j)²>0.

## 10 — 425.1
OLD:
```
after deleting their final digits.
```
NEW:
```
after deleting their last several digits.
```
Evidence: source mym-2012: "after truncating the last several digits".

## 10 — 426.5
OLD:
```

<p><em>Note: The last radical is corrupted in the source; the expression above follows the visible pattern.</em></p>
```
NEW:
```

```
Evidence: the terms are the k-th roots of k/(k-1), k=2..2013; the last one is as displayed. Sum=2012.87.

## 10 — 426.10
OLD:
```
Let \(G\) lie outside its face planes and sphere.
```
NEW:
```
Let \(G\) be a point not lying on the face planes or on the sphere.
```
Evidence: source mym-2012: "Point G does not belong to planes ... and the sphere (O)". "Outside the sphere" would make the claim empty (the centroid is always inside).

## 14 — count
OLD:
```
Συλλογή <strong>139 μαθηματικών προβλημάτων</strong>
```
NEW:
```
Συλλογή <strong>137 μαθηματικών προβλημάτων</strong>
```
Evidence: 139 <li> before, two removed (331.6, 342.4) -> 137 by script.

## 14 — image alt
OLD:
```
συνοδεύει τα 139 προβλήματα
```
NEW:
```
συνοδεύει τα 137 προβλήματα
```
Evidence: same count.

## 14 — 331.6 (removed)
OLD:
```
<li>In triangle \(ABC\), let \(AM\) be the internal bisector, \(M\in BC\). The perpendicular to \(BC\) at \(M\) meets \(AB\) at \(N\). Prove
\[
\angle BAC=90^\circ\iff MN=MC.
\]</li>
```
NEW:
```

```
Evidence: the converse is false: A=60°, B=15°, C=105° gives angle AMC=45°, N inside AB, MN=MC=0.2113·BC, although A≠90°. Same text in the source; no unique repair.

## 14 — 332.8
OLD:
```
(x^3+3)(y^3+3)(z^3+3)
```
NEW:
```
(x^2+3)(y^2+3)(z^2+3)
```
Evidence: for real numbers the cubic version is false (x=-2,y=z=1: -80 ≥ positive). With squares it holds in 200000 random real triples, with exact equality at x=y=z=3: 12³=1728=(4/27)·108².

## 14 — 334.11
OLD:
```
d_d\cos\frac A2
```
NEW:
```
d_a\cos\frac A2
```
Evidence: d_a,d_b,d_c are the bisectors; d_d is a misprint. Inequality holds in 40000 random triangles.

## 14 — 334.11 note
OLD:
```

<em>Note: The source writes \(d_d\) in the first term.</em>
```
NEW:
```

```
Evidence: residue, repaired above.

## 14 — 335.2
OLD:
```
let \(M,N\) midpoint of \(AB,AC\). Draw
```
NEW:
```
let \(M,N\) be the midpoints of \(AB,AC\). Draw
```
Evidence: grammar.

## 14 — 335.7
OLD:
```
tangent at \(A\) to circumcircle meets \(BC\) at \(D\). Line \(DO\) meets \(AB,AC\) at \(E,F\). Let \(M,N\) midpoint of \(AB,AC\).
```
NEW:
```
the tangent at \(A\) to the circumcircle, with center \(O\), meets \(BC\) at \(D\). Line \(DO\) meets \(AB,AC\) at \(E,F\). Let \(M,N\) be the midpoints of \(AB,AC\).
```
Evidence: source mym-2005: "The line passing through D and the circumcenter O"; O was undefined. Concurrence verified numerically.

## 14 — 338.9
OLD:
```
prove convergence and find the limit under the source's restriction
\[
a\ne-\frac{F_{n+1}}{F_n}.
\]
```
NEW:
```
where
\[
a\ne-\frac{F_{n+1}}{F_n}\quad\text{for every }n\geq1,
\]
prove that the sequence is defined and convergent, and find its limit.
```
Evidence: source mym-2005: "if a ≠ -F_{n+1}/F_n for every n=1,2,3,... then the sequence (x_n) is defined and it has a finite limit".

## 14 — 339.11
OLD:
```
In a circle with \(OP=d&gt;0\), two chords \(AB,CD\) through \(P\) form
```
NEW:
```
In a circle with center \(O\), let \(P\) be an interior point with \(OP=d&gt;0\). Two chords \(AB,CD\) through \(P\) form
```
Evidence: O and P were undefined; P is interior because every pair of lines through it gives chords.

## 14 — 340.8
OLD:
```
Find
\[
\lim_{n\to\infty}\sqrt[3]{f(n)}.
\]
```
NEW:
```
Find
\[
\lim_{n\to\infty}\left\{\sqrt[3]{f(n)}\right\},
\]
where \(\{x\}\) denotes the fractional part of \(x\).
```
Evidence: without braces the limit is trivially +∞ and the hypothesis is useless. For f=x³+ax²+bx+c, f(0)+f(1)+f(-1)=2a+3c, so the hypothesis is 3∤a, and ∛f(n)=n+a/3+o(1): exactly the condition for the fractional part to converge (to 1/3 or 2/3; numerically 0.33333, 0.66667 for a=1,2; for 3|a it can approach 0 or 1). Same lost LaTeX braces as in 364.10.

## 14 — 341.11
OLD:
```
Dihedral-angle bisector planes through \(OA\) meet \(BC\) at \(D,E\).
```
NEW:
```
The planes bisecting the dihedral angles \([B,OA,H]\) and \([C,OA,H]\) meet \(BC\) at \(D\) and \(E\), respectively.
```
Evidence: source mym-2005: "The plane bisecting the dihedral angle [B,OA,H] cuts BC at D, the plane bisecting the dihedral angle [C,OA,H] cuts BC at E". Inequality holds in 20000 random cases.

## 14 — 342.1
OLD:
```
Find whole numbers \(n\) such that
```
NEW:
```
Find all whole numbers \(n\) such that
```
Evidence: source mym-2005: "Find all whole numbers".

## 14 — 342.4 (removed)
OLD:
```
<li>Find the value of
\[
P=a^{2005}+b^{2005}+c^{2005},
\]
where \(a,b,c\) are nonzero real numbers satisfying conditions omitted in the original source.
<p><em>Note: The defining conditions are missing from the source.</em></p></li>
```
NEW:
```

```
Evidence: the conditions on a,b,c are missing in the source; not found by web search (CTU DSpace has only metadata of issue 342).

## 14 — 342.7
OLD:
```
The perpendicular to \(OB\) at \(A\) meets \(CB\) at \(N\);
```
NEW:
```
The line through \(A\) perpendicular to \(OB\) meets \(CB\) at \(N\);
```
Evidence: source mym-2005: "The line passing through A, perpendicular to the line OB". Verified numerically (error 4e-14).

## TITLE 9: 🏆 Mathematics and Youth – 129 Μαθηματικά Προβλήματα (Issues 355–366)

## TITLE 14: 🏆 Mathematics and Youth – 137 Μαθηματικά Προβλήματα (Issues 331–342)

## UNVERIFIED
- 14 / 334.3 («least odd natural n for which n² is the sum of an odd number of perfect squares»): agrees with the source but is trivial as printed (n=1, 1²=1²; next 3²=2²+2²+1²), so some words were probably lost («consecutive»?). Not false, so left in place. Vietnamese web search found nothing. If the owner prefers removal, the count becomes 136.
- 10 / 415.8: the original magazine page was not found; the repair rests on the exact solution (4,-1) and on the same equation in diendantoanhoc.org/topic/164881 (seen in search results only).
- Not run numerically: most "find/solve/minimize" items (compared with the source and read for consistency), and several standard proofs checked only by a short argument or by the source (e.g. 355.6, 355.8, 356.6, 358.7, 359.10, 364.7, 365.9, 365.12, 415.10, 419.5, 419.11, 419.12, 421.4, 340.10). 356.9 only by a coarse scan.

## NOTES
- All problems of the three posts were compared one by one with the source pages. Anchors of the tables of contents work (checked by script).
- Post 10 has 138 problems (counted by script, unchanged); neither the title nor the intro mentions a number, so nothing to correct.
- The lists omit some problems that the source has (e.g. 331, 332, 337, 338, 341, 359-361, 364, 416, 421, 426); intro texts do not promise completeness.

## DESC
- 9: Συλλογή 129 προβλημάτων του περιοδικού Mathematics and Youth από τα τεύχη 355–366, με εκφωνήσεις στα αγγλικά και χωρίς λύσεις.
- 10: Συλλογή προβλημάτων του περιοδικού Mathematics and Youth από τα τεύχη 415–426, ταξινομημένα ανά τεύχος, με αγγλικές εκφωνήσεις χωρίς λύσεις.
- 14: Συλλογή 137 προβλημάτων του περιοδικού Mathematics and Youth από τα τεύχη 331–342, με εκφωνήσεις στα αγγλικά και χωρίς λύσεις.
