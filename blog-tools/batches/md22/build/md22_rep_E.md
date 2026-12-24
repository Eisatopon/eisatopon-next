## 1 — 100 κύκλοι
OLD:
```
<!--ΕΔΩ ΤΟΠΟΘΕΤΗΣΤΕ ΤΟ ΓΕΩΜΕΤΡΙΚΟ ΣΧΗΜΑ-->


```
NEW:
```

```
Evidence: leftover drafting comment. Statement checked against the official TMUA-2023-paper-1.pdf (uat-wp.s3.eu-west-2.amazonaws.com), Q17: identical.

## 2 — σχόλια σύνταξης
OLD:
```
<!--SEO TITLE: 🇷🇴 Θέματα Μαθηματικών από το Ρουμανικό Bacalaureat 2010 — Τρία αυθεντικά διαγωνίσματα-->

<!--META DESCRIPTION: Τρία αυθεντικά διαγωνίσματα Μαθηματικών από το Ρουμανικό Bacalaureat 2010, μεταφρασμένα στα ελληνικά και χωρίς λύσεις.-->

<!--HERO IMAGE PROMPT: Create a sophisticated 16:9 educational hero image inspired by three Romanian Baccalaureate mathematics examination papers from 2010. Show three exam sheets on a desk with subtle mathematical expressions involving geometry, matrices, logarithms, polynomials, complex numbers, derivatives and integrals. Add discreet Romanian blue-yellow-red accents, academic atmosphere, moderate brightness, clean professional composition, no solutions, no large text, small eisatopon.gr logo in the lower-right corner.-->

<!--HERO IMAGE ALT TEXT: Τρία αυθεντικά διαγωνίσματα Μαθηματικών από το Ρουμανικό Bacalaureat του 2010, μεταφρασμένα στα ελληνικά.-->


```
NEW:
```

```
Evidence: leftover SEO title / meta description / image prompt in HTML comments.

## 2 — Διαγώνισμα Β, Ι.6
OLD:
```
<p><strong>6. [5 μονάδες]</strong> Σε τρίγωνο \(ABC\) δίνονται</p>
```
NEW:
```
<p><strong>6. [5 μονάδες]</strong> Ένα ορθογώνιο τρίγωνο έχει κάθετες πλευρές</p>
```
Evidence: official paper Bacalaureat 2010, Proba E c), Varianta 9, stiintele naturii/tehnologic (mateinfo.ro, file 155-9-…-m2-2010-1): "6. Un triunghi dreptunghic are catetele AB = 3, AC = 4. Determinati lungimea inaltimii duse din A." (marking scheme: h = AB·AC/BC = 12/5). With only AB, AC given the median asked for in the post is not determined.

## 2 — Διαγώνισμα Β, Ι.6 ερώτημα
OLD:
```
Να προσδιορίσετε το μήκος της διαμέσου που αντιστοιχεί στην πλευρά \(AB\).
```
NEW:
```
Να προσδιορίσετε το μήκος του ύψους που άγεται από την κορυφή \(A\).
```
Evidence: same line of the official paper.

## 2 — Διαγώνισμα Β, ΙΙΙ.2
OLD:
```
f(x)=x+\frac3x.
```
NEW:
```
f(x)=x+\frac1x.
```
Evidence: official paper, III.2: f(x) = x + 1/x; marking scheme 2.a) ∫₁³(f(x) − 1/x)dx = ∫₁³ x dx = 4, 2.b) π∫₁²(x² + 2 + 1/x²)dx.

## 2 — Διαγώνισμα Γ εισαγωγή
OLD:
```
Το τρίτο διαγώνισμα την κατεύθυνση&nbsp;<strong>Μαθηματικά–Πληροφορική</strong>, καθώς και το αντίστοιχο
```
NEW:
```
Το τρίτο διαγώνισμα αφορά την κατεύθυνση <strong>Μαθηματικά–Πληροφορική</strong>, καθώς και το αντίστοιχο
```
Evidence: missing verb.

## 3 — τυπογραφικό
OLD:
```
προσθετικές ενέλιξεις.
```
NEW:
```
προσθετικές ενελίξεις.
```
Evidence: typo (wrong accent).

## 3 — Πρόβλημα 5, πλήρης τύπος
OLD:
```
Σε κάθε κλάση \(r+H\), η συνάρτηση καθορίζεται πλήρως από την τιμή \(f(r)\in H\). Επιλέγουμε έναν αντιπρόσωπο \(r\) για κάθε τέτοια κλάση και αυθαίρετα έναν αριθμό \(b_r\in H\). Όλες οι λύσεις έχουν τον τύπο
```
NEW:
```
Σε κάθε κλάση \(r+H\), η συνάρτηση καθορίζεται πλήρως από την τιμή \(f(r)\in H\). Αντίστροφα, παίρνουμε οποιαδήποτε προσθετική υποομάδα \(H\) του \(\mathbb R\), επιλέγουμε έναν αντιπρόσωπο \(r\) για κάθε κλάση \(r+H\) και αυθαίρετα έναν αριθμό \(b_r\in H\). Όλες οι λύσεις έχουν τον τύπο
```
Evidence: the final answer never said that H may be ANY additive subgroup, so the list of solutions was incomplete. Check: for any subgroup H and b_r in H, f(x+k)=f(x)+k for k in H and f(R)⊂H, so f(x+f(y))=f(x)+f(y); the necessity part is already in the post.

## 3 — σκέτο < μέσα σε μαθηματικά (1)
OLD:
```
με \(0<t<s\).
```
NEW:
```
με \(0\lt t\lt s\).
```
Evidence: "<t" is read by the browser as an HTML tag, so the text up to the next ">" disappears.

## 3 — σκέτο < μέσα σε μαθηματικά (2)
OLD:
```
\(v^2/2<u<v^2\)
```
NEW:
```
\(v^2/2\lt u\lt v^2\)
```
Evidence: "<u" opens an underline tag.

## 3 — alt εικόνας
OLD:
```
alt="Συναρτησιακές Εξισώσεις: 7 Λυμένα Προβλήματα IMO | 2026 Math Marathon"
```
NEW:
```
alt="Συναρτησιακές Εξισώσεις: 7 Λυμένα Προβλήματα | 2026 Math Marathon"
```
Evidence: only Problem 4 is an IMO problem; Problem 3 is Putnam and the post itself calls the rest practice exercises.

## 11 — υπόλειμμα πρόσθετου μεταφραστή
OLD:
```
<deepl-input-controller style="--tw-border-spacing-x: 0; --tw-border-spacing-y: 0; --tw-ring-color: rgb(59 130 246 / .5); --tw-ring-offset-color: #fff; --tw-ring-offset-shadow: 0 0 #0000; --tw-ring-offset-width: 0px; --tw-ring-shadow: 0 0 #0000; --tw-rotate: 0; --tw-scale-x: 1; --tw-scale-y: 1; --tw-scroll-snap-strictness: proximity; --tw-shadow-colored: 0 0 #0000; --tw-shadow: 0 0 #0000; --tw-skew-x: 0; --tw-skew-y: 0; --tw-translate-x: 0; --tw-translate-y: 0; box-sizing: border-box; font-family: system-ui, &quot;Segoe UI&quot;, Roboto, Helvetica, Arial, sans-serif, &quot;Apple Color Emoji&quot;, &quot;Segoe UI Emoji&quot;, &quot;Segoe UI Symbol&quot;;"><div dir="ltr" style="visibility: initial !important;"><div class="dl-input-translation-container svelte-95aucy" style="inset-inline-start: 0px; position: fixed; top: 0px; z-index: 2147483647;"><a href="https://andovermathopen.com/archives"><div></div></a></div></div></deepl-input-controller>
```
NEW:
```

```
Evidence: leftover of the DeepL browser extension: invisible fixed-position box with an empty link. The archive page answers 200 and contains MOAA 2018–2023.

## 19 — δύο λύσεις
OLD:
```
εκδρομείς, τότε να βρείτε:
```
NEW:
```
εκδρομείς, να βρείτε <strong>όλες τις δυνατές περιπτώσεις</strong> για τα παρακάτω:
```
Evidence: enumeration by computer of all transitive "Xi implies Xj" relations with non-negative first choices of sum 80 and totals 40,60,65,70,75 gives exactly TWO solutions: first choices (40,20,5,5,10) with pairs 12,13,14,15,23,24,25,34,35, and (40,20,5,10,5) with pairs 12,13,14,15,23,24,25,45. The wording must therefore ask for all possible cases.

## 19 — ερώτημα β
OLD:
```
<strong>β)</strong> Όλα τα διατεταγμένα ζεύγη
```
NEW:
```
<strong>β)</strong> Ποια είναι τα διατεταγμένα ζεύγη
```
Evidence: same; agrees with "all possible cases".

## 19 — i≠j
OLD:
```
(X_i,X_j),\qquad i,j\in\{1,2,3,4,5\},
```
NEW:
```
(X_i,X_j),\qquad i,j\in\{1,2,3,4,5\},\quad i\ne j,
```
Evidence: the pairs (Xi,Xi) are trivial.

## 22 — σημείωση
OLD:
```
<p><strong>Σημείωση:</strong> Ορισμένες αρχικές εκφωνήσεις περιέχουν ασαφή ή αλλοιωμένη σημειογραφία που απαιτεί διασταύρωση με την πρωτότυπη έκδοση.</p>


```
NEW:
```

```
Evidence: editorial residue; every such problem is repaired or removed below.

## 22 — 439.6
OLD:
```
=\sqrt[3]{6+\sqrt[3]{6+\sqrt[3]{6+\sqrt[3]{6+}x}}}.
\]
<strong>Note:</strong> The last cube root is corrupted in the source.
```
NEW:
```
=\sqrt[3]{6+\sqrt[3]{6+\sqrt[3]{6+\sqrt[3]{6+x}}}}.
\]
```
Evidence: left side ends in √(2+x), so the right side ends in ∛(6+x); then x = 2 is the root (both sides 2), numerically the only one for −2 ≤ x ≤ 100.

## 22 — 439.8 αφαίρεση
OLD:
```
<li>Let \(a,b,c\) be triangle sides, \(R,r\) the circumradius and inradius, and \(S\) its area. Prove
\[
\frac Rr\geq\max\left\{\frac12,
\sqrt{\frac{ab^3+bc^3+ca^3}{3S^2}},
\sqrt{\frac{ab^3+bc^3+ca^3}{3S^2}}\right\}.
\]
<strong>Note:</strong> A term appears twice in the source.</li>

```
NEW:
```

```
Evidence: false as printed: equilateral triangle gives R/r = 2 but √((ab³+bc³+ca³)/(3S²)) = 4/√3 ≈ 2.309; the source repeats the same term twice, so the intended statement is not determined. Removed (rule 2).

## 22 — 439.11 γλώσσα
OLD:
```
Each whistle makes exactly two exchange positions.
```
NEW:
```
At each whistle, exactly two students exchange positions.
```
Evidence: source: "Each time the teacher blow a whistle, exactly two students exchange their positions."

## 22 — 439.12α
OLD:
```
<p>a) Prove that \(B,R,F,C\) are concyclic.</p>
```
NEW:
```
<p>a) Prove that \(B,E,F,C\) are concyclic.</p>
```
Evidence: R is undefined; part (b) speaks of "the circle through B,E,F,C". Numerically B,E,F,C are concyclic and PO′ passes through a fixed point.

## 22 — 439.12 σημείωση
OLD:
```

<strong>Note:</strong> \(R\) is undefined in part (a).
```
NEW:
```

```
Evidence: residue, solved by the previous edit.

## 22 — 441.6
OLD:
```
P(x)-10=\sqrt{P(x^2+3)}-13,\quad x\geq0,
```
NEW:
```
P(x)-10=\sqrt{P(x^2+3)-13},\quad x\geq0,
```
Evidence: with −13 under the root P(x)=x+10 satisfies both conditions: x=√(x²+13−13), P(2014)=2024. With −13 outside, P(x)=x+10 gives x=√(x²+13)−13, false, and the value 2024 has no role.

## 22 — 442.7
OLD:
```
with \(\angle C=90^\circ\), \(CA\ne CB\)
```
NEW:
```
with \(\angle C\ne90^\circ\), \(CA\ne CB\)
```
Evidence: if C = 90° the points A,O,B are collinear and the circle AOB does not exist. Numerically SK/R = 1.00000 for every tested angle C = 20°,…,160° except 90°, so the lost sign is "≠".

## 22 — 444.3
OLD:
```
\frac{x^4+8}{x^3+8}+\cdots+
\frac{x^{101}+8}{x^{100}+1}\geq800.
\]
<strong>Note:</strong> The denominator pattern is unclear in the source.
```
NEW:
```
\frac{x^4+8}{x^3+1}+\cdots+
\frac{x^{101}+8}{x^{100}+1}\geq800.
\]
```
Evidence: the 1st, 2nd and 100th terms are (x^{k+1}+8)/(x^k+1); with x³+1 each of the 100 terms equals 8 exactly at x = 8 (and at x = 0), so the sum is 800 there.

## 22 — 447.8
OLD:
```
\[x^4+ax^3+bx^2+2ax+4\]
given \(9(a^2+b^2)=16\).
<strong>Note:</strong> The equality sign and right-hand side are missing in the source.
```
NEW:
```
\[x^4+ax^3+bx^2+2ax+4=0\]
given \(9(a^2+b^2)=16\).
```
Evidence: with "=0" and t = x+2/x (t² ≥ 8): t²−4 = −(at+b), so (t²−4)² ≤ (a²+b²)(t²+1); (t²−4)²/(t²+1) is increasing for t² ≥ 8 with minimum 16/9, exactly the given a²+b² = 16/9. The condition fits only the right-hand side 0.

## 22 — 448.7
OLD:
```
Prove \(KLMN\) is tangential, with inradius
```
NEW:
```
Prove \(KLMN\) is cyclic, with circumradius
```
Evidence: numerical test on random convex quadrilaterals: K,L,M,N always concyclic with circumradius equal to KM·LN/(AB+BC+CD+DA) to 6 digits; KL+MN ≠ LM+NK, so no incircle. (Unit square: value 1 = circumradius, the inradius is √2/2.)

## 22 — 448.8
OLD:
```
\[f(x)\geq\alpha(x-a)^2,\quad x\geq0.\]
```
NEW:
```
\[f(x)\geq\alpha(x-a)^3,\quad x\geq0.\]
```
Evidence: with exponent 2 no α works: triple root t, x = 0 gives −t³ ≥ 9αt², i.e. α ≤ −t/9 for all t > 0. Scaling the roots forces exponent 3; then −f(x) ≤ ((p+q+r+x)/3)³ by AM–GM and a = −(p+q+r), so α = −1/27, attained for p=q=r, x=0.

## 22 — 449.4
OLD:
```
choose interior \(M\) with \(\angle MAB=\angle MCA\)
```
NEW:
```
choose interior \(M\) with \(\angle MBA=\angle MCA\)
```
Evidence: numerical test with random interior M: under ∠MAB=∠MCA the lines MH, EF, IJ are not concurrent (distance 0.02–0.45); under ∠MBA=∠MCA they are concurrent in every case (error < 1e-4). The conditions MAB=MAC, MAB=MCB, MBC=MCA also fail.

## 22 — 449.9
OLD:
```
\frac9{13}+\cdots+\frac{2013}{2015}
```
NEW:
```
\frac9{11}+\cdots+\frac{2013}{2015}
```
Evidence: the other terms 1/3, 5/7, 2013/2015 are all (4k+1)/(4k+3) (k=0, 1, 503); k=2 gives 9/11. The sum of the 504 terms is 500.35.

## 22 — 450.8 σημείωση
OLD:
```

<strong>Note:</strong> The source states the coefficient \(3\), but asks for \(k\).
```
NEW:
```

```
Evidence: residue; the statement with k is well posed (numerically the quotient of the two sides stays above 1 and tends to 1 for b→∞, a/c→0; with the 3 of the source it is false).

## 22 — 446.8 αφαίρεση
OLD:
```
<li>For \(n&gt;1\), let \(a_1,\ldots,a_n&gt;0\) satisfy \(\sum1/a_i=1\). Prove
\[
a_1^{a_2}+a_2^{a_3}+\cdots+a_{n-1}^{a_n}
+a_1+\cdots+a_n&gt;n^3+n.
\]</li>

```
NEW:
```

```
Evidence: false for n = 2: a₁=a₂=2 gives 2²+2+2 = 8 < 10 = 2³+2. Both "n>2" and an additional term aₙ^{a₁} would repair it (numerically), so the intended text is not unique. Removed (rule 2).

## 24 — εισαγωγή
OLD:
```
Μια εκτενής συλλογή μαθηματικών προβλημάτων από το περιοδικό <strong>Mathematics and Youth</strong>, με θέματα
```
NEW:
```
Συλλογή <strong>128 μαθηματικών προβλημάτων</strong> από τα τεύχη <strong>403–405</strong> και <strong>407–414</strong> του περιοδικού <strong>Mathematics and Youth</strong>, με θέματα
```
Evidence: count by script; issue 406 has no problems in the post or in the source page.

## 24 — εκδοτική σημείωση
OLD:
```
<div class="note">
<strong>Εκδοτική σημείωση:</strong> Το παρεχόμενο υλικό δεν περιλαμβάνει εκφωνήσεις για το τεύχος 406. Σε ορισμένα προβλήματα υπάρχουν ελλείψεις ή ασάφειες στην ηλεκτρονική μεταγραφή. Αυτές επισημαίνονται και χρειάζονται έλεγχο με την πρωτότυπη έκδοση.
</div>


```
NEW:
```

```
Evidence: editorial residue.

## 24 — CSS σημειώσεων
OLD:
```
#eisatopon-mym-403-414 .note{
  background:#fff8e9;border-left:3px solid #bb873d;
  padding:11px 13px;margin:14px 0;
  font-size:14px;line-height:1.65
}

```
NEW:
```

```
Evidence: no notes remain, unused CSS.

## 24 — πλοήγηση 406
OLD:
```
<a href="#mym-issue406">406</a>

```
NEW:
```

```
Evidence: empty issue.

## 24 — τεύχος 406
OLD:
```
<section class="issue" id="mym-issue406">
<h3>Issue 406</h3>
<p><strong>No problem statements are available in the supplied material.</strong></p>
</section>


```
NEW:
```

```
Evidence: empty section ("No problem statements are available in the supplied material"); the source page has only the heading.

## 24 — 403.4
OLD:
```
Given \(a,b,c,d\in[0,1]\) satisfying
```
NEW:
```
Given \(a,b,c,d\in[0,1]\) and \(x,y,z,t\in\left[0,\frac12\right]\) satisfying
```
Evidence: without a bound on x,y,z,t it is false (a=1/6, b=c=d=5/18, x=1: 1/6 < 54abcd ≈ 0.193). If x,y,z,t ≤ m, the best constant is 27 for m=1, 54 for m=1/2, 60.75 for m=1/3 (computed minimum 54.004 for m=1/2; equality a=b=1/6, c=d=1/3, x=y=1/2). The constant 54 therefore corresponds to the bound 1/2.

## 24 — 403.4 σημείωση
OLD:
```

<div class="note"><strong>Transcription warning:</strong> The conditions on \(x,y,z,t\) are incomplete in the supplied text.</div>
```
NEW:
```

```
Evidence: residue.

## 24 — 404.9 αφαίρεση
OLD:
```
<li>Let \(x\geq1\), \(y\geq2\), \(z\geq3\), with
\[
\frac1{x+\sqrt{x-1}}
+\frac2{y+\sqrt{y-2}}
+\frac3{z+\sqrt{z-3}}=12.
\]
Find the maximum and minimum of \(x+y+z\).</li>


```
NEW:
```

```
Evidence: impossible condition: for x≥1, y≥2, z≥3 each of the three fractions is ≤ 1, so their sum is ≤ 3 and never 12. Same text in the source; no unique repair. Removed (rule 2).

## 24 — 405.4
OLD:
```
=19\sqrt{x^2-x+2}+\sqrt{x+1}.
```
NEW:
```
=19\sqrt{x^2-x-2}+\sqrt{x+1}.
```
Evidence: x²−x−2 = (x−2)(x+1), the product of the two other radicands. With u=√(x−2), v=√(x+1): 21x−25+2u−19uv−v = (2u−v)(1+(23u−17v)/3), so x = 3 is a root (40 = 38+2). With +2 the only root is 7.9212…

## 24 — 405.8α
OLD:
```
(a) Find all distinct permutations.
```
NEW:
```
(a) How many distinct permutations does it have?
```
Evidence: a list of all permutations (more than 10⁸) cannot be meant; parts (b), (c) also ask "how many".

## 24 — 407.8
OLD:
```
\(S.ABC\) is a tetrahedron with an isosceles configuration perpendicular to plane \((ABC)\).
```
NEW:
```
\(S.ABC\) is a tetrahedron in which triangle \(ABC\) is isosceles at \(A\) and \(SA\) is perpendicular to plane \((ABC)\).
```
Evidence: source: "tetrahedron with isosceles perpendicular to plane (ABC)", D midpoint of BC, plane (SAD). With AB=AC and SA⊥(ABC): BD⊥(SAD), cosα = AB/SB, sinβ = BD/SB, hence cos²α+cos²β = 1+(AB²−BD²)/SB² = 1+AD²/SB² > 1, exactly the claim.

## 24 — 407.8 σημείωση
OLD:
```

<div class="note"><strong>Transcription warning:</strong> The tetrahedron's defining conditions are incomplete.</div>
```
NEW:
```

```
Evidence: residue.

## 24 — 408.9 αφαίρεση
OLD:
```
<li>Find the minimum of the expression whose original transcription reads
\[
\tan B+\tan C-\tan A,
\]
\[
\tan A+\tan C-\tan B,
\]
\[
\tan A+\tan B-\tan C,
\]
where \(A,B,C\) are the angles of an acute triangle and \(C\geq A\).
<div class="note"><strong>Transcription warning:</strong> The operations connecting these three expressions are missing. The original expression must be checked.</div></li>


```
NEW:
```

```
Evidence: the operations between the three expressions are missing in the source too; the expression cannot be determined. Removed (rule 2).

## 24 — 408.10
OLD:
```
x+x^2+x^3+\cdots+2011x^{2n+1}=2009.
```
NEW:
```
x+x^2+x^3+\cdots+x^{2n}+2011x^{2n+1}=2009.
```
Evidence: with this reading, at x₀=2010/2011 the left side is x₀(1−x₀^{2n})/(1−x₀)+2011x₀^{2n+1} = 2010 > 2009, exactly the bound of part (b); numerically one real root, e.g. n=1: 0.999337, n=30: 0.999494 < 0.999503.

## 24 — 408.10 σημείωση
OLD:
```

<div class="note"><strong>Transcription warning:</strong> The coefficients in the sum are not clearly specified.</div>
```
NEW:
```

```
Evidence: residue.

## 24 — 411.1
OLD:
```
Prove that two squares sharing an edge or a vertex have numbers whose difference is at least \(2012\).
```
NEW:
```
Prove that there exist two squares sharing an edge or a vertex whose numbers differ by at least \(2012\).
```
Evidence: source: "Prove that there exists two adjacent squares …"; the old wording could be read as "any two".

## 24 — 411.7 αφαίρεση (επανάληψη)
OLD:
```
<li>Solve
\[
\begin{cases}
\sqrt{\frac{x^2+y^2}{2}}
+\sqrt{\frac{x^2+xy+y^2}{3}}=x+y,\\
x\sqrt{2xy+5x+3}=4xy-5x-3.
\end{cases}
\]</li>

<li>Let the quadratic equation
```
NEW:
```
<li>Let the quadratic equation
```
Evidence: identical to problem 6 of issue 407 (same system); the repetition is dropped. The start of the next item is included only to make OLD unique.

## 24 — 413.6
OLD:
```
Let \(G=PI\cap(O)\), using the intersection specified in the original construction.
```
NEW:
```
Let line \(PI\) meet \((O)\) again at \(G\).
```
Evidence: source: "PI cuts the circle (O) at G", P being on (O); numerically I₁,F,G,I₂ concyclic with this G.

## 24 — 414.1 αφαίρεση
OLD:
```
<li>Do natural numbers \(a,b\) exist such that
\[
(3a+2b)(7a+3b)-4
=\overline{22}*12*2011?
\]
<div class="note"><strong>Transcription warning:</strong> The numerical notation on the right-hand side is unclear in the supplied text.</div></li>


```
NEW:
```

```
Evidence: the right-hand side "\overline{22}*12*2011" is garbled in the source as well (product or number with missing digits); no unique reading. Removed (rule 2).

## 24 — 414.9
OLD:
```
and let \(M\) be a point not on the circle. Let \(r,r_1\)
```
NEW:
```
and let \(M\) be a point not on the circle. The lines \(AM,BM,CM\) meet the circle again at \(A_1,B_1,C_1\), respectively. Let \(r,r_1\)
```
Evidence: source: "M is a point not on the circle respectively" – the stray "respectively" belongs to the lost sentence. 80,000 random triangles/points: |R²−OM²|/(4rr₁) ≥ 1 with minimum 1.0013 (equality for equilateral, M=O), so the constant 4 is best possible for this construction; for the pedal triangle the minimum is 2.

## 24 — 414.9 σημείωση
OLD:
```

<div class="note"><strong>Transcription warning:</strong> The construction of \(A_1B_1C_1\) is missing from the supplied text.</div>
```
NEW:
```

```
Evidence: residue.

## 24 — τέλος ανάρτησης
OLD:
```
<h2>Πληροφορίες συλλογής</h2>

<p>Η συλλογή βασίζεται στις αγγλικές μεταγραφές προβλημάτων του <strong>Mathematics and Youth</strong>, Issues 403–414, όπως περιλαμβάνονται στο διαθέσιμο ηλεκτρονικό αρχείο.</p>

<p><strong>Σημείωση ακρίβειας:</strong> Όπου υπάρχουν ελλιπή δεδομένα ή αμφίβολες σημάνσεις, απαιτείται αντιπαραβολή με το πρωτότυπο πριν χρησιμοποιηθεί η αντίστοιχη εκφώνηση σε διαγωνισμό ή εκπαιδευτικό υλικό.</p>


```
NEW:
```
<p><strong>Πηγή:</strong> Mathematics and Youth, Issues 403–405 και 407–414.</p>


```
Evidence: editorial residue ("Σημείωση ακρίβειας", "διαθέσιμο ηλεκτρονικό αρχείο").

## 22 — πλήθος
OLD:
```
<strong>124 μαθηματικών προβλημάτων</strong>
```
NEW:
```
<strong>119 μαθηματικών προβλημάτων</strong>
```
Evidence: script: 121 <li> now, 119 after the two removals.

## DRAFT 13
Reason: the post contains only the image "Να βρεθούν όλα τα ζεύγη των πρώτων αριθμών, για τα οποία ισχύει p³−127 = q⁶−121q³" and nothing has changed since it was withdrawn. The equation has NO solution in primes (computer check of all primes q < 2000; for q ≥ 41 we have (q²−1)³ < q⁶−121q³+127 < q⁶, so the right-hand side is never a cube). "Find all pairs" therefore has the answer "none", which points to a wrong number in the picture. No source with the original numbers was found, and the error is inside the image, so a text edit cannot repair it.

## TITLE 3: 🧮 Συναρτησιακές Εξισώσεις: 7 Λυμένα Προβλήματα | 2026 Math Marathon

## TITLE 22: 🏆 Mathematics and Youth – 119 Μαθηματικά Προβλήματα (Issues 439–450)

## TITLE 24: 🏆 Mathematics and Youth – 128 Μαθηματικά Προβλήματα (Issues 403–414)

## UNVERIFIED
- #2, Διαγώνισμα Α (pedagogical profile): the official 2010 paper was not found (mateinfo.ro page for 2010 is empty, subiecte.edu.ro does not answer, two web searches). Every item was checked by calculation and is consistent (e.g. I.5 B(2,26), midpoint (5/2, 15); II γ x = −2−3√2; III δ inverse correct).
- #3: the artofproblemsolving.com link answers 403 to scripts (bot protection), so it could not be opened; not evidence of a dead link. Same for the AoPS link of #0.
- #19: original source of the puzzle not found (one web search).
- #22, #24: the Vietnamese originals were not found for 446.8, 403.4 (web searches); 439.8, 404.9, 408.9, 414.1, 414.9 were not searched for individually.

## NOTES
- #0: solution fully re-verified (373, and E_n = (72n²+12n+5)/5). The decorative picture shows a different fraction (x⁴+4 …); cosmetic.
- #1: agrees with the official paper; total area 10100π.
- #2: Διαγώνισμα Β and Γ compared line by line with the official Varianta 9 papers; Β had two wrong problems, Γ none.
- #3, #4: all solution steps re-derived. #4: no error found. #3: solutions right, apart from the incomplete answer of Problem 5 and two formulas broken by a bare "<". The picture of #3 still says "IMO PROBLEMS".
- #5: the text is correct and has the unique answer b = 0 (L′(b) = π − 2√(1+b²/a²) > 0). The IMAGE does not agree with it: it prints x = (a²−z²)/(2a), |z| ≤ a, with x and z interchanged, while its own horizontal axis is x, and draws a bell curve instead of a parabola. Recommended: a new image; not fixable by text edit.
- #12: both inequalities hold (400,000 random triples; minima 3 and 2 at a=b=c=1/3).
- #23: correct, unique answer δ) 9 (S_n = (15+√220)^n+(15−√220)^n is an integer ending in 0 for n ≥ 1, the conjugate part is in (0,1)). The image is a neutral clipart.
- #24, old complaints: at the time of this check NONE was really solved in the live text (7 notes, empty issue 406, 403.4, repetition 407.6 = 411.7 were all still there); all are handled by the edits above.
- #24, 409.12: with S₁+S₂ the limit is +∞ (f(n) ≤ 2010+n); probably the original had S₁−S₂ (limit 1/1005). The statement is not false, so it was left as it is. 411.3 has no integer solutions (legitimate answer "none").
- #22, 443.8: the third denominator z+y+1 is probably x+y+1; the maximum is 1 in both versions, left as it is.
- #22: three problems of the source page (441.8, 445.7, 447.4) are not in the post; no defect, the count is simply that of the post.

## DESC
- 0: Το πρόβλημα 14 του AIME 1987: ένα τεράστιο κλάσμα με τέταρτες δυνάμεις υπολογίζεται χωρίς αριθμομηχανή, με την ταυτότητα της Sophie Germain.
- 1: Εκατό κύκλοι με κοινό σημείο σχεδιάζονται ανά ζεύγη και σκιάζεται η περιοχή ανάμεσά τους: ποιο είναι το συνολικό εμβαδόν; Πρόβλημα του TMUA 2023.
- 2: Τρία διαγωνίσματα Μαθηματικών από το Ρουμανικό Bacalaureat του 2010, για διαφορετικές κατευθύνσεις σπουδών, μεταφρασμένα στα ελληνικά, χωρίς λύσεις.
- 3: Επτά προβλήματα συναρτησιακών εξισώσεων με πλήρεις λύσεις, μεταξύ τους IMO 1992 και Putnam 1971, μαζί με μεθοδολογία και μια τελική πρόκληση.
- 4: Η συναρτησιακή εξίσωση του D’Alembert με πλήρη απόδειξη: όλες οι συνεχείς λύσεις, λυμένα παραδείγματα και συνηθισμένα λάθη.
- 5: Ένας βασιλιάς θέλει τον συντομότερο δρόμο ανάμεσα σε δύο κατοικίες με έναν παραβολικό λόφο στη μέση: ένα πρόβλημα βελτιστοποίησης.
- 11: Σύνδεσμοι για τα θέματα του μαθηματικού διαγωνισμού Math Open at Andover (MOAA) για μαθητές Γυμνασίου, από το 2018 έως το 2023.
- 12: Δύο αλγεβρικές ανισότητες προς απόδειξη για θετικούς αριθμούς a, b, c με άθροισμα 1.
- 13: Ένα πρόβλημα Θεωρίας Αριθμών: αναζητούνται ζεύγη πρώτων αριθμών p, q που ικανοποιούν μια δοσμένη εξίσωση.
- 19: Ογδόντα εκδρομείς, πέντε χωριά και υποχρεωτικές επισκέψεις: βρείτε τις πρώτες επιλογές τους και ποιο χωριό συνεπάγεται επίσκεψη σε άλλο.
- 20: Θέματα και απαντήσεις του διαγωνισμού «Μικρός Ευκλείδης» της ΕΜΕ Θεσσαλονίκης για την Ε΄ και τη ΣΤ΄ Δημοτικού, από το 1993 έως το 2015.
- 22: Συλλογή 119 προβλημάτων από τα τεύχη 439–450 του Mathematics and Youth, με εκφωνήσεις στα αγγλικά, χωρίς λύσεις.
- 23: Ποιο είναι το ψηφίο των μονάδων του ακέραιου μέρους μιας παράστασης με δυνάμεις του 15+√220; Ερώτηση πολλαπλής επιλογής.
- 24: Συλλογή 128 προβλημάτων από τα τεύχη 403–414 του Mathematics and Youth, με εκφωνήσεις στα αγγλικά, χωρίς λύσεις.
