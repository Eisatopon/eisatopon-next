## 15 — Mathematics and Youth, Issues 535–545

OLD:
```
<strong>125 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>122 μαθηματικών προβλημάτων</strong>
```
Evidence: [count] 125 <li> minus 3 removed = 122 (script count).

OLD:
```
<li>Let \(f:\mathbb N^*\to\mathbb R\) satisfy: for each \(n&gt;1\), there exists a prime \(p\mid n\) such that
\[
f(n)=f(n/p)-f(p).
\]
If \(f(2021)=1\), compute \(f(2022)\).</li>
```
NEW:
```

```
Evidence: [535.7 removed] Contradictory data. f(p)=f(1)-f(p) gives f(p)=f(1)/2; 2021=43·47 so f(2021)=f(1)/2-f(1)/2=0, never 1. The source has the same 2021/2022; no printed original found, so the numbers cannot be restored.

OLD:
```
<li>Triangle \(ABC\) is inscribed in circle \((O)\). A circle \((J)\) intersects \(AB,AC\) at \(D,E\) and the circumcircle again at \(P\). Let \(I,K\) be the circumcenters of triangles \(BDP,CEP\). Prove the collinearity stated in the original problem.
<p><em>Editorial note: The description of the circle and final conclusion is incomplete in the source.</em></p></li>
```
NEW:
```
<li>Triangle \(ABC\) is inscribed in circle \((O)\). A circle \((J)\) passing through \(A\) intersects the sides \(AB,AC\) at \(D,E\), and intersects \((O)\) again at \(P\). Let \(I,K\) be the circumcenters of triangles \(BDP,CEP\). Prove that \(ID,KE,AO\) concur at a point of \((J)\).</li>
```
Evidence: [535.8] Source 535.8 (garbled): "A circle (J) passing through intersects the sides AB, AC respectively at D a E; intersects (O) at the second point P ... Prove that ID, KE, AO are O of BDP and point on (J)". "Second point" on (O) => (J) passes through A. Numerically on 12 random acute triangles ID, KE, AO meet on (J), error < 1e-14.

OLD:
```
<li>In triangle \(ABC\) inscribed in \((O)\), angle bisector \(AP\) meets \(BC\) at \(E\). Reflect \(P\) across \(BC\) to \(P'\), and let \(K=AP'\cap BC\). Let \(L\) be the orthocenter of \(AEI\). Prove the circle with diameter \(AL\) is tangent to the nine-point circle of \(ABC\).
<p><em>Editorial note: Point \(I\) is undefined in the source.</em></p></li>
```
NEW:
```
<li>In triangle \(ABC\) inscribed in \((O)\), angle bisector \(AP\) meets \(BC\) at \(E\). Reflect \(P\) across \(BC\) to \(P'\), and let \(K=AP'\cap BC\). Let \(L\) be the orthocenter of \(AEK\). Prove the circle with diameter \(AL\) is tangent to the nine-point circle of \(ABC\).</li>
```
Evidence: [536.12 I -> K] Source prints "orthocenter of A E I" with I undefined, while K is defined and otherwise unused. Numerically, with AEK the two circles are tangent (error < 1e-15 on 12 random triangles); with AEP' they are not.

OLD:
```
<li>For triangle sides \(a,b,c\), circumradius \(R\), inradius \(r\), exradii \(r_a,r_b,r_c\), prove
\[
\frac{r_i}{a}+\frac{r_b}{b}+\frac{r_c}{c}
\geq\sqrt{\frac32\cdot\frac{4R+r}{R}}.
\]
<p><em>Editorial note: \(r_i\) appears instead of \(r_a\) in the original.</em></p></li>
```
NEW:
```
<li>For triangle sides \(a,b,c\), circumradius \(R\), inradius \(r\), exradii \(r_a,r_b,r_c\), prove
\[
\frac{r_a}{a}+\frac{r_b}{b}+\frac{r_c}{c}
\geq\sqrt{\frac32\cdot\frac{4R+r}{R}}.
\]</li>
```
Evidence: [537.7 r_i -> r_a] Source defines "R, r, r_a, r_b, r_c"; r_i does not exist. Inequality with r_a holds on 200000 random triangles, equality for the equilateral one.

OLD:
```
<li>Find primes \(p,q\) satisfying
\[
p^3-127=q^6-121q^3.
\]</li>
```
NEW:
```
<li>Find all pairs of primes \((p,q)\) satisfying
\[
p^3-127=q^6-121q^3.
\]</li>
```
Evidence: [540.7 wording] Source: "Find all pairs of prime numbers (p;q) satisfying". (The answer is the empty set, see NOTES, so the wording must not presuppose a solution.)

OLD:
```
<li>In triangle \(ABC\) with incenter \(I\), choose \(D\in BC\). Let \(K,L\) be intersections of the external bisector of \(\angle BAC\) with the perpendiculars to \(IB,IC\) through \(D\). Choose \(P\in IB,Q\in IC\) satisfying \(\angle PDQ=90^\circ\). Prove \(KP\perp LQ\).</li>
```
NEW:
```
<li>In triangle \(ABC\) with incenter \(I\), choose \(D\in BC\). Let \(K,L\) be intersections of the external bisector of \(\angle BAC\) with the perpendiculars to \(IB,IC\) through \(D\). Choose \(P\in IB,Q\in IC\) satisfying \(\angle PDQ=90^\circ\). Prove \(KQ\perp LP\).</li>
```
Evidence: [540.10 P,Q interchanged] As printed (post and source) the claim is false: |cos| of the angle between KP and LQ is 0.58, 0.76, 0.999, 0.68 in random examples. With the same points KQ is perpendicular to LP in every example (|cos| < 1e-15), so P and Q were interchanged.

OLD:
```
<li>Find natural numbers \(x,y\) satisfying
\[
(xy+3)(xy+2)=2007^{n7}+1930.
\]
<p><em>Editorial note: The exponent \(n7\) is corrupted in the original statement.</em></p></li>
```
NEW:
```

```
Evidence: [541.1 removed] Exponent "n7" is corrupted in the source too ("2007^{n 7}+1930") and has no unique reading. In addition, for every exponent the right side is odd and (xy+3)(xy+2) is even.

OLD:
```
<li>Find natural \(x,y&gt;1\) satisfying
\[
1+x+x^2+\cdots+x^{n-1}=5^y.
\]
<p><em>Editorial note: The original does not specify the domain of \(n\).</em></p></li>
```
NEW:
```
<li>Let \(n\geq2\) be an integer. Find all natural numbers \(x,y&gt;1\) satisfying
\[
1+x+x^2+\cdots+x^{n-1}=5^y.
\]</li>
```
Evidence: [541.5 domain of n] The sum 1+x+...+x^{n-1} has n terms, so n is a positive integer; n=1 gives 1=5^y, impossible for y>1. The statement makes sense for every n>=2 (n=2 gives x=5^y-1).

OLD:
```
<li>Let \(\omega,\gamma\) be the circumcircle and incircle of triangle \(ABC\), touching \(BC\) at \(D\). A point \(M\) moves on minor arc \(BC\) of \(\omega\). Tangents \(ME,MF\) touch \(\gamma\), and \(P\) is the reflection of \(D\) in the center of \(\gamma\). Let \(H\) be the orthocenter of \(PEF\).
<p>a) Prove \(H\) belongs to a fixed circle.</p>
<p>b) Choose \(B_1,C_1\) on the specified opposite rays of \(CA,CB\). Construct their other tangents to \(\gamma\), meeting the triangle sidelines at \(A_1,C_2,A_2,B_2\), respectively. Suppose \(B_1C_2,C_1B_2,AM\) concur. Let the circumcircles of \(MA_1A_2,MB_1B_2,MC_1C_2\) meet \(\omega\) again at \(X,Y,Z\). Prove \(AX,BY,CZ\) concur.</p></li>
```
NEW:
```
<li>Let \(\omega,\gamma\) be the circumcircle and incircle of triangle \(ABC\), touching \(BC\) at \(D\). A point \(M\) moves on minor arc \(BC\) of \(\omega\). Tangents \(ME,MF\) touch \(\gamma\), and \(P\) is the reflection of \(D\) in the center of \(\gamma\). Let \(H\) be the orthocenter of \(PEF\).
<p>a) Prove \(H\) belongs to a fixed circle.</p>
<p>b) Choose \(B_1\ne C\) on the opposite ray of \(CA\) and \(C_1\ne B\) on the opposite ray of \(BA\). The tangent to \(\gamma\) through \(B_1\) other than \(AC\) meets \(BC,BA\) at \(A_1,C_2\), and the tangent to \(\gamma\) through \(C_1\) other than \(AB\) meets \(CB,CA\) at \(A_2,B_2\). Suppose \(B_1C_2,C_1B_2,AM\) concur. Let the circumcircles of \(MA_1A_2,MB_1B_2,MC_1C_2\) meet \(\omega\) again at \(X,Y,Z\). Prove \(AX,BY,CZ\) concur.</p></li>
```
Evidence: [542.11 full construction in b)] Source: "Choose B_1, C_1 on the opposite rays of the rays CA, CB respectively (B_1≠C, C_1≠B). Through B_1 draw the other tangent which is different from AC ..., and that tangent intersects BC, BA at A_1, C_2. Through C_1 draw the other tangent which is different from AB ..., intersects CB, CA at A_2, B_2". A tangent "different from AB" through C_1 with "C_1≠B" forces C_1 on line AB beyond B (ray BA, not CB). Numerically: with this reading AX, BY, CZ concur (error < 1e-15).

OLD:
```
<li>Let \(a_n=\sin(nq)\), \(q\in\mathbb R\). Find all \(q\) for which
\[
\lim_{n\to-\infty}a_n
\]
exists.</li>
```
NEW:
```
<li>Let \(a_n=\sin(nq)\), \(q\in\mathbb R\). Find all \(q\) for which
\[
\lim_{n\to\infty}a_n
\]
exists.</li>
```
Evidence: [543.11 limit] Source: "a_n = sin nq, where n in N"; a sequence indexed by N has no limit at -infinity, so the minus sign is a typo.

OLD:
```
<li>Find nonzero integer-coefficient polynomials \(P,Q\) satisfying
\[
\frac{P(\sqrt2+\sqrt{17}+\sqrt{19})}
{Q(\sqrt2+\sqrt{17}+\sqrt{19})}
=\sqrt2+\sqrt7.
\]</li>
```
NEW:
```

```
Evidence: [544.6 removed] No such P,Q exist: sqrt7 is not in Q(sqrt2+sqrt17+sqrt19)=Q(sqrt2,sqrt17,sqrt19) (sympy: the degree-8 minimal polynomial stays irreducible over Q(sqrt7)). The source prints the same; sqrt2+sqrt17 is only a guess, not found in any source.

OLD:
```
<li>For \(x,y&gt;0\), minimize
\[
F=\frac{xy}{(x+\sqrt{x^2+y^2})^2}.
\]</li>
```
NEW:
```
<li>For \(x,y&gt;0\), maximize
\[
F=\frac{xy}{(x+\sqrt{x^2+y^2})^2}.
\]</li>
```
Evidence: [544.8 minimum -> maximum] F tends to 0 as y/x tends to 0 and F>0, so no minimum exists. With t=tan(theta/2), y/x=tan(theta): F=t(1-t^2)/2, which has the maximum 1/(3 sqrt3)=0.19245 at t=1/sqrt3 (numerical grid gives the same).

## 16 — Mathematics and Youth, Issues 523–534

OLD:
```
<strong>133 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>128 μαθηματικών προβλημάτων</strong>
```
Evidence: [count] 133 <li> minus 5 removed = 128 (script count).

OLD:
```
<p>Ορισμένα προβλήματα της αρχικής ηλεκτρονικής μεταγραφής περιλαμβάνουν ασαφή ή αλλοιωμένα μαθηματικά σύμβολα και χρειάζονται επαλήθευση από τα πρωτότυπα.</p>


```
NEW:
```

```
Evidence: [residue in the intro] Editorial residue; all defective problems are repaired or removed below.

OLD:
```
<li>Given triangle \(ABC\) and \(M\in BC\), choose \(K,L\) as second intersections of a line through \(M\) with circles \((AMB),(AMC)\). Project \(A\) onto \(BK,CL\) at \(P,Q\). Let \(R=BK\cap CL\), \(N=PO\cap MK\).
<p>a) Prove \(NP/NQ=MB/MC\).</p>
<p>b) If \(M\) is the midpoint of \(BC\), prove \(AKRL\) is harmonic.</p>
<p><em>Note: Point O is undefined in the source.</em></p></li>
```
NEW:
```
<li>Given triangle \(ABC\) and \(M\in BC\), choose \(K,L\) as second intersections of a line through \(M\) with circles \((AMB),(AMC)\). Project \(A\) onto \(BK,CL\) at \(P,Q\). Let \(R=BK\cap CL\), \(N=PQ\cap MK\).
<p>a) Prove \(NP/NQ=MB/MC\).</p>
<p>b) If \(M\) is the midpoint of \(BC\), prove \(AKRL\) is harmonic.</p></li>
```
Evidence: [523.12 O -> Q] Source "PO and MK meet at N", O undefined; the ratio NP/NQ puts N on PQ. Numerically with N = PQ ∩ MK: NP/NQ = MB/MC, error < 1e-13; b) also holds.

OLD:
```
<li>Find integers \(x,y\) satisfying
\[2025^x=y^3+3y^2+2y+6.\]</li>
```
NEW:
```
<li>Find all pairs of integers \((x,y)\) satisfying
\[2025^x=y^3+3y^2+2y+6.\]</li>
```
Evidence: [524.2 wording] Source: "Find all pairs of integers (x;y) satisfying". The right side y(y+1)(y+2)+6 is always even, 2025^x odd, so the answer is the empty set; the wording must not presuppose a solution.

OLD:
```
<li>In triangle \(ABC\), let \(AH\) be an altitude, and let the incircle touch \(BC,CA,AB\) at \(D,E,F\). Put \(G=EF\cap BI\), \(P=AI\cap FD\). Prove \(GD\perp HP\).</li>
```
NEW:
```
<li>In triangle \(ABC\), let \(AH\) be an altitude, and let the incircle, with center \(I\), touch \(BC,CA,AB\) at \(D,E,F\). Put \(G=EF\cap BI\), \(P=AI\cap FD\). Prove \(GD\perp HP\).</li>
```
Evidence: [524.3 I defined] Source: "The incircle I of the triangle is tangent to ..."; I was used but not defined in the post. Claim checked numerically.

OLD:
```
<li>Prove
\[\left(\frac{3+\sqrt5}2\right)^{3^n}
+\left(\frac{3-\sqrt5}2\right)^{3^n}\]
is an integer divisible by \(3\) and at least \(3^{n+1}\).</li>
```
NEW:
```
<li>For every natural number \(n\), prove that
\[\left(\frac{3+\sqrt5}2\right)^{3^n}
+\left(\frac{3-\sqrt5}2\right)^{3^n}\]
is an integer divisible by \(3\) and at least \(3^{n+1}\).</li>
```
Evidence: [524.8 quantifier] Source: "... for every n in N".

OLD:
```
<li>For integer \(n&gt;0\), prove
\[\begin{aligned}
&amp;\frac11\binom{8n-1}{1}
-\frac12\binom{8n-1}{3}
+\frac13\binom{8n-1}{\delta}-\cdots\\
&amp;-\frac1{2n-1}\binom{8n-1}{4n-5}
+\frac1{2n-1}\binom{8n-1}{4n-3}\\
&amp;\leq\frac{(8n-1)!}{((4n)!)^2}-\frac74.
\end{aligned}\]
<em>Note: The index \(\delta\) is corrupted in the original.</em></li>
```
NEW:
```
<li>For integer \(n&gt;0\), prove
\[\begin{aligned}
&amp;\frac11\binom{8n-1}{1}
-\frac12\binom{8n-1}{3}
+\frac13\binom{8n-1}{5}-\cdots\\
&amp;-\frac1{2n-2}\binom{8n-1}{4n-5}
+\frac1{2n-1}\binom{8n-1}{4n-3}\\
&amp;\leq\frac{(8n-1)!}{((4n)!)^2}-\frac74.
\end{aligned}\]</li>
```
Evidence: [525.9 index 5, coefficient 1/(2n-2)] k-th term is (-1)^{k+1}/k * C(8n-1,2k-1): lower indices 1,3,5,...,4n-5,4n-3 with coefficients 1,1/2,1/3,...,1/(2n-2),1/(2n-1). Exact computation: n=1: 7<=7 (equality), n=2: 788.5<=802.625, true up to n=6.

OLD:
```
<li>In quadrilateral \(ABCD\), fix \(E\in AB\) and vary \(F\in CD\). Let \(M,N\) be projections of \(C,D\) on \(EF\). The perpendiculars to \(AD,BC\) through \(M,N\) meet at \(P\). Prove the incenter of \(MNP\) lies on a fixed circle.</li>
```
NEW:
```
<li>In quadrilateral \(ABCD\), fix \(E\in AB\) and vary \(F\in CD\). Let \(M,N\) be projections of \(C,D\) on \(EF\). The perpendiculars to \(AD,BC\) through \(M,N\) meet at \(P\). Prove the circumcenter of \(MNP\) lies on a fixed circle.</li>
```
Evidence: [525.12 incenter -> circumcenter] With "incenter" the claim is false (four positions of F on random quadrilaterals: concyclicity error 6e-5 to 8e-4, and 1e-2 or more over a wider range of F; excenters and orthocenter fail too). The circumcenter of MNP is concyclic for all positions, error < 1e-13, also for cyclic quadrilaterals.

OLD:
```
<li>For coprime positive integers \(m,n\), \(m+n\ne90\), find the maximum of \(mn\).</li>
```
NEW:
```
<li>For coprime positive integers \(m,n\), \(m+n=90\), find the maximum of \(mn\).</li>
```
Evidence: [526.1 ≠ -> =] With m+n≠90 the product mn is unbounded, no maximum. With m+n=90 the maximum over coprime pairs is 43·47=2021.

OLD:
```
<li>In tetrahedron \(SABC\), base \(ABC\) is right-angled at \(A\), \(AC&gt;AB\). Let \(AM\) be a median and \(I\) the incenter, with \(IM\perp BI\). Find
\[T=\frac{V_{SAIB}}{V_{SAIC}}+
\frac{V_{SAIC}}{V_{SBIC}}+
\frac{V_{SBIC}}{V_{SAB}}.\]
<em>Note: The last denominator in the source lacks a fourth vertex.</em></li>
```
NEW:
```
<li>In tetrahedron \(SABC\), base \(ABC\) is right-angled at \(A\), \(AC&gt;AB\). Let \(AM\) be a median and \(I\) the incenter, with \(IM\perp BI\). Find
\[T=\frac{V_{SAIB}}{V_{SAIC}}+
\frac{V_{SAIC}}{V_{SBIC}}+
\frac{V_{SBIC}}{V_{SAIB}}.\]</li>
```
Evidence: [526.8 missing letter I] The sum is cyclic in V_SAIB, V_SAIC, V_SBIC (X/Y+Y/Z+Z/X); the source prints V_{S.AB} with one letter lost, the first numerator is V_{S.AIB}. (IM ⟂ BI holds for the 3-4-5 triangle, so T has a definite value.)

OLD:
```
<li>Find all triangles with positive integer sides such that \(AC\) equals the internal angle-bisector length from \(A\).</li>
```
NEW:
```

```
Evidence: [527.7 removed] Word for word the same problem as 525.7 (triangles with integer sides and AC equal to the internal bisector from A). Repetition; 525.7 stays.

OLD:
```
<li>Let
\[f(x)=\frac{x^2+ax+b}{x^2+1},\quad a,b\in\mathbb Z.\]
If its range is a set of 11 integers, find extrema of \(a^2+b^2\).</li>
```
NEW:
```
<li>Let
\[f(x)=\frac{x^2+ax+b}{x^2+1},\quad a,b\in\mathbb Z.\]
If the range of \(f\) contains exactly 11 integers, find the extrema of \(a^2+b^2\).</li>
```
Evidence: [527.9 range] f is continuous on R, so its range is an interval (or a point) and cannot be a set of 11 integers; the meaningful reading is that the range contains exactly 11 integers.

OLD:
```
<li>Let \(A\) be a natural number with exactly two distinct prime factors \(p,q\), and \(S\) its divisor sum. Prove \(S&lt;2a\).</li>
```
NEW:
```

```
Evidence: [528.1 removed] False: A=12 has exactly the prime factors 2 and 3 and S=28>24 (A=6 gives equality). The source has the same; "A odd" or "S<3A" would both be true, so no unique repair.

OLD:
```
<li>Let \(a_n\) be the nearest integer to \(\sqrt n\). Compute the sum of reciprocal terms indicated by
\[\frac1{a_1}+\frac1{a_2}+\cdots+\frac1{2020}+\frac1{2021}.\]</li>
```
NEW:
```
<li>Let \(a_n\) be the nearest integer to \(\sqrt n\). Compute
\[\frac1{a_1}+\frac1{a_2}+\cdots+\frac1{a_{2020}}+\frac1{a_{2021}}.\]</li>
```
Evidence: [528.2 a_2020, a_2021] The sequence is 1/a_1+1/a_2+...; the source lost the letter a in the last two terms. With a_n the sum is 4001/45.

OLD:
```
<li>Compare the following expression with \(1/2\):
\[
A=\frac{1.2022+2.2021+3.2020+\cdots+20221}
{2^2+6^{\prime}+12^4+\cdots+
(k(k+1))^{1.2}+\cdots+4090506^{2033}}.
\]
<em>Note: Several exponents and terms are corrupted in the source.</em></li>
```
NEW:
```

```
Evidence: [529.1 removed] Numerator, exponents and denominators are corrupted in the source itself ("6^{\prime}", "(k(k+1))^{1.2}", "4090506^{2033}"); no unique reading.

OLD:
```
<li>In isosceles triangle \(ABC\) at \(A\), choose distinct interior points \(M,N\) with \(AM=CN,BM=AN\). Let \(E=BM\cap AN\), \(F=CN\cap AM\). Prove \(AE=AF\).</li>
```
NEW:
```

```
Evidence: [529.2 removed] False as printed (post and source). With AM=CN, BM=AN triangles ABM and CAN are congruent, and AE = AB sin(ABM)/sin A, AF = AB sin(BAM)/sin A, which differ in general; numerically |AE-AF| = 0.16 to 1.19. No unique repair.

OLD:
```
<li>For \(x,y\in(0,1)\), minimize
\[P=\sqrt x+\sqrt y+
\sqrt[4]{12}\sqrt{x\sqrt{1-y^2}+y\sqrt{1-x^2}}.\]</li>
```
NEW:
```
<li>For \(x,y\in(0,1)\), maximize
\[P=\sqrt x+\sqrt y+
\sqrt[4]{12}\sqrt{x\sqrt{1-y^2}+y\sqrt{1-x^2}}.\]</li>
```
Evidence: [529.7 minimum -> maximum] P>0 and P tends to 0 as x,y tend to 0, so there is no minimum. Numerically the maximum is 3.614408 at x=y=sqrt(2/3)=0.8165, exactly the point the constant 12^{1/4} is tailored for (cos t=1/sqrt3).

OLD:
```
<li>Find positive integer solutions of
\[x^2+y^2=19^{5^4}(6-z).\]</li>
```
NEW:
```
<li>Find all positive integer solutions of
\[x^2+y^2=19^{5^4}(6-z).\]</li>
```
Evidence: [529.10 wording] Source: "Find the positive integral solutions". 6-z is in {1,...,5}, 19≡3 mod 4 with odd exponent 625, so there are none; neutral wording.

OLD:
```
<li>For \(a,b,c,d&gt;0\), prove
\[a^4b+b^4c+c^4a+abc(a^3+b^3+c^3)
\geq(a+b+c)(3abc-1).\]</li>
```
NEW:
```
<li>For \(a,b,c&gt;0\), prove
\[a^4b+b^4c+c^4a+abc(a^3+b^3+c^3)
\geq(a+b+c)(3abc-1).\]</li>
```
Evidence: [531.4 superfluous d] d does not occur in the inequality; checked on 200000 random triples.

OLD:
```
<li>Triangle \(ABC\) has \(\angle A=120^\circ,\angle B=40^\circ\). Choose \(M\in AC\), \(AB=AM\), and \(N\) on the opposite ray of \(AB\) satisfying \(\angle AMN=40^\circ\). Find \(\angle BNC\).</li>
```
NEW:
```

```
Evidence: [532.2 removed] Same problem as 527.2 (triangle with angles 120, 40, AB=AM, angle AMN=40, find BNC). Repetition; 527.2 stays.

OLD:
```
<li>In triangle \(ABC\), let \((O)\) be its circumcircle, and circle \((D)\) internally tangent to \((O)\) at \(X\) and tangent to \(AB,AC\). Let \(M\) be the intersection of the perpendicular to \(AX\) at \(X\) with the tangent to \((D)\) parallel to \(BC\), on the same side as \(X\). Prove \(AM,BC,OF\) concur.
<em>Note: Point F is not defined in the source.</em></li>
```
NEW:
```
<li>In triangle \(ABC\), let \((O)\) be its circumcircle, \((I)\) its incircle, and \((D)\) a circle internally tangent to \((O)\) at \(X\) and tangent to \(AB,AC\). Let \(M\) be the intersection of the perpendicular to \(AX\) at \(X\) with the tangent to \((D)\) parallel to \(BC\), on the same side as \(X\). Prove \(AM,BC,OI\) concur.</li>
```
Evidence: [532.12 F -> I] Source: "Let (O),(I) respectively be the circumcircle and the incircle of ABC ... AM, BC and OF are concurrent"; I is introduced and never used, F is undefined. Numerically AM, BC, OI concur (error < 1e-13, 14 triangles); with D or the orthocenter they do not.

OLD:
```
<li>In triangle \(ABC\) with incircle touchpoints \(D,E,F\) and incenter \(I\), let \(S=AI\cap BC\), \(M\) the second intersection of \(AI\) with the circumcircle. Circles \((BSM),(CSM)\) meet \(MF,ME\) at \(K,L\).
<p>a) Prove \(I,L,S,K\) are concyclic.</p>
<p>b) If \(T=MD\cap(O)\) second intersection, prove circle \((TKL)\) is tangent to \((O)\).</p></li>
```
NEW:
```
<li>In triangle \(ABC\) with incircle touchpoints \(D,E,F\) and incenter \(I\), let \(S=AI\cap BC\), \(M\) the second intersection of \(AI\) with the circumcircle \((O)\). Circles \((BSM),(CSM)\) meet \(MF,ME\) at \(K,L\).
<p>a) Prove \(I,L,S,K\) are concyclic.</p>
<p>b) If \(T=MD\cap(O)\) second intersection, prove circle \((TKL)\) is tangent to \((O)\).</p></li>
```
Evidence: [533.7 (O) defined] Source: "a triangle ABC inscribed in a circle (O)"; (O) was used in b) without definition.

OLD:
```
<li>Suppose positive \(a,b,c\) have the property that each of \(a+10b,b+10c,c+10a\) is a power of \(2\) or \(5\). Prove \(abc\) is divisible by \(10\) but not by \(100\).</li>
```
NEW:
```
<li>Suppose positive integers \(a,b,c\) have the property that each of \(a+10b,b+10c,c+10a\) is a power of \(2\) or \(5\). Prove \(abc\) is divisible by \(10\) but not by \(100\).</li>
```
Evidence: [533.8 integers] Divisibility of abc requires integers (for real a,b,c the claim fails). Search over powers of 2 and 5 finds integer solutions, e.g. (915075, 103805, 24403682), and abc ends in 50 in all of them.

OLD:
```
</ol></section></article>
<li>In scalene triangle
```
NEW:
```
<li>In scalene triangle
```
Evidence: [533.8/533.9 broken HTML] The list, section and article were closed before the 9th problem, leaving an orphan <li>.

OLD:
```
have the same radical axis.</li>



<section id="i534">
```
NEW:
```
have the same radical axis.</li>
</ol>
</section>

<section id="i534">
```
Evidence: [533.9 broken HTML (end)] Closing tags moved after the 9th problem.

OLD:
```
Issues 523–534.&nbsp;</p>
```
NEW:
```
Issues 523–534.&nbsp;</p>

</article>
```
Evidence: [closing article] Closing tag moved to the end of the post.

OLD:
```
<li>For triangle sides \(a,b,c\), semiperimeter \(p\), prove
\[\frac{\sqrt{bc}}{p-a}
+\frac{\sqrt{ca}}{p-b}
+\frac{\sqrt{ah}}{p-c}\geq6.\]
<em>Note: The symbol h in the third numerator is undefined.</em></li>
```
NEW:
```
<li>For triangle sides \(a,b,c\), semiperimeter \(p\), prove
\[\frac{\sqrt{bc}}{p-a}
+\frac{\sqrt{ca}}{p-b}
+\frac{\sqrt{ab}}{p-c}\geq6.\]</li>
```
Evidence: [534.9 h -> b] Cyclic sum sqrt(bc), sqrt(ca), sqrt(ab); inequality checked on 200000 random triangles, equality for the equilateral one.

OLD:
```
<li>In a non-right triangle \(ABC\), let \(AD,BE,CF\) be altitudes. Let \(A_b,A_c\) be reflections of \(B\) in \(F,E\), and \(A_a=EF\cap A_bA_c\); define \(B_b,C_c\) analogously. Prove \(AA_c,BB_b,CC_c\) concur at a point of the circumcircle.</li>
```
NEW:
```
<li>In a non-right triangle \(ABC\), let \(AD,BE,CF\) be altitudes. Let \(A_b,A_c\) be the reflections of \(B,C\) in \(F,E\), respectively, and \(A_a=EF\cap A_bA_c\); define \(B_b,C_c\) analogously. Prove \(AA_a,BB_b,CC_c\) concur at a point of the circumcircle.</li>
```
Evidence: [534.12 C, A_a] Source: "reflection of B, in F, E" (a letter lost) and "AA_c, BB_b, CC_c". As printed the lines do not concur. With B,C reflected in F,E and AA_a, BB_b, CC_c they concur on the circumcircle, error < 1e-14 on 14 triangles; the other combinations fail.

## 21 — Mathematics and Youth, Issues 451–462

OLD:
```
<strong>140 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>138 μαθηματικών προβλημάτων</strong>
```
Evidence: [count] 140 <li> minus 2 removed = 138 (script count).

OLD:
```
<p><strong>Σημείωση:</strong> Μερικές εκφωνήσεις έχουν ασάφειες στην ηλεκτρονική μεταγραφή και χρειάζονται έλεγχο στο πρωτότυπο.</p>

```
NEW:
```

```
Evidence: [residue in the intro] Editorial residue; all such problems are repaired or removed below.

OLD:
```
<li>Let \(f:\mathbb N\to\mathbb N\) be surjective and \(g:\mathbb N\to\mathbb N\) injective. Assuming the source's condition \(f(x)\geq g(n)\) for all \(n\), prove \(f(n)=g(n)\). <strong>Note:</strong> The quantifier on \(x\) appears incomplete in the source.</li>
```
NEW:
```
<li>Let \(f:\mathbb N\to\mathbb N\) be surjective and \(g:\mathbb N\to\mathbb N\) injective. If \(f(n)\geq g(n)\) for all \(n\in\mathbb N\), prove that \(f(n)=g(n)\) for all \(n\in\mathbb N\).</li>
```
Evidence: [453.11 x -> n] Source: "f(x) >= g(n) for all n in N. Show that f(n)=g(n)". With a fixed x the condition is impossible (an injective g on N is unbounded), so x is a typo for n.

OLD:
```
<li>Given integers \(a_i\) and distinct primes \(p_i\), \(n\geq2\), with
\[p_1|a_1-a_2|=p_2|a_2-a_3|=\cdots=p_n|a_n-a_1|,\]
prove \(a_1=\cdots=a_n\). <strong>Note:</strong> The chain notation is reproduced as supplied.</li>
```
NEW:
```
<li>Given integers \(a_i\) and distinct primes \(p_i\), \(n\geq2\), with
\[p_1|a_1-a_2|=p_2|a_2-a_3|=\cdots=p_n|a_n-a_1|,\]
prove \(a_1=\cdots=a_n\).</li>
```
Evidence: [454.1 note removed] Source prints the same chain; it is correct. True: with common value d, the signed sum of d/p_i is 0, impossible for distinct primes unless d=0.

OLD:
```
<li>For triangle \(ABC\) and point \(P\), let \(A_1=BC\cap AP\), \(B_1=CA\cap BP\), \(C_1=AB\cap CP\). Define \(A_2=BC\cap B_1C_1\), \(B_2=CA\cap A_1C_1\), \(C_2=AB\cap A_1B_1\), and \(A_3=AP\cap B_1C_1\), \(B_3=BP\cap A_1C_1\), \(C_3=CP\cap A_1B_1\). Prove the corresponding incidences of \(A_2,B_2,C_2\) with the lines \(B_3C_3,A_3C_3,A_3B_3\).</li>
```
NEW:
```
<li>For triangle \(ABC\) and point \(P\), let \(A_1=BC\cap AP\), \(B_1=CA\cap BP\), \(C_1=AB\cap CP\). Define \(A_2=BC\cap B_1C_1\), \(B_2=CA\cap A_1C_1\), \(C_2=AB\cap A_1B_1\), and \(A_3=AP\cap B_1C_1\), \(B_3=BP\cap A_1C_1\), \(C_3=CP\cap A_1B_1\). Prove that \(A_2,B_2,C_2\) lie on the lines \(B_3C_3,A_3C_3,A_3B_3\), respectively.</li>
```
Evidence: [454.7 wording] Source: "A_2, B_2 and C_2 respectively are on the lines going through B_3C_3, A_3C_3 and A_3B_3". Checked numerically.

OLD:
```
<li>Solve
\[\begin{cases}
x^3+y^3=4y^2-5y+4x+4,\\
2y^3+z^3=4z^2-5z+6y+6,\\
3z^3+x^3=4y^2-5x+9z+8.
\end{cases}\]</li>
```
NEW:
```
<li>Solve
\[\begin{cases}
x^3+y^3=4y^2-5y+3x+4,\\
2y^3+z^3=4z^2-5z+6y+6,\\
3z^3+x^3=4x^2-5x+9z+8.
\end{cases}\]</li>
```
Evidence: [455.6 coefficients 3x, 4x^2] With u^3-3u-2=(u+1)^2(u-2) and u^3-4u^2+5u-2=(u-1)^2(u-2), the 2nd equation as printed is exactly 2(y^3-3y-2)+(z^3-4z^2+5z-2)=0; the same pattern with coefficients 1 and 3 gives x^3+y^3=4y^2-5y+3x+4 and 3z^3+x^3=4x^2-5x+9z+8 (all constants 4, 6, 8 agree), solution x=y=z=2. As printed (source too) x=y=z=2 fails in the 1st equation and the real solutions are only irregular decimals, e.g. (2.2137, 2.0062, 1.8425).

OLD:
```
<li>In square \(ABCD\), choose \(M\in AB,N\in BC\) with \(\angle MDN=45^\circ\). Minimize \(MN\) and determine \(M,N\).</li>
```
NEW:
```
<li>In square \(ABCD\) of side \(a\), choose \(M\in AB,N\in BC\) with \(\angle MDN=45^\circ\). Minimize \(MN\) and determine \(M,N\).</li>
```
Evidence: [456.4 side a] Source: "Let ABCD be a square and let a be the length each side".

OLD:
```
<li>Compare with \(\frac12\) the expressions
\[A=\frac1{1\cdot2^2}+\frac2{2\cdot3^2}+\frac1{3\cdot4^2}+\cdots+\frac1{49\cdot50^2},\]
\[B=\sum_{k=2}^{50}\frac1{k^2}.\]
<strong>Note:</strong> Numerators in \(A\) are inconsistent in the source.</li>
```
NEW:
```
<li>Compare with \(\frac12\) the expressions
\[A=\frac1{1\cdot2^2}+\frac1{2\cdot3^2}+\frac1{3\cdot4^2}+\cdots+\frac1{49\cdot50^2},\]
\[B=\sum_{k=2}^{50}\frac1{k^2}.\]</li>
```
Evidence: [459.1 numerator 1] Terms 1/(1·2²), 1/(3·4²), ..., 1/(49·50²) fix the general term 1/(k(k+1)²); only the second numerator is misprinted. Then A=0.3549<1/2<B=0.6251.

OLD:
```
<li>In isosceles right triangle \(ABC\), \(AB=BC\), let \(O\) be the midpoint of \(AC\). Draw line \(d\) through \(C\) perpendicular to \(BC\), and choose \(M\) on the opposite ray of \(CB\). Find the locus specified by the intersection construction involving \(OM\). <strong>Note:</strong> The points \(E,I\) are inconsistent in the original statement.</li>
```
NEW:
```

```
Evidence: [459.4 removed] Source: "Assume that E is the intersection between BE and OM. Prove that ... I always belongs to a fixed curve": E is defined through itself, I is not defined, line d is unused; no unique reconstruction.

OLD:
```
<li>Let \(u_n=\lfloor(4+\sqrt{15})^n+1\rfloor\). Prove the numbers
\[10u_nu_{n+1}-60,\qquad
6u_nu_{n+1}-60,\qquad
15u_n^2-60\]
are perfect squares. <strong>Note:</strong> The original parentheses require verification.</li>
```
NEW:
```
<li>Let \(u_n=\lfloor(4+\sqrt{15})^n+1\rfloor\). Prove the numbers
\[10u_nu_{n+1}-60,\qquad
6u_nu_{n+1}-60,\qquad
15u_n^2-60\]
are perfect squares.</li>
```
Evidence: [459.9 note removed] u_n = floor((4+√15)^n)+1 = (4+√15)^n+(4-√15)^n, recurrence 8,62,...: all three numbers are perfect squares for n=1..7 (n=1: 70², 54², 30²).

OLD:
```
<li>For triangle \(ABC\), let \(A_1,B_1,C_1\) be projections of \(A,B,C\) onto a line \(d\). The lines through these projections perpendicular to the opposite triangle sides meet at the orthogonal pole of \(d\). Investigate the Simson line of a point \(P\) on the circumcircle and its orthogonal pole. <strong>Note:</strong> The conclusion of the original problem is missing.</li>
```
NEW:
```

```
Evidence: [459.12 removed] The conclusion is missing in the source as well ("Prove that ... the Simon line corresponding to P and the orthogonal pole of the Simon line with respect to the given triangle."). The natural guess, that the pole lies on the Simson line, is false numerically; no unique repair.

OLD:
```
<li>Find positive integers \(x,y,z\) satisfying
\[(x-y)^3+(y-z)^3+4|z-x|=27.\]</li>
```
NEW:
```
<li>Find all triples of positive integers \((x,y,z)\) satisfying
\[(x-y)^3+(y-z)^3+4|z-x|=27.\]</li>
```
Evidence: [460.2 wording] s=x-z must divide 27; checking all divisors (and brute force up to 60) gives no solutions, so the wording must not presuppose one. Formula agrees with the source.

OLD:
```
<li>Let \(D\) vary on \(BC\) in triangle \(ABC\). The incircles of \(ABD,ACD\) touch \(AB,BD\) at \(E,X\), and \(AC,CD\) at \(F,Y\). Let \(Z=AI_1\cap EX\), \(T=AI_2\cap FY\).
<p>a) Prove \(X,Y,Z,T\) are concyclic, with center \(K\).</p>
<p>b) Prove \(K\) lies on a fixed line.</p></li>
```
NEW:
```
<li>Let \(D\) vary on \(BC\) in triangle \(ABC\). The incircles \((I_1),(I_2)\) of \(ABD,ACD\) touch \(AB,BD\) at \(E,X\), and \(AC,CD\) at \(F,Y\). Let \(Z=AI_1\cap EX\), \(T=AI_2\cap FY\).
<p>a) Prove \(X,Y,Z,T\) are concyclic, with center \(K\).</p>
<p>b) Prove \(K\) lies on a fixed line.</p></li>
```
Evidence: [460.12 I_1, I_2 defined] Source: "Let (I_1),(I_2) respectively be the incircles of the triangles ABD, ACD"; I_1, I_2 were undefined in the post. a), b) checked numerically.

OLD:
```
<li>In triangle \(ABC\), angle bisectors meet its circumcircle again at \(D,E,F\), and altitudes have lengths \(h_a,h_b,h_c\). If area is \(S\), prove
\[AD\cdot h_a+BE\cdot h_b+CF\cdot h_c\geq4\sqrt3S.\]
<strong>Note:</strong> The original writes \(h_1\) in the first term.</li>
```
NEW:
```
<li>In triangle \(ABC\), angle bisectors meet its circumcircle again at \(D,E,F\), and altitudes have lengths \(h_a,h_b,h_c\). If area is \(S\), prove
\[AD\cdot h_a+BE\cdot h_b+CF\cdot h_c\geq4\sqrt3S.\]</li>
```
Evidence: [461.8 note removed] h_a is defined as the altitude from A; inequality with h_a checked on 200000 triangles, equality for the equilateral one.

OLD:
```
<li>For \(a^2+b^2+c^2+d^2=1\), find extrema of
\[P=ab+ac+ad+bc+cd+3cd.\]</li>
```
NEW:
```
<li>For \(a^2+b^2+c^2+d^2=1\), find extrema of
\[P=ab+ac+ad+bc+bd+3cd.\]</li>
```
Evidence: [461.9 cd -> bd] cd appears twice and the pair bd is missing (same in the source). With bd all six products occur and the extrema are the eigenvalues (2+√5)/2 and -3/2; as printed they would be roots without closed simple form (2.3308, -2.0646).

## TITLE 15: 🏆 Mathematics and Youth – 122 Μαθηματικά Προβλήματα (Issues 535–545)

## TITLE 16: 🏆 Mathematics and Youth – 128 Μαθηματικά Προβλήματα (Issues 523–534)

## TITLE 21: 🏆 138 Μαθηματικά Προβλήματα – Mathematics and Youth (Issues 451–462)

## UNVERIFIED
- 535.7 (f(2021)) and 544.6 (√2+√7): one web search each for the Vietnamese original and a search in all local mym-*.txt files; nothing found, therefore removed.
- Statements compared only with the molympiad.net transcription (and not independently solved): "find/solve" problems whose answer is not claimed in the post.

## NOTES
- Every problem was compared with mym-2022.txt (15), mym-2021.txt (16), mym-2015.txt (21). Inequalities were tested with 200000 random points, geometry problems with "prove" numerically on 12-14 random figures.
- Problems whose answer is "no solutions", kept with neutral wording "Find all": 540.7 (the same equation as post #13: p³-127=q⁶-121q³; for q>41 p³ lies strictly between (q²-1)³ and q⁶, smaller q checked by computer), 524.2, 529.10, 460.2. If the owner does not want them, they must be removed and the counts lowered (122->121, 128->126, 138->137).
- Post 21: 455.11 is the same problem as 524.10 of post 16 (the magazine printed it twice); different posts, left as is.
- Images: covers with the years 2022, 2021, 2015; no conflict with the text. The alt texts "Μαθηματική εικόνα από το τεύχος 535" (15) and "Μαθηματικό σχήμα από το τεύχος 451" (21) describe a cover, harmless.
- The magazine problems missing from the lists were already left out by the owner; the numbering inside each issue is therefore not that of the magazine.

## DESC
- 15: Συλλογή 122 προβλημάτων από τα τεύχη 535–545 του περιοδικού Mathematics and Youth, με αγγλικές εκφωνήσεις και χωρίς λύσεις.
- 16: Συλλογή 128 προβλημάτων από τα τεύχη 523–534 του περιοδικού Mathematics and Youth, με αγγλικές εκφωνήσεις και χωρίς λύσεις.
- 21: Συλλογή 138 προβλημάτων από τα τεύχη 451–462 του περιοδικού Mathematics and Youth, με αγγλικές εκφωνήσεις και χωρίς λύσεις.
