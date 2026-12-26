# pn1 group C: posts 34–49

## 34 — Διαδοχικοί πρώτοι με διαφορά 1
OLD:
```
μονοί</strong>.Υπάρχει, όμως,
```
NEW:
```
μονοί</strong>. Υπάρχει, όμως,
```
Evidence: Missing space.

OLD:
```
<strong data-end="458" data-start="435">πάντα ζυγός αριθμός</strong>.</div>
```
NEW:
```
<strong data-end="458" data-start="435">πάντα ζυγός αριθμός</strong>. Ο λόγος είναι απλός: δύο ακέραιοι που διαφέρουν κατά 1 είναι ο ένας ζυγός και ο άλλος μονός, και ο μόνος ζυγός πρώτος είναι το 2.</div>
```
Evidence: Elementary: one of n, n+1 is even; the only even prime is 2. Picture: the 25 primes below 100, all correct.

## 35 — Heath-Brown–Moroz
OLD:
```
των ρητών σημεία με μέγιστο ύψος \(H\) στην κυβική επιφάνεια:
```
NEW:
```
των ρητών σημείων με ύψος το πολύ \(H\) στην κυβική επιφάνεια:
```
Evidence: Grammar; the height is at most H (paper: «x_i ≤ H»).

OLD:
```
τέτοιων σημείων με \(X_i \le H\), \(\gcd(X_0,X_1,X_2,X_3)=1\), τότε:
```
NEW:
```
τέτοιων σημείων με <strong>θετικούς</strong> ακέραιους \(X_i \le H\) και \(\gcd(X_0,X_1,X_2,X_3)=1\), τότε:
```
Evidence: Heath-Brown & Moroz (PDF at ora.ox.ac.uk, uuid c0ac6ad5-577c-49a7-acdd-72b7f5865cb2): «N(H) = #{x ∈ N^4 : x0^3 = x1x2x3, x primitive, xi ≤ H}», and «This surface contains the lines X0 = Xi = 0 … which we shall exclude». With zeros allowed, (0,0,b,c) alone gives a multiple of H² points, so the formula would be false. Formula itself: «N(H) = H(log H)^6/(4×6!) ∏σ_p + O(H(log H)^5)», same as the post.

OLD:
```
$$
C \approx 0.00131764115\ldots
$$
```
NEW:
```
$$
C = 0.00131764115\ldots
$$
```
Evidence: «≈» together with «…» is inconsistent. mpmath: 0.0013176411548531781098…; OEIS A118228 the same.

OLD:
```
σημείων σε κυβικές επιφάνειες :contentReference[oaicite:1]{index=1}.
```
NEW:
```
σημείων στην παραπάνω κυβική επιφάνεια (<em>Mathematical Proceedings of the Cambridge Philosophical Society</em>, 1999).
```
Evidence: AI residue. OEIS A118228: «Mathematical Proceedings of the Cambridge Philosophical Society, Vol. 125, No. 3 (1999), pp. 385 - 395».

OLD:
```
Η ακριβής της τιμή (OEIS A118228) είναι περίπου 0.00131764115 :contentReference[oaicite:2]{index=2}.
```
NEW:
```
Τα δεκαδικά ψηφία της υπάρχουν στην OEIS (ακολουθία A118228).
```
Evidence: AI residue; «ακριβής τιμή … περίπου» contradicts itself. OEIS A118228: «Decimal expansion of the Heath-Brown-Moroz constant».

OLD:
```
N(H) = C \cdot \frac{H (\log H)^6}{4 \cdot 6!} \;+\; O\bigl(H (\log H)^5\bigr)
```
NEW:
```
\begin{aligned}
N(H) &= C \cdot \frac{H (\log H)^6}{4 \cdot 6!}\\
&\quad + O\bigl(H (\log H)^5\bigr)
\end{aligned}
```
Evidence: Rendered in Chromium at 390 px: 402 px wide, so split in two lines; content unchanged.

## 36 — Stephens
OLD:
```
C_{S} = \prod_{p\ \text{πρώτος}} \left(1 - \frac{p}{p^3 - 1}\right)
\approx 0.5759599688929454\ldots
```
NEW:
```
\begin{aligned}
C_{S} &= \prod_{p\ \text{πρώτος}} \left(1 - \frac{p}{p^3 - 1}\right)\\
&= 0.5759599688929454\ldots
\end{aligned}
```
Evidence: Rendered in Chromium at 390 px: 499 px wide, so split in two lines. mpmath: 0.57595996889294543964…; OEIS A065478 the same.

OLD:
```
(C<sub>S</sub>) εκφράζει την πυκνότητα ενός συγκεκριμένου υποσυνόλου πρώτων αριθμών:
το σετ T(a, b), όπου a και b είναι δύο ακέραιοι τέτοιοι ώστε να μην ισχύει ποτέ a<sup>m</sup> b<sup>n</sup> = 1
εκτός από τις trivial περιπτώσεις με m=n=0. </p>
```
NEW:
```
(C<sub>S</sub>) εμφανίζεται στην πυκνότητα ενός συνόλου πρώτων αριθμών. Παίρνουμε δύο μη μηδενικούς ακεραίους a και b, τέτοιους ώστε a<sup>m</sup> b<sup>n</sup> ≠ 1 για όλους τους ακεραίους m, n, εκτός από την περίπτωση m = n = 0.</p>
```
Evidence: MathWorld StephensConstant: «Let [a] and [b] be nonzero integers such that [a^m b^n ≠ 1] for every pair of integers [m] and [n] other than [(0,0)]. Let [T(a,b)] be the set of primes [p] for which [p | a^k − b] for some nonnegative integer [k]». The density is a rational multiple of C_S, not C_S.

OLD:
```
Αντίστοιχοι πρώτοι χωρίζουν ακέραια της μορφής a<sup>k</sup> − b για κάποιο k.
```
NEW:
```
Το σύνολο T(a, b) περιέχει τους πρώτους p που <strong>διαιρούν</strong> έναν αριθμό της μορφής a<sup>k</sup> − b, για κάποιον ακέραιο k ≥ 0. Για παράδειγμα, ο 11 ανήκει στο T(2, 3), επειδή 2<sup>8</sup> − 3 = 253 = 11 · 23.
```
Evidence: Mistranslation. Same MathWorld definition. python: 2**8-3 = 253 = 11*23.

OLD:
```
καθώς η πυκνότητα του T(a,b) αποδεικνύεται (υπό
την υπόθεση της γενικευμένης Riemann) ότι είναι <em>ρητός πολλαπλασιαστής</em> της αντίστοιχης Artin-πυκνότητας.
```
NEW:
```
που εμφανίζεται σε ένα συγγενικό πρόβλημα για πρώτους. Οι Moree και Stevenhagen (2000) έδειξαν, με την υπόθεση της γενικευμένης εικασίας του Riemann, ότι η πυκνότητα του T(a, b) είναι <em>θετικός ρητός επί</em> C<sub>S</sub>. Μέσα στο 2026 ανακοινώθηκαν αποδείξεις και αυτής της εικασίας, αλλά η αξιολόγησή τους συνεχίζεται.
```
Evidence: arXiv math/9912250 (Moree–Stevenhagen): «under assumption of the generalized Riemann hypothesis (GRH), this density exists and equals a positive rational multiple of the universal constant S=\prod_{p prime}(1-p/(p^3-1))»: a multiple of the Stephens constant, not of an Artin density. MathWorld ExtendedRiemannHypothesis (Dec 2026): «Alpöge (2026b) … announced a proof of the extended Riemann hypothesis for arbitrary number fields … OpenAI (2026) claimed the result for every number field».

OLD:
```
Ο Stephens την πρότεινε το 1976 στο πλαίσιο μελέτης δευτέρων-τάξεων γραμμικών αναδρομών ([Stephens, 1976]).
```
NEW:
```
Ο Stephens είχε μελετήσει το 1976 μια ειδική περίπτωση, σε εργασία για τους πρώτους διαιρέτες γραμμικών αναδρομών δεύτερης τάξης.
```
Evidence: MathWorld: «extending the restricted case studied by Stephens (1976)». OEIS A065478: «P. J. Stephens, Prime divisors of second-order linear recurrences. I, Journal of Number Theory, Vol. 8, No. 3 (1976)».

OLD:
```
<strong><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+Artin+constant&amp;bbid=7136655045781905113&amp;bpid=2052216366919034823" target="_blank">Artin constant</a></strong>
```
NEW:
```
<strong>σταθερά του Artin</strong>
```
Evidence: English left in the Greek text (google link).

## 37 — Σπείρα του Sacks
OLD:
```
 πρότεινε μια εντυπωσιακή απεικόνιση: βάζουμε τους μη αρνητικούς ακεραίους πάνω σε <strong data-end="210" data-start="187">σπείρα του Αρχιμήδη</strong> και σχεδιάζουμε για κάθε αριθμό έναν δίσκο με διάμετρο
```
NEW:
```
 επινόησε μια απεικόνιση των αριθμών: βάζουμε τους μη αρνητικούς ακεραίους πάνω σε <strong data-end="210" data-start="187">σπείρα του Αρχιμήδη</strong>. Σε μια παραλλαγή της, αυτή που δείχνει η εικόνα, σχεδιάζουμε για κάθε θετικό ακέραιο έναν δίσκο με διάμετρο
```
Evidence: fr.wikipedia «Spirale de Sacks»: «créée par Robert Sacks en 1994»; section «Spirale du nombre de diviseurs»: «une autre façon … est de tracer au-dessus de chaque nombre … un disque de diamètre égal à son nombre de diviseurs». The disks are a variant, not the 1994 definition. 0 has no finite d(n).

OLD:
```
&nbsp;(πόλωση: ακτίνα ανάλογη της γωνίας).
```
NEW:
```
. Η απόσταση του \(n\) από το κέντρο είναι \(\sqrt n\) και κάθε πλήρης στροφή τελειώνει σε τέλειο τετράγωνο.
```
Evidence: «πόλωση» is a mistranslation (polar). numberspiral.com: «The trick is to arrange the spiral so all the perfect squares (1, 4, 9, 16, etc.) line up in a row on the right side»; fr.wikipedia: r = √n, a = √n (a in rotations).

OLD:
```
<strong data-end="1056" data-start="1032">Κόμβοι συνθετότητας:</strong> τετράγωνα, κυβικά κ.λπ. δίνουν μεγαλύτερους δίσκους και σχηματίζουν εμφανείς «κόμπους».
```
NEW:
```
<strong data-end="1056" data-start="1032">Μεγάλοι δίσκοι:</strong> οι αριθμοί με πολλούς διαιρέτες ξεχωρίζουν ως μεγαλύτερες κουκκίδες. Τα τέλεια τετράγωνα βρίσκονται όλα στην οριζόντια ημιευθεία δεξιά από το κέντρο.
```
Evidence: Squares/cubes need not have many divisors: d(25)=3, d(27)=4. Squares on the right ray: numberspiral.com, quoted above.

OLD:
```
«σύνθετοι» αριθμοί (τετράγωνα, υψηλά σύνθετοι)
```
NEW:
```
αριθμοί με πολλούς διαιρέτες (π.χ. το 60, που έχει 12 διαιρέτες)
```
Evidence: Squares such as 25 or 49 have only 3 divisors; sympy divisor_count(60)=12.

OLD:
```
που είναι γνωστό ότι παράγουν πολλούς πρώτους.
```
NEW:
```
που δίνουν πολλούς πρώτους, όπως το \(n^2+n+41\) του Euler.
```
Evidence: numberspiral.com: «Numbers on the marked curve are of the form x2+x+41, the famous prime-generating formula discovered by Euler in 1772».

OLD:
```
<p data-end="1386" data-start="1326">Διάλεξε παραμέτρους <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo separator="true">,</mo><mi>b</mi></mrow><annotation encoding="application/x-tex">a,b</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">a</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord mathnormal">b</span></span></span></span> για τη σπείρα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>r</mi><mo>=</mo><mi>a</mi><mo>+</mo><mi>b</mi><mi>θ</mi></mrow><annotation encoding="application/x-tex">r=a+b\theta</annotation></semantics></math></span></span>.</p>
```
NEW:
```
<p data-end="1386" data-start="1326">Διάλεξε πόσους αριθμούς θα σχεδιάσεις, π.χ. ως το \(N=10000\).</p>
```
Evidence: Free parameters a, b do not give the Sacks spiral (see next edit).

OLD:
```
<p data-end="1514" data-start="1390">Για κάθε <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>=</mo><mn>1</mn><mo separator="true">,</mo><mn>2</mn><mo separator="true">,</mo><mo>…</mo><mo separator="true">,</mo><mi>N</mi></mrow><annotation encoding="application/x-tex">n=1,2,\dots,N</annotation></semantics></math></span></span>, δώσε γωνία <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>θ</mi><mi>n</mi></msub><mo>=</mo><mi>n</mi><mtext> </mtext><mi mathvariant="normal">Δ</mi><mi>θ</mi></mrow><annotation encoding="application/x-tex">\theta_n = n\,\Delta\theta</annotation></semantics></math></span></span>&nbsp;(σταθερό «βηματάκι») και ακτίνα <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msub><mi>r</mi><mi>n</mi></msub><mo>=</mo><mi>a</mi><mo>+</mo><mi>b</mi><msub><mi>θ</mi><mi>n.</mi></msub></mrow></semantics></math></span></span></p>
```
NEW:
```
<p data-end="1514" data-start="1390">Για κάθε \(n=1,2,\dots,N\), πάρε γωνία \(\theta_n = 2\pi\sqrt n\) και ακτίνα \(r_n=\sqrt n\). Η γωνία <strong>δεν</strong> αυξάνει με σταθερό βήμα: έτσι ο \(n=k^2\) βρίσκεται ακριβώς μετά από \(k\) στροφές.</p>
```
Evidence: ERROR in the construction: equal angular steps θ_n = nΔθ do not produce the Sacks spiral. fr.wikipedia, «Construction»: «La position de chaque entier est représentée par les coordonnées polaires suivantes : r = √n, a = √n où a représente un nombre de rotations». Then θ(k²)=2πk.

OLD:
```
<blockquote data-end="1959" data-start="1791">
<p data-end="1959" data-start="1793" style="text-align: justify;"><strong data-end="1825" data-start="1793">Alt-text για προσβασιμότητα:</strong> «Κυανή σπείρα με χιλιάδες τελείες διαφορετικού μεγέθους· οι μικρές τελείες (πρώτοι) σχηματίζουν καμπύλες/ακτίνες γύρω από το κέντρο».</p>
</blockquote>
```
NEW:
```

```
Evidence: AI residue («Alt-text για προσβασιμότητα»).

OLD:
```
 και για <strong data-end="2273" data-start="2250"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=visual+explorations+examples&amp;bbid=7136655045781905113&amp;bpid=3392819228980812558" target="_blank">visual explorations</a></strong>
```
NEW:
```
 και για οπτικές εξερευνήσεις
```
Evidence: English left (visual explorations).

OLD:
```
<p data-end="2385" data-start="2302">Robert Sacks, 1994. Εισαγωγικό υλικό/παρουσίαση: <em data-end="2382" data-start="2351"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Spirals,+Ellipses,+and+Primes+presentation+Robert+Sacks&amp;bbid=7136655045781905113&amp;bpid=3392819228980812558" target="_blank">Spirals, Ellipses, and Primes</a></em>.</p>
```
NEW:
```
<p data-end="2385" data-start="2302">Ο ιστότοπος του Robert Sacks: <a href="https://www.numberspiral.com/" rel="noopener" target="_blank">numberspiral.com</a></p>
```
Evidence: The presentation title «Spirals, Ellipses, and Primes» could not be found (WebSearch). numberspiral.com is alive: «Copyright © 2003, 2007 Robert Sacks».

OLD:
```
Ενδεικτικό link παρουσίασης: <a class="decorated-link" data-end="2445" data-start="2417" href="https://tinyurl.com/yxemwsxn" rel="noopener" target="_new">https://tinyurl.com/yxemwsxn</a>
```
NEW:
```
Γαλλική Βικιπαίδεια: <a class="decorated-link" href="https://fr.wikipedia.org/wiki/Spirale_de_Sacks" rel="noopener" target="_blank">Spirale de Sacks</a>
```
Evidence: The short link redirects to https://fr.wikipedia.org/wiki/Spirale_de_Sacks (curl, 200); it is not a presentation.

OLD:
```
κλίμακωσε π.χ.
```
NEW:
```
κλιμάκωσε π.χ.
```
Evidence: Accent.

OLD:
```
παρόμοιες με τα «διαγώνια» της
```
NEW:
```
παρόμοιες με τις διαγώνιες της
```
Evidence: Language.

OLD:
```
</span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord mathnormal">n</span></span></span></span> σχεδιάζουμε
```
NEW:
```
</span></span> σχεδιάζουμε
```
Evidence: Leftover KaTeX copy: the n is shown twice.

## 38 — American flag prime
OLD:
```
, η εικόνα «ζωντανεύει». <span data-state="closed"><span class="ms-1 inline-flex max-w-full items-center relative top-[-0.094rem] animate-[show_150ms_ease-in]" data-testid="webpage-citation-pill"><a alt="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/?utm_source=chatgpt.com" class="flex h-4.5 overflow-hidden rounded-xl px-2 text-[9px] font-medium text-token-text-secondary! bg-[#F4F4F4]! dark:bg-[#303030]! transition-colors duration-150 ease-in-out" href="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/?utm_source=chatgpt.com" rel="noopener" target="_blank"><span class="relative start-0 bottom-0 flex h-full w-full items-center">johndcook.com</span></a>.</span></span>
```
NEW:
```
, η εικόνα «ζωντανεύει».
```
Evidence: ChatGPT citation residue (utm_source=chatgpt.com).

OLD:
```
<p data-end="471" data-start="59" style="text-align: justify;"><span data-state="closed"><span class="ms-1 inline-flex max-w-full items-center relative top-[-0.094rem] animate-[show_150ms_ease-in]" data-testid="webpage-citation-pill"><a alt="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/?utm_source=chatgpt.com" class="flex h-4.5 overflow-hidden rounded-xl px-2 text-[9px] font-medium text-token-text-secondary! bg-[#F4F4F4]! dark:bg-[#303030]! transition-colors duration-150 ease-in-out" href="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/?utm_source=chatgpt.com" rel="noopener" target="_blank"><span class="relative start-0 bottom-0 flex h-full w-full items-center"><span></span></span></a></span></span></p>
```
NEW:
```

```
Evidence: Empty paragraph with only a chatgpt.com citation pill.

OLD:
```
 για να προκύψει πρώτος αριθμός. <span data-state="closed"><span class="ms-1 inline-flex max-w-full items-center relative top-[-0.094rem] animate-[show_150ms_ease-in]" data-testid="webpage-citation-pill"><a alt="https://www.tandfonline.com/doi/pdf/10.1080/10724117.2021.1910445?utm_source=chatgpt.com" class="flex h-4.5 overflow-hidden rounded-xl px-2 text-[9px] font-medium text-token-text-secondary! bg-[#F4F4F4]! dark:bg-[#303030]! transition-colors duration-150 ease-in-out" href="https://www.tandfonline.com/doi/pdf/10.1080/10724117.2021.1910445?utm_source=chatgpt.com" rel="noopener" target="_blank"><span class="relative start-0 bottom-0 flex h-full w-full items-center">Taylor &amp; Francis Online</span></a></span></span><span data-state="closed"><span class="ms-1 inline-flex max-w-full items-center relative top-[-0.094rem] animate-[show_150ms_ease-in]" data-testid="webpage-citation-pill"><a alt="https://vadim.sdsu.edu/MH-usa-prime-v2.pdf?utm_source=chatgpt.com" class="flex h-4.5 overflow-hidden rounded-xl px-2 text-[9px] font-medium text-token-text-secondary! bg-[#F4F4F4]! dark:bg-[#303030]! transition-colors duration-150 ease-in-out" href="https://vadim.sdsu.edu/MH-usa-prime-v2.pdf?utm_source=chatgpt.com" rel="noopener" target="_blank"><span class="relative start-0 bottom-0 flex h-full w-full items-center">vadim.sdsu.edu</span></a></span></span>
```
NEW:
```
 για να προκύψει πρώτος αριθμός. Ο έλεγχος έγινε με το τεστ Baillie–PSW, που δίνει «πιθανό πρώτο», και ο Robert Baillie επιβεβαίωσε με το PARI/GP ότι ο αριθμός είναι πράγματι πρώτος.
```
Evidence: ChatGPT citation residue (utm_source=chatgpt.com). Added from the PDF: «This test only certifies that this number is a probable prime … However, this number is indeed prime, as was kindly confirmed by Robert Baillie using the PARI/GP software»; «twenty potential locations … only four out of these twenty changes were necessary».

OLD:
```
λίγα 9</strong> ακριβώς λόγω των παραπάνω «λεπτών» αλλαγών που εξασφαλίζουν την πρωτότητα. <span data-state="closed"><span class="ms-1 inline-flex max-w-full items-center relative top-[-0.094rem] animate-[show_150ms_ease-in]" data-testid="webpage-citation-pill"><a alt="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/?utm_source=chatgpt.com" class="flex h-4.5 overflow-hidden rounded-xl px-2 text-[9px] font-medium text-token-text-secondary! bg-[#F4F4F4]! dark:bg-[#303030]! transition-colors duration-150 ease-in-out" href="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/?utm_source=chatgpt.com" rel="noopener" target="_blank"><span class="relative start-0 bottom-0 flex h-full w-full items-center"><span class="flex h-4 w-full items-center justify-between"><span class="max-w-full grow truncate overflow-hidden text-center">johndcook.com</span><span class="-me-1 flex h-full items-center rounded-full px-1 text-[#8F8F8F]">+1</span></span></span></a></span></span>
```
NEW:
```
λίγα 9</strong>. Είναι τα τέσσερα 9 από τις παραπάνω αλλαγές.
```
Evidence: ChatGPT citation residue (utm_source=chatgpt.com). Cook says only «there are a few 9’s»; the reason is in Ponomarenko’s text. Count of 9 in the number: 4.

OLD:
```
 και ξαναδοκιμάστε μέχρι να πετύχειτε πρωτότητα. <span data-state="closed"><span class="ms-1 inline-flex max-w-full items-center relative top-[-0.094rem] animate-[show_150ms_ease-in]" data-testid="webpage-citation-pill"><a alt="https://vadim.sdsu.edu/MH-usa-prime-v2.pdf?utm_source=chatgpt.com" class="flex h-4.5 overflow-hidden rounded-xl px-2 text-[9px] font-medium text-token-text-secondary! bg-[#F4F4F4]! dark:bg-[#303030]! transition-colors duration-150 ease-in-out" href="https://vadim.sdsu.edu/MH-usa-prime-v2.pdf?utm_source=chatgpt.com" rel="noopener" target="_blank"><span class="relative start-0 bottom-0 flex h-full w-full items-center">vadim.sdsu.edu</span></a></span></span>
```
NEW:
```
 και ξαναδοκιμάστε μέχρι να πετύχετε πρωτότητα.
```
Evidence: ChatGPT citation residue (utm_source=chatgpt.com). Typo πετύχειτε.

OLD:
```
 (μεθοδολογία και το «United States of America prime»). <span data-state="closed"><span class="ms-1 inline-flex max-w-full items-center relative top-[-0.094rem] animate-[show_150ms_ease-in]" data-testid="webpage-citation-pill"><a alt="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/?utm_source=chatgpt.com" class="flex h-4.5 overflow-hidden rounded-xl px-2 text-[9px] font-medium text-token-text-secondary! bg-[#F4F4F4]! dark:bg-[#303030]! transition-colors duration-150 ease-in-out" href="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/?utm_source=chatgpt.com" rel="noopener" target="_blank"><span class="relative start-0 bottom-0 flex h-full w-full items-center">johndcook.com</span></a></span></span><span data-state="closed"><span class="ms-1 inline-flex max-w-full items-center relative top-[-0.094rem] animate-[show_150ms_ease-in]" data-testid="webpage-citation-pill"><a alt="https://www.tandfonline.com/doi/pdf/10.1080/10724117.2021.1910445?utm_source=chatgpt.com" class="flex h-4.5 overflow-hidden rounded-xl px-2 text-[9px] font-medium text-token-text-secondary! bg-[#F4F4F4]! dark:bg-[#303030]! transition-colors duration-150 ease-in-out" href="https://www.tandfonline.com/doi/pdf/10.1080/10724117.2021.1910445?utm_source=chatgpt.com" rel="noopener" target="_blank"><span class="relative start-0 bottom-0 flex h-full w-full items-center">Taylor &amp; Francis Online</span></a></span></span>
```
NEW:
```
 (μεθοδολογία και το «United States of America prime»). <a href="https://www.johndcook.com/blog/2025/08/15/american-flag-prime/" rel="noopener" target="_blank">johndcook.com</a>, <a href="https://vadim.sdsu.edu/MH-usa-prime-v2.pdf" rel="noopener" target="_blank">vadim.sdsu.edu (PDF)</a>
```
Evidence: ChatGPT citation residue (utm_source=chatgpt.com). Both plain links alive (curl 200).

OLD:
```
έναν πρώτο αριθμό χιλιάδων ψηφίων που, όταν στοιχιστεί σε γραμμές, δίνει
```
NEW:
```
έναν πρώτο αριθμό με 5.382 ψηφία που, όταν στοιχιστεί σε 39 γραμμές των 138 ψηφίων, δίνει
```
Evidence: Digits extracted from vadim.sdsu.edu/MH-usa-prime-v2.pdf by python: 39 lines × 138 = 5382 digits (2307 ones, 2262 threes, 809 eights, 4 nines); gmpy2 strong PRP base 2: True.

OLD:
```
Ο μαθηματικός <strong data-end="541"
```
NEW:
```
Τον Απρίλιο του 2021 ο μαθηματικός <strong data-end="541"
```
Evidence: johndcook.com: «The United States of America Prime. Vadim Ponomarenko. Math Horizons, Vol. 28, No. 4 (April 2021)».

OLD:
```
Πρόσφατα, ο <strong data-end="1131"
```
NEW:
```
Τον Αύγουστο του 2025 ο <strong data-end="1131"
```
Evidence: Post date at johndcook.com: 15 August 2025.

OLD:
```
<strong data-end="2116" data-start="2079">πρωτοβάθμιους ελέγχους πρωτότητας</strong>
```
NEW:
```
<strong data-end="2116" data-start="2079">ελέγχους πρωτότητας</strong>
```
Evidence: «πρωτοβάθμιους ελέγχους» has no meaning here.

OLD:
```
με τον σωστό καμβά από γραμμές
```
NEW:
```
με τον σωστό αριθμό ψηφίων ανά γραμμή
```
Evidence: Clumsy wording; 138 digits per line.

## 39 — Σπείρα Ulam με χρώματα
OLD:
```
φαίνονται οι <strong data-end="714" data-start="691">1000 πρώτοι αριθμοί</strong>, σε δύο κατηγορίες:
```
NEW:
```
φαίνονται οι <strong data-end="714" data-start="691">400 μικρότεροι πρώτοι αριθμοί</strong>, από το 2 ως το 2741. Η μπλε κουκκίδα είναι το 2, που βρίσκεται δίπλα στο κέντρο. Οι υπόλοιποι χωρίζονται σε δύο κατηγορίες:
```
Evidence: Image decoded by script (pn1C_dec.py): 195 red + 204 black dots + 1 blue on a 12.6 px grid; with 1 in the centre all 399 red/black dots fall on primes, largest 2741. sympy: primepi(2741)=400; the 1000th prime is 7919.

OLD:
```
<span style="text-align: left;">1</span></b>
```
NEW:
```
<span style="text-align: left;">3</span></b> (204 μαύρες κουκκίδες)
```
Evidence: Colours were interchanged: decoded picture has all 204 black dots ≡ 3 (mod 4) and all 195 red dots ≡ 1 (mod 4).

OLD:
```
text-align: left;">3</span></div>
```
NEW:
```
text-align: left;">1</span> (195 κόκκινες κουκκίδες)</div>
```
Evidence: Same decoding: red = 4n+1.

OLD:
```
Το μοτίβο που προκύπτει είναι πλούσιο σε συμμετρίες και αναδεικνύει τη βαθιά σύνδεση των πρώτων αριθμών με τη θεωρία αριθμών και την κατανομή τους στις αριθμητικές προόδους.
```
NEW:
```
Σε αρκετές διαγωνίους οι κουκκίδες πυκνώνουν. Κατά μήκος κάθε διαγωνίου οι αριθμοί δίνονται από τετραγωνικά πολυώνυμα, και μερικά από αυτά δίνουν πρώτους πιο συχνά από άλλα. Οι δύο κατηγορίες έχουν εδώ σχεδόν το ίδιο πλήθος: σύμφωνα με το θεώρημα των πρώτων αριθμών για αριθμητικές προόδους, μακροπρόθεσμα μοιράζονται τους πρώτους μισούς-μισούς.
```
Evidence: «πλούσιο σε συμμετρίες» has no basis. Wikipedia raw «Ulam spiral»: «lines in the spiral correspond to quadratic polynomials»; «some polynomials … will be especially rich in primes». 195 vs 204 counted; equal asymptotic share: Dirichlet/PNT for progressions, φ(4)=2.

## 40 — de La Vallée Poussin
OLD:
```
ένας από τους κορυφαίους μαθηματικούς του 19ου και 20ού αιώνα, γνωστός κυρίως
```
NEW:
```
Βέλγος μαθηματικός, γνωστός κυρίως
```
Evidence: Softened hype; Wikipedia: «was a Belgian mathematician. He is best known for proving the prime number theorem».

OLD:
```
για την ανεξάρτητη και ταυτόχρονη με τον
```
NEW:
```
για την απόδειξη, ανεξάρτητα και την ίδια χρονιά με τον
```
Evidence: MacTutor: «in 1896 two mathematicians independently proved the result, namely Hadamard and Vallée Poussin».

OLD:
```
</a> απόδειξη του <strong>Θεωρήματος των Πρώτων Αριθμών</strong> το 1896.
```
NEW:
```
</a>, του <strong>Θεωρήματος των Πρώτων Αριθμών</strong> το 1896.
```
Evidence: Continuation of the previous edit.

OLD:
```
ξεκίνησε τις σπουδές του στη μηχανική στο Καθολικό Πανεπιστήμιο του Λέουβεν, όπου ολοκλήρωσε το πτυχίο του το 1890.
```
NEW:
```
σπούδασε πρώτα μηχανικός στο Καθολικό Πανεπιστήμιο του Λέουβεν.
```
Evidence: 1890 is the year of the doctorate, not of the engineering degree. fr.wikipedia raw: «obtient un diplôme d’ingénieur ; ensuite … obtient son doctorat en sciences mathématiques et physiques en 1890»; nl.wikipedia: «promoveerde in 1890».

OLD:
```
τον ώθησε στην απόκτηση διδακτορικού στις Φυσικές Επιστήμες και τα Μαθηματικά υπό
```
NEW:
```
τον οδήγησε σε διδακτορικό στα μαθηματικά και τη φυσική, το 1890, υπό
```
Evidence: Same sources.

OLD:
```
Παράλληλα, σπούδασε για λίγο στο Παρίσι με καταξιωμένους μαθηματικούς όπως ο <a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=Camille+Jordan+mathematician&amp;bbid=7136655045781905113&amp;bpid=318893763311669699" target="_blank">Camille Jordan</a> και ο Henri Poincaré, ενώ έκανε σπουδές και στο Βερολίνο, αποκτώντας ευρεία και πολυδιάστατη ακαδημαϊκή βάση.
```
NEW:
```
Μετά το διδακτορικό παρακολούθησε στο Παρίσι (1892–1893) μαθήματα των Camille Jordan, Henri Poincaré και Émile Picard, και την επόμενη χρονιά στο Βερολίνο μαθήματα των Schwarz, Frobenius και Fuchs.
```
Evidence: Not «παράλληλα». fr.wikipedia raw: «Pendant le second semestre de l'année académique 1892-1893 … il suit à Paris les cours de Camille Jordan, Henri Poincaré et Émile Picard. Et, l'année suivante, c’est à Berlin qu'il suit ceux de Hermann Schwarz, Ferdinand Frobenius et Lazarus Fuchs».

OLD:
```
Το Θεώρημα των Πρώτων Αριθμών καθορίζει την ασυμπτωτική κατανομή των πρώτων αριθμών μεταξύ των φυσικών αριθμών. 
Η απόδειξη που παρείχε ο La Vallée Poussin επιβεβαίωσε μια θεμελιώδη υπόθεση της θεωρίας αριθμών, υποστηρίζοντας ότι οι πρώτοι αριθμοί κατανέμονται με συγκεκριμένο μοτίβο που έχει επιπτώσεις ακόμη και στη σύγχρονη κρυπτογραφία. 
Η δουλειά του ενίσχυσε σημαντικά το πεδίο της μαθηματικής ανάλυσης και της θεωρίας αριθμών.
```
NEW:
```
Το Θεώρημα των Πρώτων Αριθμών περιγράφει πόσο πυκνοί είναι οι πρώτοι. Αν \(\pi(x)\) είναι το πλήθος των πρώτων που δεν ξεπερνούν το \(x\), τότε για μεγάλα \(x\)
\[
\pi(x)\sim\frac{x}{\ln x},
\]
δηλαδή ο λόγος των δύο ποσοτήτων τείνει στο 1. Η σχέση αυτή είχε διατυπωθεί ως εικασία από τον 18ο αιώνα. Οι αποδείξεις του 1896 στηρίχθηκαν στη μιγαδική ανάλυση και στη συνάρτηση ζήτα του Riemann.
```
Evidence: The theorem was never stated and «συγκεκριμένο μοτίβο … κρυπτογραφία» is empty. MacTutor: «π(x), the number of primes ≤ x, tends to x/log_e x … had been conjectured in the 18th century … the necessary tools in complex analysis had not been developed until that time».

OLD:
```
Marie Caroline Frédérique Joséphine Dhanis
```
NEW:
```
Marie Frédérique Dhanis
```
Evidence: fr.wikipedia raw: «Le 19 avril 1900, il épouse Marie Frédérique Dhanis à Bruxelles». The longer form was not found.

OLD:
```
το 1916, ένα από τα πιο σημαντικά γαλλικά βραβεία στα μαθηματικά, για εξαιρετική εργασία στην ανάλυση και τη θεωρία πολυωνύμων.
```
NEW:
```
για το 1916, βραβείο της Ακαδημίας Επιστημών του Παρισιού.
```
Evidence: Wikipedia: «awarded the Prix Poncelet for 1916» (Comptes Rendus, 18 Dec 1916, p. 791). The stated reason and the ranking have no source.

OLD:
```
και έλαβε διακεκριμένες τιμητικές διακρίσεις από πανεπιστήμια σε όλο τον κόσμο.
```
NEW:
```
(για τις περιόδους 1894–1903 και 1914–1923) και ανακηρύχθηκε επίτιμος διδάκτορας στα πανεπιστήμια του Παρισιού, του Τορόντο, του Στρασβούργου και του Όσλο.
```
Evidence: Wikipedia raw: «in 1905 was awarded the Decennial Prize for Pure Mathematics 1894–1903. He was awarded this prize a second time in 1924 for his work during 1914–23»; «Doctor Honoris Causa of the Universities of Paris, Toronto, Strasbourg, and Oslo».

OLD:
```
, αναγνωρίζοντας την τεράστια συμβολή του στα μαθηματικά και την επιστήμη.
```
NEW:
```
, στον εορτασμό για τα 35 χρόνια του στην έδρα του Λέουβεν.
```
Evidence: MacTutor: «In 1928, when he had held the chair at Louvain for 35 years, the King of Belgium conferred the title Baron on Vallée Poussin at the celebrations for this event».

OLD:
```
μεταλλειολογίας
```
NEW:
```
ορυκτολογίας
```
Evidence: MacTutor: «professor of mineralogy and geology».

## 41 — 82…1 (γενίκευση)
OLD:
```
ενώ ο \(C(82)\) είναι πρώτος — το μικρότερο γνωστό τέτοιο \(n\).
```
NEW:
```
ενώ ο \(C(82)\) είναι πρώτος. Άρα το 82 είναι το <strong>μικρότερο</strong> τέτοιο \(n\). Το επόμενο που γνωρίζουμε είναι το \(n=37765\): δίνει αριθμό με 177.719 ψηφία, ο οποίος έχει περάσει ισχυρούς ελέγχους, αλλά δεν έχει αποδειχθεί ότι είναι πρώτος.
```
Evidence: «μικρότερο γνωστό» is too weak: python/gmpy2 for n=1..199: only n=82 (155 digits) passes, all n=2..81 composite. OEIS A176024: «82,37765»; «a(2) is 37765 since the 177719-digit number … is (a probable) prime».

## 42 — Fermat και RSA
OLD:
```
ανέπτυξε μία μέθοδο παραγοντοποίησης αριθμών σε πρώτους.
```
NEW:
```
περιέγραψε σε επιστολή του, το 1643, μια μέθοδο παραγοντοποίησης αριθμών.
```
Evidence: fermatattack.secvuln.info: «Fermat described this algorithm originally in a letter in 1643». The method finds two factors, not necessarily primes.

OLD:
```
που χρησιμοποιείται για την ασφαλή επικοινωνία υπολογιστών και εκτυπωτών, στηρίζεται
```
NEW:
```
που χρησιμοποιείται για την ασφαλή επικοινωνία στο διαδίκτυο, στηρίζεται
```
Evidence: RSA is general; printers enter only through the 2022 case.

OLD:
```
Αυτό το γινόμενο λειτουργεί ως <strong data-end="1036" data-start="1016">κλειδί ασφαλείας</strong>.
```
NEW:
```
Αυτό το γινόμενο είναι μέρος του <strong data-end="1036" data-start="1016">δημόσιου κλειδιού</strong>.
```
Evidence: Same site: «The RSA public key contains a composite number (usually called N) that is the product of two primes».

OLD:
```
ανακάλυψε ότι κάποιοι κατασκευαστές εκτυπωτών χρησιμοποιούσαν <strong data-end="1342" data-start="1302">πρώτους αριθμούς με μικρή τυχαιότητα</strong>.
```
NEW:
```
ανακάλυψε ότι ορισμένοι εκτυπωτές της Canon και της Fujifilm δημιουργούσαν κλειδιά RSA με <strong data-end="1342" data-start="1302">δύο πρώτους πολύ κοντά μεταξύ τους</strong>.
```
Evidence: Same site: «I discovered a small number of vulnerable keys that belonged to printers from Canon and Fujifilm … The devices use an underlying cryptographic module from the company Rambus»; CVE-2022-26320.

OLD:
```
Αυτό σημαίνει ότι οι δύο πρώτοι που χρησιμοποιούνται στο RSA είναι πολύ κοντά μεταξύ τους – και τότε η μέθοδος του Fermat γίνεται επικίνδυνα αποτελεσματική!
```
NEW:
```
Το λάθος ήταν σε μια έτοιμη βιβλιοθήκη κρυπτογράφησης της εταιρείας Rambus. Σε τέτοια κλειδιά η μέθοδος του Fermat βρίσκει τους παράγοντες σχεδόν αμέσως. Όταν οι δύο πρώτοι επιλέγονται ανεξάρτητα και τυχαία, αυτό πρακτικά δεν συμβαίνει ποτέ, οπότε το ίδιο το RSA δεν κινδυνεύει.
```
Evidence: Same site: «Is this a weakness in RSA? No, RSA libraries with a correct key generation function are not affected»; «If the primes are generated independently and randomly, then the likelihood of p and q being close is negligible».

OLD:
```
Η μέθοδος είναι πανέξυπνη και πανάρχαια απλή:
```
NEW:
```
Η μέθοδος είναι πολύ απλή:
```
Evidence: «πανάρχαια απλή» makes no sense.

OLD:
```
που είναι το γινόμενο δύο πρώτων.</div>
```
NEW:
```
που είναι το γινόμενο δύο περιττών πρώτων.</div>
```
Evidence: a=(p+q)/2 must be an integer: with p=2 the method fails (n even).

OLD:
```
<strong data-end="1756" data-start="1729">το μικρότερο μεγαλύτερο</strong> από τη&nbsp;
```
NEW:
```
<strong data-end="1756" data-start="1729">ο αμέσως μεγαλύτερος</strong> από τη&nbsp;
```
Evidence: «το μικρότερο μεγαλύτερο» is not Greek.

OLD:
```
Πριν από σχεδόν <strong data-end="363"
```
NEW:
```
Πριν από περίπου <strong data-end="363"
```
Evidence: 2026 − 1643 = 383, already more than 380.

OLD:
```
Ο Fermat έδειξε τη μέθοδό του στον αριθμό:
```
NEW:
```
Ο Fermat έδειξε τη μέθοδό του με τον αριθμό:
```
Evidence: Language. t5k.org/curios/page.php/2027651281.html: Fermat's example. python: sqrt=45029.449…, a=45030 → 49619, 45031 → 139680, 45041 → 1040400=1020²: all correct.

OLD:
```
Η παραγοντοποίηση ολοκληρώθηκε!
```
NEW:
```
Άρα 2.027.651.281 = 44.021 × 46.061, και οι δύο παράγοντες είναι πρώτοι. Χρειάστηκαν μόνο 12 δοκιμές.
```
Evidence: sympy factorint(2027651281) = {44021: 1, 46061: 1}; a = 45030 … 45041 is 12 values.

## 43 — Επαναλαμβανόμενος αριθμός ως τετράγωνο
OLD:
```
<p data-end="1490" data-start="1138">Αυτό σημαίνει ότι το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>k</mi></mrow><annotation encoding="application/x-tex">k</annotation></semantics></math></span></span>&nbsp;θα πρέπει να είναι <strong data-end="1198" data-start="1184">παράγοντας</strong> ενός τέλειου τετραγώνου. Ωστόσο, το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mn>10</mn><mi>n</mi></msup><mo>+</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">10^n + 1</annotation></semantics></math></span></span><strong data-end="1258" data-start="1248"></strong></p><div style="text-align: justify;"><strong data-end="1258" data-start="1248"><strong data-end="1258" data-start="1248">σπάνια</strong> είναι τέλειο τετράγωνο, και οι παράγοντές του δεν έχουν την κατάλληλη μορφή για να ικανοποιήσουν τη σχέση. Αυτό οδηγεί σε έναν ισχυρισμό που θα αποδείξουμε παρακάτω: <strong data-end="1489" data-start="1425">κανένας επαναλαμβανόμενος αριθμός δεν είναι τέλειο τετράγωνο</strong>.</strong></div>
```
NEW:
```
<p style="text-align: justify;">Ας υποθέσουμε ότι ο \(10^n+1\) δεν διαιρείται με το τετράγωνο κανενός πρώτου. Τότε κάθε πρώτος παράγοντάς του πρέπει να υπάρχει και στον \(k\), ώστε ο \(N\) να είναι τετράγωνο. Άρα ο \(k\) θα ήταν πολλαπλάσιος του \(10^n+1\). Αυτό είναι αδύνατο, γιατί ο \(k\) έχει μόνο \(n\) ψηφία και είναι μικρότερος από \(10^n\).</p><p style="text-align: justify;">Επομένως, λύση μπορεί να υπάρχει <strong>μόνο όταν ο \(10^n+1\) διαιρείται με το τετράγωνο κάποιου πρώτου</strong>.</p>
```
Evidence: MAIN CLAIM WAS FALSE («κανένας επαναλαμβανόμενος αριθμός δεν είναι τέλειο τετράγωνο»). OEIS A102567: «13223140496 concatenated with 13223140496 is 1322314049613223140496 = 36363636364^2»; comment «10^k + 1 must be nonsquarefree … otherwise a must be divisible by 10^k + 1, which is impossible».

OLD:
```
<p data-end="1858" data-start="1530">Ας υποθέσουμε ότι υπάρχει κάποιος επαναλαμβανόμενος αριθμός <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>N</mi><mo>=</mo><mi>k</mi><mo stretchy="false">(</mo><msup><mn>10</mn><mi>n</mi></msup><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">N = k(10^n + 1)</annotation></semantics></math></span></span>&nbsp;που είναι τετράγωνο.<br data-end="1633" data-start="1630" />
Για να είναι αυτό δυνατό, το <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mn>10</mn><mi>n</mi></msup><mo>+</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">10^n + 1</annotation></semantics></math></span></span>&nbsp;θα έπρεπε να έχει τέλειους τετραγωνικούς παράγοντες.<br data-end="1730" data-start="1727" />
Ωστόσο, είναι γνωστό από τη θεωρία αριθμών ότι οι αριθμοί της μορφής <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><msup><mn>10</mn><mi>n</mi></msup><mo>+</mo><mn>1</mn></mrow><annotation encoding="application/x-tex">10^n + 1</annotation></semantics></math></span></span>&nbsp;<strong data-end="1835" data-start="1812">δεν είναι τετράγωνα</strong> για <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi><mo>&gt;</mo><mn>0</mn></mrow><annotation encoding="application/x-tex">n &gt; 0</annotation></semantics></math></span></span>, αφού:</p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">(</mo><msup><mn>10</mn><mrow><mi>n</mi><mi mathvariant="normal">/</mi><mn>2</mn></mrow></msup><msup><mo stretchy="false">)</mo><mn>2</mn></msup><mo>&lt;</mo><msup><mn>10</mn><mi>n</mi></msup><mo>+</mo><mn>1</mn><mo>&lt;</mo><mo stretchy="false">(</mo><msup><mn>10</mn><mrow><mi>n</mi><mi mathvariant="normal">/</mi><mn>2</mn></mrow></msup><mo>+</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mn>2</mn></msup><mi mathvariant="normal">.</mi></mrow></semantics></math></span></span></span><p data-end="1961" data-start="1909">Άρα, δεν μπορούμε να έχουμε τέλεια τετραγωνική δομή.</p>
```
NEW:
```
<p style="text-align: justify;">Για \(n=3\) έχουμε \(10^3+1=1001=7\cdot 11\cdot 13\), χωρίς επαναλαμβανόμενο παράγοντα. Άρα κανένας αριθμός όπως ο 234234 ή ο 123123 δεν είναι τετράγωνο. Το ίδιο συμβαίνει για κάθε \(n\) από το 1 ως το 10.</p>
<p>Στο \(n=11\) όμως κάτι αλλάζει:</p>
\[
10^{11}+1=11^2\cdot 826446281 .
\]
<p>Παίρνουμε \(k=4^2\cdot 826446281=13223140496\), που έχει ακριβώς 11 ψηφία. Τότε</p>
\[
\begin{aligned}
N&=1322314049613223140496\\
&=(4\cdot 11\cdot 826446281)^2\\
&=36363636364^2 .
\end{aligned}
\]
<p style="text-align: justify;">Αν στη θέση του 4 βάλουμε 5, 6, 7, 8, 9 ή 10, παίρνουμε άλλες έξι λύσεις με 22 ψηφία. Για παράδειγμα, ο 2066115702520661157025 είναι το τετράγωνο του 45454545455.</p>
```
Evidence: The old «proof» only showed that 10^n+1 is not a square, which is irrelevant. python: 10^n+1 squarefree for n=1..10; 10^11+1 = 11²·23·4093·8779 = 121·826446281; k = 826446281·j² has 11 digits exactly for j=4..10; isqrt checks: 1322314049613223140496 = 36363636364², 2066115702520661157025 = 45454545455². Terms agree with OEIS A102567.

OLD:
```
Δεν υπάρχει κανένας αριθμός όπως 234234 ή 123123&nbsp;που να είναι τετράγωνο κάποιου άλλου αριθμού.
```
NEW:
```
<strong>Ναι, μπορεί</strong>, αλλά ο μικρότερος τέτοιος αριθμός έχει 22 ψηφία: είναι ο 1322314049613223140496. Οι αριθμοί αυτοί είναι μάλιστα άπειροι, γιατί ο \(11^2\) διαιρεί και τους \(10^{33}+1\), \(10^{55}+1\), \(10^{77}+1\) κ.ο.κ.
```
Evidence: Infinite: 10^11 ≡ −1 (mod 121) so 10^(11m) ≡ −1 for odd m, and k = 16·(10^n+1)/121 = 0.1322…·10^n has n digits. python: n=33 gives 132231404958677685950413223140496 twice = 363636363636363636363636363636364².

OLD:
```
Αυτό το πρόβλημα αποτελεί ένα απλό αλλά όμορφο παράδειγμα του πώς μια φαινομενικά απλή ερώτηση μπορεί να οδηγήσει σε κομψές μαθηματικές αποδείξεις.
```
NEW:
```
Όποιος δοκιμάσει μόνο μικρούς αριθμούς θα πιστέψει εύκολα ότι δεν υπάρχει κανένας. Η παραγοντοποίηση του \(10^n+1\) δείχνει πού πρέπει να ψάξει.
```
Evidence: Adapted to the corrected result.

OLD:
```
ένας ακέραιος που μπορεί να γραφτεί ως δύο ίδιες ακολουθίες ψηφίων, π.χ.:
```
NEW:
```
ένας ακέραιος που γράφεται ως δύο ίδιες ακολουθίες ψηφίων στη σειρά, π.χ.:
```
Evidence: Clarity.

## 45 — Παραλλαγές παραγοντικού
OLD:
```
Υπάρχει ένα σύμπαν από «παράγοντες» που δεν θα φανταζόσασταν ότι υπάρχουν.
```
NEW:
```
Υπάρχουν αρκετές παραλλαγές τους.
```
Evidence: «παράγοντες» is the wrong word (factors), and hype.

OLD:
```
(μέχρι το αποτέλεσμα να είναι ≤ 1)
```
NEW:
```
(όσο οι παράγοντες είναι θετικοί)
```
Evidence: Wrong stopping rule: in 9!!! = 9·6·3 the product never becomes ≤ 1. Wikipedia «Double factorial»: n!_(α) = n·(n−α)!_(α) for n > α.

OLD:
```
Ανακαλύφθηκε από τους Sloan και Plouffe και ορίζεται ως:
```
NEW:
```
Οι Sloane και Plouffe (1995) το ορίζουν ως:
```
Evidence: MathWorld Superfactorial: «Sloane and Plouffe (1995) defined the superfactorial by …». Definition, not discovery; name is Sloane.

OLD:
```
10.061.695.744.000
```
NEW:
```
125.411.328.000
```
Evidence: python: product 1!·2!·…·7! = 125411328000; OEIS A000178 «…24883200, 125411328000, …».

OLD:
```
(πάνω από 10 τρισεκατομμύρια!)
```
NEW:
```
(πάνω από 125 δισεκατομμύρια)
```
Evidence: Same computation.

OLD:
```
4️⃣ Υπερπαραγοντικό Ισχύος (H(n))
```
NEW:
```
4️⃣ Hyperfactorial H(n)
```
Evidence: Same Greek name as no. 3; standard name: Wikipedia/MathWorld «hyperfactorial», H(n)=1^1·2^2···n^n. H(3)=108 correct.

OLD:
```
Εκθετικά «εκρηκτικός» αριθμός!
```
NEW:
```
Μεγαλώνει πολύ γρήγορα: H(5) = 86.400.000.
```
Evidence: Wikipedia raw «Hyperfactorial»: 1, 1, 4, 108, 27648, 86400000.

OLD:
```
5️⃣ Πρωταρχικός Παραγοντικός (n#)
```
NEW:
```
5️⃣ Primorial (n#)
```
Evidence: No such Greek term; the post itself explains primorial below.

OLD:
```
«προϊον των πρώτων» (primorial) — σημαντικός
```
NEW:
```
«γινόμενο των πρώτων» (primorial). Είναι χρήσιμο
```
Evidence: Typo/mistranslation of product.

## 46 — 82…1, 155 ψηφία
OLD:
```
<div style="text-align: justify;">82818079787776757473727170696867666564636261605958575655545352515049484746454443424140393837363534333231302928272625242322212019181716151413121110987654321</div>
```
NEW:
```
<div style="word-break: break-all;">82818079787776757473727170696867666564636261605958575655545352515049484746454443424140393837363534333231302928272625242322212019181716151413121110987654321</div>
```
Evidence: Unbroken 155-digit string overflows a phone. Digits generated by script and equal to the post; len=155, sympy isprime=True.

OLD:
```
<li>Μια απίστευτη ιδιότητα που δείχνει πόσο συναρπαστικά μπορεί να είναι τα μαθηματικά!</li>
```
NEW:
```
<li>Αν ξεκινήσουμε από οποιονδήποτε αριθμό από το 2 ως το 81, προκύπτει σύνθετος αριθμός. Το 82 είναι η πρώτη επιτυχία.</li>
```
Evidence: Hype replaced by a fact: gmpy2, n=2..81 all composite; OEIS A176024 starts with 82.

## 47 — FRACTRAN
OLD:
```
\frac{29}{33},\ \frac{77}{29}
```
NEW:
```
\frac{29}{33},$ $\frac{77}{29}
```
Evidence: One inline formula with 14 fractions cannot break on a phone; split in three. List checked against the simulation and Conway–Guy version.

OLD:
```
\frac{1}{17},\ \frac{11}{13}
```
NEW:
```
\frac{1}{17},$ $\frac{11}{13}
```
Evidence: Same.

OLD:
```
(όπως <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mn>2</mn><mo separator="true">,</mo><mn>4</mn><mo separator="true">,</mo><mn>8</mn><mo separator="true">,</mo><mn>16</mn><mo separator="true">,</mo><mo>…</mo></mrow><annotation encoding="application/x-tex">2, 4, 8, 16, \ldots</annotation></semantics></math></span><span aria-hidden="true" class="katex-html"><span class="base"><span class="strut"></span><span class="mord">2</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord">4</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord">8</span><span class="mpunct">,</span><span class="mspace"></span><span class="mord">16</span><span class="mpunct">,</span><span class="mspace"></span><span class="minner">…</span></span></span></span>)
```
NEW:
```
(όπως 4, 8, 32)
```
Evidence: ERROR: 16 = 2⁴ never appears (4 is not prime). Simulation: powers of 2 at steps 19, 69, 280, 707, 2363, 3876 with exponents 2, 3, 5, 7, 11, 13.

OLD:
```
→ που αντιστοιχεί στον πρώτο εκθέτη 2.
```
NEW:
```
→ εκθέτης 2.
```
Evidence: Clarity (4 = 2²).

OLD:
```
την ικανότητα να παράγουν μια άπειρη γκάμα πρώτων αριθμών, ακόμη και εκείνων που κανείς δεν γνωρίζει ακόμη. Υπάρχει κάτι εξαιρετικά μαγικό σε αυτό.»
```
NEW:
```
την ικανότητα να παράγουν άπειρους πρώτους αριθμούς, ακόμη και εκείνους που κανείς δεν γνωρίζει ακόμη. […] Υπάρχει κάτι εξαιρετικά μαγικό σε αυτό.»
```
Evidence: futilitycloset.com (27 June 2010): «these fourteen fractions alone have it in them to produce an infinity of primes, even those that no one yet knows about» … «There is something enormously magical about it.» OEIS A007542: D. Olivastro, Ancient Puzzles, 1993, p. 21.

OLD:
```
<h3 data-end="1808" data-start="1763"><div class="separator"
```
NEW:
```
<div class="separator"
```
Evidence: Picture block stood inside the heading.

OLD:
```
📈 Τι παράγει αυτή η παράξενη διαδικασία;
```
NEW:
```
<h3 data-end="1808" data-start="1763">📈 Τι παράγει αυτή η παράξενη διαδικασία;
```
Evidence: Second half of the same repair.

OLD:
```
/s1600/ezgif-com-video-to-gif-1.gif" />
```
NEW:
```
/s1600/ezgif-com-video-to-gif-1.gif" alt="Κινούμενη εικόνα: η μηχανή του Conway πολλαπλασιάζει διαδοχικά με τα 14 κλάσματα και σημειώνει τις δυνάμεις του 2" />
```
Evidence: Missing alt. GIF: 300 frames, 24 sampled; fractions equal the list, last power goes from 2^2 to 2^3.

## 48 — M52
OLD:
```
Η Μεγάλη Αναζήτηση Πρωταρχικών Αριθμών Mersenne στο Διαδίκτυο
```
NEW:
```
Η Μεγάλη Διαδικτυακή Αναζήτηση Πρώτων Αριθμών Mersenne
```
Evidence: Wrong term «Πρωταρχικών».

OLD:
```
τον προηγούμενο μεγαλύτερο πρώτο αριθμό!
```
NEW:
```
τον προηγούμενο μεγαλύτερο γνωστό πρώτο αριθμό, που είχε βρεθεί το 2018. Ως τον Δεκέμβριο του 2026 παραμένει ο μεγαλύτερος γνωστός πρώτος.
```
Evidence: mersenne.org/primes and t5k.org/top20 (fetched 26 Dec 2026): rank 1 is 2^136279841−1, 41024320 digits, Oct 2024; rank 2 2^82589933−1, 24862048 digits, Dec 2018. Difference 16162272.

OLD:
```
Χρησιμοποιώντας <strong data-end="813" data-start="781">υπερυπολογιστές cloud με GPU</strong> σε
```
NEW:
```
Χρησιμοποιώντας <strong data-end="813" data-start="781">χιλιάδες GPU στο cloud</strong>, σε
```
Evidence: Press release: «Luke's "cloud supercomputer" was comprised of thousands of server GPUs, spanning 24 datacenter regions over 17 countries».

OLD:
```
της πρωτοπυθίας έγινε
```
NEW:
```
ότι ο αριθμός είναι πρώτος έγινε
```
Evidence: Non-word.

OLD:
```
δημιουργός του πρώτου GPU λογισμικού για το GIMPS
```
NEW:
```
δημιουργός του προγράμματος GpuOwl για GPU, με το οποίο βρέθηκε ο αριθμός
```
Evidence: Press release: «Mihai Preda authored and maintains the GpuOwl GPU software … which found this prime»; «CUDALucas, an older GPU program»: GpuOwl was not the first.

OLD:
```
διαχειριστής του επίσημου καταλόγου των μεγαλύτερων πρώτων αριθμών
```
NEW:
```
ιδρυτής του γνωστού καταλόγου των μεγαλύτερων πρώτων αριθμών, που σήμερα τον συντηρούν εθελοντές
```
Evidence: Press release: «Prof. Chris Caldwell founded an authoritative web site on the largest known primes which is now maintained by volunteers».

OLD:
```
Η <strong data-end="1398" data-start="1383">επιβεβαίωση</strong> έγινε στις <strong data-end="1426" data-start="1410">19 Οκτωβρίου</strong> από ανεξάρτητα συστήματα σε διαφορετικές πλατφόρμες.
```
NEW:
```
Ο αριθμός αναγνωρίστηκε ως πρώτος στις <strong data-end="1426" data-start="1410">12 Οκτωβρίου 2024</strong>. Ακολούθησαν έλεγχοι με διαφορετικά προγράμματα και μηχανήματα, ως τις 19 Οκτωβρίου.
```
Evidence: Press release: «On October 12, an NVIDIA H100 in San Antonio … confirmed primality with a Lucas-Lehmer test»; «Mlucas … confirmed the prime on October 19».

OLD:
```
, ο οποίος πρώτος τους μελέτησε.
```
NEW:
```
, που μελέτησε για ποιους εκθέτες p ο αριθμός είναι πρώτος.
```
Evidence: He was not the first: press release «Mersenne primes have been central to number theory since they were first discussed by Euclid»; Mersenne «made a famous conjecture on which values of P would yield a prime».

OLD:
```
παρότι η θεωρία προβλέπει ότι υπάρχουν άπειροι.
```
NEW:
```
αν και εικάζεται ότι υπάρχουν άπειροι.
```
Evidence: MathWorld MersennePrime: «It has been conjectured that there exist an infinite number of Mersenne primes». Only a conjecture.

OLD:
```
σε όποιον ανακαλύψει έναν νέο πρώτο αριθμό.
```
NEW:
```
σε όποιον ανακαλύψει έναν νέο πρώτο αριθμό Mersenne.
```
Evidence: Press release: «research discovery awards of $3,000 or $50,000 if their computer or GPU discovers a new Mersenne prime».

OLD:
```
στον ιστότοπο του καθηγητή Chris Caldwell: <a class="cursor-pointer" data-end="2349" data-start="2299" rel="noopener" target="_new">https://primes.utm.edu/</a>
```
NEW:
```
στον ιστότοπο The PrimePages, που ίδρυσε ο καθηγητής Chris Caldwell: <a href="https://t5k.org/" rel="noopener" target="_blank">https://t5k.org/</a>
```
Evidence: The anchor had no href; primes.utm.edu redirects to https://t5k.org/ (curl).

## 49 — Πρώτος πριν από κύβο
OLD:
```
για κάποιο ακέραιο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi></mrow></semantics></math></span></span>.</p>
```
NEW:
```
για κάποιον ακέραιο <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>n</mi></mrow></semantics></math></span></span>.</p>
<p><strong>Απόδειξη.</strong> Αν \(p=n^3-1\), τότε</p>
\[
p=(n-1)(n^2+n+1).
\]
<p>Ο δεύτερος παράγοντας είναι μεγαλύτερος από 1, αφού \(n\ge 2\). Άρα ο \(p\) είναι πρώτος μόνο αν \(n-1=1\), δηλαδή \(n=2\) και \(p=7\).</p>
```
Evidence: The proof was missing: n³−1=(n−1)(n²+n+1) (sympy factor). The proof is the content of the older post 2022/06/7.html. Picture: the 95 primes below 500, 7 marked; checked.

## TITLE 34: Ποιοι διαδοχικοί πρώτοι αριθμοί διαφέρουν κατά 1 και γιατί είναι οι μόνοι;
## TITLE 35: Σταθερά Heath-Brown–Moroz: Ρητά σημεία στην επιφάνεια X₀³ = X₁X₂X₃
## TITLE 36: Σταθερά του Stephens 0,57596…: Ποιοι πρώτοι διαιρούν κάποιον αριθμό aᵏ − b;
## TITLE 37: Πώς κατασκευάζεται η σπείρα του Sacks με τους πρώτους αριθμούς
## TITLE 38: Πρώτος αριθμός με 5.382 ψηφία που σχηματίζει την αμερικανική σημαία
## TITLE 39: Σπείρα του Ulam με δύο χρώματα: Πρώτοι της μορφής 4n + 1 και 4n + 3
## TITLE 40: Charles-Jean de La Vallée Poussin: Η ζωή του και το θεώρημα των πρώτων αριθμών
## TITLE 41: Αριθμοί από το n ως το 1 στη σειρά: Για ποιο n προκύπτει πρώτος αριθμός;
## TITLE 42: Μέθοδος παραγοντοποίησης του Fermat: Πότε σπάει ένα κλειδί RSA;
## TITLE 43: Μπορεί ένας αριθμός με δύο ίδια μισά, όπως ο 234234, να είναι τέλειο τετράγωνο;
## TITLE 44: Πώς φτιάχνεται η σπείρα του Ulam και τι δείχνουν οι διαγώνιοί της
## TITLE 45: Διπλό παραγοντικό n!!, υπερπαραγοντικό sf(n) και primorial n#: Παραλλαγές του n!
## TITLE 46: Πρώτος αριθμός 155 ψηφίων από τους αριθμούς 82, 81, …, 2, 1 στη σειρά
## TITLE 47: FRACTRAN: Πώς 14 κλάσματα του Conway παράγουν όλους τους πρώτους αριθμούς
## TITLE 48: Πρώτος Mersenne 2^(136279841) − 1: Πώς βρέθηκε ο αριθμός με 41.024.320 ψηφία
## TITLE 49: Ποιος πρώτος αριθμός ακολουθείται αμέσως από τέλειο κύβο;

## DUP 44 live-6832199373699612670
KEEP live 6832199373699612670 (https://www.eisatopon.gr/2026/09/ulam.html) / DELETE 44 (2095068008655434512).
Reason: 44 is a short description (construction, lines of primes, the 1963 story). All of it is in the live post, which also explains the diagonals with quadratic polynomials, the diagonal of 41 and the open question. 44 has nothing of its own except a picture that its text never explains. No comments. pn1#39 stays: it has its own content (the two classes 4n+1 and 4n+3).

## DUP 49 live-2543098883202458046
KEEP 49 (8584933467873822425) / DELETE live 2543098883202458046 (https://www.eisatopon.gr/2022/06/7.html).
Reason: the same statement. The older post is only one line with the proof n³−1=(n−1)(n²+n+1); with the edit above, 49 has this proof plus the text and the picture. No comments in either. Condition: delete the old one only after the edit of 49 is online. If the coordinator prefers to keep the already revised old post, then delete 49 instead.

## UNVERIFIED
- 37: the title «Spirals, Ellipses, and Primes» of a presentation by Robert Sacks. WebSearch found nothing; removed by an edit.
- 40: the long form «Marie Caroline Frédérique Joséphine Dhanis». Not in MacTutor, en/fr/nl/de Wikipedia or WebSearch; replaced by the form in fr.wikipedia.

## NOTES
- 34: the live post 7328635249799413648 (https://www.eisatopon.gr/2023/04/blog-post_963.html) asks the same as a bare question, without an answer. 34 contains the answer and the reason, so the live one could be deleted, or get the answer. Not reported as DUP because it was already revised. Related: pn1#4 and pn2#21 (only even prime) say something different.
- 36: the picture says «Stephen’s CONSTANT»; correct is «Stephens’ constant» (P. J. Stephens). Only decorative, the text is right.
- 37: cluster with pn1#26 (group B decides). 37 is longer and has the construction steps and patterns, 26 only a general description: I would keep 37. The picture carries the inscription «Mathematics: The Eye of God», decorative.
- 38: all four nines and the 39×138 shape verified on the digits of the PDF. The tandfonline link (403 for scripts) was removed with the citation pills; the free PDF of the author stays.
- 39: the picture was decoded completely. The colour labels of the post were interchanged and the number 1000 was wrong.
- 41, 46: cluster 82…1 (group B, pn1#28). Two live posts already exist (3631135507390881816, 2802441817544209519). 46 has nothing of its own: recommend DELETE 46, KEEP live 3631135507390881816. 41 has a little of its own (general C(n), 82 is the smallest n, next known 37765): keep, or move this sentence to the live post and delete.
- 46: the picture is correct; the hyphen in «45444-34241…» is only a line-break mark.
- 47: cluster with pn1#20 (group B). 47 is longer, has the worked first step and the animation; 20 has the exact step numbers 707, 2363, 3876. Recommend KEEP 47, or keep both. OEIS A007542 lists slightly different steps (281, 710, …) because it uses the variant with 15/2, 1/7, 55; the list with 15/14, 15/2, 55 gives 280, 707, 2363, 3876 (own simulation).
- 48: cluster with pn1#21 (group B). 21 contains almost everything in 48, with more detail: recommend KEEP 21, DELETE 48. The edits above apply only if 48 stays.
- 42: pn1#23 tells another story (100895598169) → keep both.
- 45: live post 6853920411175096711 («Το Πέμπτο Υπερπαραγοντικό και ο Χρόνος!», 2025-06) has a different subject → keep both.
- 44: no edits, since it is reported as DUP; its statements agree with Wikipedia. The alpertron.com.ar link answers 403 to scripts (bot block).

## DESC
- 34: Γιατί η διαφορά δύο διαδοχικών πρώτων αριθμών είναι πάντα άρτια, με μία μόνο εξαίρεση, το ζεύγος 2 και 3.
- 35: Το άπειρο γινόμενο που ορίζει τη σταθερά Heath-Brown–Moroz και ο ρόλος της στην καταμέτρηση ρητών σημείων μιας κυβικής επιφάνειας.
- 36: Ορισμός και τιμή της σταθεράς του Stephens και η σχέση της με την πυκνότητα των πρώτων που διαιρούν κάποιον αριθμό aᵏ − b.
- 37: Τι είναι η σπείρα του Sacks, ποια μοτίβα πρώτων αριθμών φαίνονται πάνω της και πώς τη σχεδιάζουμε βήμα βήμα.
- 38: Ένας πρώτος αριθμός με 5.382 ψηφία που, γραμμένος σε 39 γραμμές, σχηματίζει την αμερικανική σημαία, και πώς βρέθηκε.
- 39: Η σπείρα του Ulam με τους 400 μικρότερους πρώτους αριθμούς, χρωματισμένους ανάλογα με το αν είναι της μορφής 4n + 1 ή 4n + 3.
- 40: Σύντομη βιογραφία του Βέλγου μαθηματικού που απέδειξε το 1896, ανεξάρτητα από τον Hadamard, το θεώρημα των πρώτων αριθμών.
- 41: Αν γράψουμε κολλητά τους αριθμούς από το n ως το 1, ο πρώτος πρώτος αριθμός εμφανίζεται για n = 82 και έχει 155 ψηφία.
- 42: Πώς λειτουργεί η μέθοδος παραγοντοποίησης του Fermat, με το παράδειγμα 2.027.651.281, και γιατί απειλεί κακοφτιαγμένα κλειδιά RSA.
- 43: Ένας αριθμός με δύο ίδια μισά μπορεί να είναι τέλειο τετράγωνο, αλλά ο μικρότερος τέτοιος αριθμός έχει 22 ψηφία.
- 44: Τα βήματα κατασκευής της σπείρας του Ulam, οι γραμμές όπου πυκνώνουν οι πρώτοι αριθμοί και η ιστορία της ανακάλυψής της το 1963.
- 45: Ορισμοί και παραδείγματα για το διπλό παραγοντικό, τα πολυπαραγοντικά, το υπερπαραγοντικό, το hyperfactorial και το primorial.
- 46: Οι αριθμοί από το 82 ως το 1, γραμμένοι στη σειρά χωρίς κενά, σχηματίζουν έναν πρώτο αριθμό με 155 ψηφία.
- 47: Πώς λειτουργεί η μηχανή του Conway: με 14 κλάσματα και αρχή το 2, οι δυνάμεις του 2 που εμφανίζονται έχουν εκθέτες όλους τους πρώτους.
- 48: Πώς ο Luke Durant και το GIMPS βρήκαν τον Οκτώβριο του 2024 τον 52ο γνωστό πρώτο αριθμό Mersenne, με 41.024.320 ψηφία.
- 49: Ο 7 είναι ο μόνος πρώτος αριθμός που ακολουθείται αμέσως από τέλειο κύβο, τον 8, και η απόδειξη χωράει σε δύο γραμμές.
