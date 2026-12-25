# th4 group B — posts 17–33

## 17 — Parking functions
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ένας μονόδρομος έχει \(n\) θέσεις στάθμευσης, τις \(0,1,\ldots,n-1\). Τα αυτοκίνητα \(1,2,\ldots,n\) φτάνουν με τη σειρά και το καθένα έχει μια θέση που προτιμά. Αν τη βρει πιασμένη, προχωρεί στην επόμενη ελεύθερη. Αν δεν υπάρχει άλλη ως το τέλος του δρόμου, φεύγει. Οι προτιμήσεις αποτελούν <i>συνάρτηση στάθμευσης</i> όταν σταθμεύουν όλα. Το πλήθος αυτών των συναρτήσεων είναι\[(n+1)^{n-1}.\]</div><div style="text-align: justify;">Για \(n=2\) υπάρχουν τρεις: \((0,0)\), \((0,1)\) και \((1,0)\).</div><div style="text-align: justify;">Στην εικόνα τα οκτώ πρώτα από εννέα αυτοκίνητα προτιμούν τις θέσεις \(5,0,1,3,0,5,0,5\). Σταθμεύουν με τη σειρά στις \(5,0,1,3,2,6,4,7\). Κάθε σύνολο \(A_k\) γράφει ποια αυτοκίνητα προτιμούν τη θέση \(k\), και από αυτά τα σύνολα χτίζεται το δέντρο με τις δέκα κορυφές πάνω αριστερά. Έτσι οι συναρτήσεις στάθμευσης για \(9\) αυτοκίνητα αντιστοιχούν μία προς μία στα δέντρα με κορυφές \(0,1,\ldots,9\), που είναι \(10^8\).</div><div style="text-align: justify;">Τις συναρτήσεις στάθμευσης εισήγαγαν ο Ronald Pyke το 1959 και, ανεξάρτητα, οι Alan Konheim και Benjamin Weiss, μελετώντας την αποθήκευση δεδομένων.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Parking/TotDParking.pdf: «The number of parking functions of order n is (n + 1)n−1»; «introduced by Ronald Pyke in 1959 and independently by Alan Konheim and Benjamin Weiss in the context of data storage». Computed by simulation: counts for n=1..6 are 1, 3, 16, 125, 1296, 16807 = (n+1)^(n-1); preferences 5,0,1,3,0,5,0,5,7 give places 5,0,1,3,2,6,4,7,8; the sets A_k of the picture define the same function (9 -> 7); 10^8 = 100000000. Wikipedia «Parking function»: 16 of length three.

OLD:
```
alt="THEOREM OF THE DAY: The Parking Function Formula"
```
NEW:
```
alt="Οκτώ αριθμημένα αυτοκίνητα με τη θέση που προτιμά το καθένα, δίπλα σε δέντρο με κορυφές από 0 έως 9"
```
Evidence: image th4i/17_00.jpg viewed; the title in the alt text is replaced by a description.

OLD:
```
</a>a</div>
```
NEW:
```
</a></div>
```
Evidence: stray Latin letter «a» after the picture.

## 18 — Fundamental theorem of algebra
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε πολυωνυμική εξίσωση\[z^n+a_1z^{n-1}+\cdots+a_{n-1}z+a_n=0\]βαθμού \(n\ge 1\) με μιγαδικούς συντελεστές έχει τουλάχιστον μία λύση στο \(\mathbb{C}\). Επομένως το πολυώνυμο γράφεται ως γινόμενο\[(z-\alpha_1)(z-\alpha_2)\cdots(z-\alpha_n),\]όπου οι μιγαδικοί αριθμοί \(\alpha_1,\ldots,\alpha_n\) είναι οι ρίζες του, όχι απαραίτητα διαφορετικές.</div><div style="text-align: justify;">Το παράδειγμα της εικόνας είναι\[\begin{aligned}f(z)&=z^3-z^2-4z-6\\&=(z-3)(z+1-i)(z+1+i).\end{aligned}\]Η κόκκινη καμπύλη είναι η γραφική παράσταση για πραγματικές τιμές της μεταβλητής και συναντά τον οριζόντιο άξονα μόνο στο \(3\). Οι άλλες δύο ρίζες, \(-1+i\) και \(-1-i\), φαίνονται όταν η μεταβλητή διατρέχει το μιγαδικό επίπεδο: οι δύο επιφάνειες παριστάνουν χωριστά το πραγματικό και το φανταστικό μέρος της \(f(z)\).</div><div style="text-align: justify;">Ο Jean-Robert Argand (1768–1822) δημοσίευσε το 1806 την πρώτη αυστηρή απόδειξη για μιγαδικούς συντελεστές.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Algebra/FundamentalAlgebra/TotDFTA.pdf: statement and «Jean-Robert Argand (1768–1822) … gave the first full statement and proof of the Fundamental Theorem in 1806». Wikipedia «Fundamental theorem of algebra»: «The first rigorous proof was published by Argand … in 1806 … for the first time, the fundamental theorem of algebra was stated for polynomials with complex coefficients». sympy: expand((z-3)(z+1-i)(z+1+i)) = z^3 - z^2 - 4z - 6, roots 3, -1-i, -1+i.

OLD:
```
alt="THEOREM OF THE DAY: The Fundamental Theorem of Algebra"
```
NEW:
```
alt="Η καμπύλη του πολυωνύμου z³ − z² − 4z − 6 και οι επιφάνειες του πραγματικού και του φανταστικού μέρους του"
```
Evidence: image th4i/18_00.jpg viewed; the title in the alt text is replaced by a description.

## 19 — Lutz–Nagell
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Δίνεται η ελλειπτική καμπύλη \(y^2=x^3+ax^2+bx+c\) με ακέραιους \(a,b,c\) και διακρίνουσα\[\begin{aligned}D={}&-4a^3c+a^2b^2+18abc\\&-4b^3-27c^2\ne 0.\end{aligned}\]Αν το ρητό σημείο \(P=(X,Y)\) της καμπύλης έχει πεπερασμένη τάξη μεγαλύτερη από \(1\), τότε οι \(X,Y\) είναι ακέραιοι. Επιπλέον, είτε \(Y=0\) και το \(P\) έχει τάξη \(2\), είτε ο \(Y\) διαιρεί τον \(D\).</div><div style="text-align: justify;">Για να προσθέσουμε δύο σημεία φέρνουμε την ευθεία που τα ενώνει (ή την εφαπτομένη, αν ταυτίζονται) και παίρνουμε το συμμετρικό, ως προς τον άξονα \(x\), του τρίτου κοινού σημείου με την καμπύλη. Στην εικόνα η καμπύλη είναι η \(y^2=x^3-43x+166\) και \(P=(3,8)\):\[\begin{aligned}2P&=(-5,-16), & 3P&=(11,-32),\\4P&=(11,32), & 5P&=(-5,16),\\6P&=(3,-8).\end{aligned}\]Το \(6P\) είναι το αντίθετο του \(P\), άρα το \(7P\) είναι το ουδέτερο στοιχείο και το \(P\) έχει τάξη \(7\). Εδώ \(D=-425984=-2^{15}\cdot 13\), που διαιρείται πράγματι με το \(8\), το \(16\) και το \(32\).</div><div style="text-align: justify;">Το θεώρημα βρήκαν τη δεκαετία του 1930 η Élisabeth Lutz και ο Trygve Nagell.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/Lutz/TotDLutzNagell.pdf: statement with D = −4a3c + a2b2 + 18abc − 4b3 − 27c2; «discovered in the 1930s by Elisabeth Lutz, in France, and Trygve Nagell, in Norway»; the equation of the curve is in the PDF text only, not in the crop. Wikipedia «Nagell–Lutz theorem»: «x and y are integers». Computed with rational arithmetic: 2P..6P as written, 7P = O; D = -425984 = -2^15*13, divisible by 8, 16, 32. All labels of the picture agree.

OLD:
```
alt="THEOREM OF THE DAY: The Lutz-Nagell Theorem"
```
NEW:
```
alt="Η ελλειπτική καμπύλη y² = x³ − 43x + 166 με τα σημεία P, 2P, 3P, 4P, 5P και 6P, ευθείες και εφαπτόμενες"
```
Evidence: image th4i/19_00.jpg viewed; the title in the alt text is replaced by a description.

## 20 — Mandelbrot area (video)
OLD:
```
</iframe></div></div>
```
NEW:
```
</iframe></div></div><div style="text-align: justify;">Το βίντεο του καναλιού NumberCruncher (στα αγγλικά) έχει θέμα το εμβαδόν του συνόλου Mandelbrot και το θεώρημα Stokes.</div><div style="text-align: justify;">Στο επίπεδο, ειδική περίπτωση του θεωρήματος Stokes είναι ο τύπος του Green. Με αυτόν το εμβαδόν ενός χωρίου υπολογίζεται μόνο από το σύνορό του \(C\), αν το διατρέξουμε αντίθετα από τους δείκτες του ρολογιού:\[E=\frac12\oint_C \left(x\,dy-y\,dx\right).\]</div><div style="text-align: justify;">Το μεγαλύτερο κομμάτι του συνόλου Mandelbrot είναι η κεντρική καρδιοειδής, με σύνορο\[c=\frac{e^{it}}{2}-\frac{e^{2it}}{4},\qquad 0\le t\le 2\pi.\]Ο τύπος δίνει γι’ αυτήν εμβαδόν \(\frac{3\pi}{8}\approx 1{,}178\). Ο κυκλικός δίσκος στα αριστερά της έχει ακτίνα \(\frac14\), άρα εμβαδόν \(\frac{\pi}{16}\approx 0{,}196\). Για ολόκληρο το σύνολο οι αριθμητικές εκτιμήσεις δίνουν περίπου \(1{,}50659\).</div>
```
Evidence: YouTube oembed for sZx7JAngPWM (200): title «The Area of the Mandelbrot Set - Stokes' Theorem», author_name «NumberCruncher»; nothing else is claimed about the video. sympy: 1/2∮(x dy − y dx) for x=cos t/2−cos 2t/4, y=sin t/2−sin 2t/4 is 3*pi/8 = 1.17809724509617; pi/16 = 0.196349540849362. Boundary of the cardioid: Wikipedia «Mandelbrot set»: c(r) = r/2(1 − r/2). OEIS A098403 https://oeis.org/A098403: «Area = 1.50659177 +- 0.00000008», same value in MathWorld «Mandelbrot Set».

## 21 — Gruenberg
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (Gruenberg, 1957).</b> Έστω \(G\) μια πεπερασμένα παραγόμενη μηδενοδύναμη ομάδα χωρίς στρέψη, δηλαδή χωρίς στοιχεία πεπερασμένης τάξης εκτός από το ουδέτερο. Τότε για κάθε πρώτο \(p\) και κάθε \(g\in G\) διαφορετικό από το ουδέτερο υπάρχει κανονική υποομάδα \(N\) με \(g\notin N\), ώστε η \(G/N\) να είναι πεπερασμένη \(p\)-ομάδα.</div><div style="text-align: justify;">Η εικόνα δείχνει μέρος του παραδείγματος με την ομάδα Heisenberg \(H_3(\mathbb{Z})\): τις τριάδες ακεραίων με πράξη\[\begin{aligned}&(a,b,c)*(x,y,z)\\&\quad=(a+x,\,b+y,\,c+z+ay).\end{aligned}\]Η ομάδα δεν είναι αβελιανή: για \(g=(1,0,0)\) και \(h=(0,1,0)\) ο μεταθέτης είναι\[ghg^{-1}h^{-1}=(0,0,1).\]Το \((0,0,1)\) όμως αντιμετατίθεται με όλα τα στοιχεία.</div><div style="text-align: justify;">Ως \(N\) παίρνουμε τις τριάδες που έχουν και τις τρεις συντεταγμένες πολλαπλάσια του \(p^i\). Η \(G/N\) έχει τότε \(p^{3i}\) στοιχεία και, αν το \(i\) είναι αρκετά μεγάλο, η \(N\) δεν περιέχει το στοιχείο που διαλέξαμε. Για το \((0,0,12)\) και \(p=2\) αρκεί \(i=3\).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GroupTheory/Gruenberg/TotDGruenberg.pdf: «A finitely generated, torsion-free, nilpotent group is a residually finite p-group, for every prime p»; «With this 1957 theorem, Karl Gruenberg showed…». Definition of «residually X»: Wikipedia «Residual property (mathematics)». arXiv 2211.12390 / 1301.4629 cite [Gru57, Thm 2.1] with the same statement. sympy: (a,b,c)*(−a,−b,−c+ab) = (0,0,0); ghg^-1h^-1 = (0,0,1); conjugate of (aq,bq,cq) by (x,y,z) = (aq, bq, (c+ay−bx)q), as in the picture; 12 is not a multiple of 8.

OLD:
```
alt="THEOREM OF THE DAY; Gruenberg’s Theorem on Nilpotent Groups"
```
NEW:
```
alt="Τμήμα διαγράμματος με βέλη: πράξη, αντίστροφο, μεταθέτης και κανονική υποομάδα στην ομάδα Heisenberg των ακεραίων"
```
Evidence: image th4i/21_00.jpg viewed; the title in the alt text is replaced by a description.

## 22 — Pappus–Guldin
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Μια επίπεδη καμπύλη κάνει μία πλήρη περιστροφή γύρω από άξονα του επιπέδου της που δεν την τέμνει.</div><div style="text-align: justify;"><b>1.</b> Το εμβαδόν της επιφάνειας που παράγεται είναι ίσο με το μήκος \(L\) της καμπύλης επί τον δρόμο που διανύει το κέντρο βάρους της:\[E=L\cdot 2\pi d_1.\]</div><div style="text-align: justify;"><b>2.</b> Αν η καμπύλη είναι κλειστή και περικλείει εμβαδόν \(A\), ο όγκος του στερεού είναι ίσος με το \(A\) επί τον δρόμο που διανύει το κέντρο βάρους του χωρίου:\[V=A\cdot 2\pi d_2.\]</div><div style="text-align: justify;">Εδώ \(d_1\) και \(d_2\) είναι οι αποστάσεις των δύο κέντρων βάρους από τον άξονα.</div><div style="text-align: justify;">Η εικόνα δείχνει τον τόρο: κύκλος ακτίνας \(r\) περιστρέφεται γύρω από άξονα σε απόσταση \(R\) από το κέντρο του. Τα δύο κέντρα βάρους ταυτίζονται με το κέντρο του κύκλου, άρα\[\begin{aligned}E&=2\pi r\cdot 2\pi R=4\pi^2rR,\\V&=\pi r^2\cdot 2\pi R=2\pi^2r^2R.\end{aligned}\]</div><div style="text-align: justify;">Τα θεωρήματα διατύπωσε ο Πάππος στις αρχές του 4ου αιώνα μ.Χ. Τον 17ο αιώνα τα ξαναβρήκε ο Paul Guldin, στο έργο του για τα κέντρα βάρους (1640).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Guldin/TotDPappusGuldin.pdf: both statements; torus A = τr × τR, V = ½τr² × τR; «Pappus stated his theorems in the early 300s; … 17th century scientists rediscovered the theorems for themselves, Book II (1640) of Centrobaryca, Paul Guldin». The axis lies in the plane of the curve («about an axis lying in the plane of the circle»). sympy integration for r=1, R=3: area 12π² = 4π²·3, volume 6π² = 2π²·3.

OLD:
```
alt="THEOREM OF THE DAY: The Pappus–Guldin Theorems"
```
NEW:
```
alt="Τόρος και η παραγωγή του από κύκλο ακτίνας r που περιστρέφεται σε απόσταση R από τον άξονα"
```
Evidence: image th4i/22_00.jpg viewed; the title in the alt text is replaced by a description.

## 23 — Theorema Egregium
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (Gauss, 1827).</b> Η καμπυλότητα Gauss μιας λείας επιφάνειας διατηρείται στις τοπικές ισομετρίες. Αν δηλαδή μια επιφάνεια απεικονίζεται σε άλλη ώστε να διατηρούνται τα μήκη των καμπυλών, η καμπυλότητα Gauss είναι ίδια στα αντίστοιχα σημεία.</div><div style="text-align: justify;">Ένα φύλλο χαρτί τυλίγεται σε κύλινδρο χωρίς να αλλάξουν τα μήκη, γι’ αυτό ο κύλινδρος έχει παντού \(K=0\), όπως το επίπεδο. Σφαίρα ακτίνας \(R\) έχει \(K=\frac{1}{R^2}\), άρα κανένα τμήμα της δεν απλώνεται σε επίπεδο χάρτη χωρίς παραμόρφωση.</div><div style="text-align: justify;">Η εικόνα δείχνει το αλυσοειδές (στο σχήμα είναι \(\tau=2\pi\))\[(u,\ \cosh u\cos v,\ \cosh u\sin v)\]και, κάτω δεξιά, τη μοναδιαία σφαίρα όπου μεταφέρονται τα μοναδιαία κάθετα διανύσματά του. Ο λόγος του εμβαδού που διαγράφουν εκεί προς το εμβαδόν του αντίστοιχου κομματιού της επιφάνειας δίνει στο όριο την απόλυτη τιμή της καμπυλότητας. Για το αλυσοειδές είναι\[K=-\frac{1}{\cosh^4u},\]αρνητική σε κάθε σημείο.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/Egregium/TotDEgregium.pdf: «The Gaussian curvature of surfaces is preserved by local isometries», «K = −sech4 u», «Gauss’s 1827 theorem». Wikipedia «Theorema Egregium»: «proved by Carl Friedrich Gauss in 1827 … does not change if one bends the surface without stretching it»; its consequence for maps of the Earth. sympy from the first and second fundamental forms: K = -1/cosh(u)**4.

OLD:
```
alt="THEOREM OF THE DAY: Theorema Egregium"
```
NEW:
```
alt="Αλυσοειδές με κάθετα διανύσματα και η μεταφορά τους στη μοναδιαία σφαίρα (απεικόνιση Gauss)"
```
Evidence: image th4i/23_00.jpg viewed; the title in the alt text is replaced by a description.

## 24 — Euler formula
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για κάθε πραγματικό ή μιγαδικό αριθμό \(\theta\) ισχύει\[e^{i\theta}=\cos\theta+i\sin\theta.\]Όταν ο \(\theta\) είναι πραγματικός, ο \(e^{i\theta}\) είναι το σημείο του μοναδιαίου κύκλου που αντιστοιχεί σε γωνία \(\theta\) ακτινίων από τον θετικό πραγματικό άξονα.</div><div style="text-align: justify;">Η εικόνα σημειώνει τέτοια σημεία πάνω στον κύκλο. Χρησιμοποιεί τη σταθερά \(\tau=2\pi\), οπότε το \(e^{i\tau/8}\) είναι το σημείο των \(45^\circ\):\[e^{i\pi/4}=\frac{\sqrt2}{2}+\frac{\sqrt2}{2}\,i.\]Για \(\theta=\pi\) παίρνουμε \(e^{i\pi}=-1\). Στην ετικέτα του \(e^{i\tau/10}\), δηλαδή των \(36^\circ\), φαίνεται μόνο το πραγματικό μέρος. Ολόκληρη η τιμή είναι\[e^{i\pi/5}=\frac{1+\sqrt5}{4}+\frac{\sqrt{10-2\sqrt5}}{4}\,i.\]</div><div style="text-align: justify;">Ο τύπος βρίσκεται στον πρώτο τόμο του έργου <i>Introductio in analysin infinitorum</i> (1748) του Euler. Σε λογαριθμική μορφή τον γνώριζε περίπου 35 χρόνια νωρίτερα ο Roger Cotes.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/GeometryAndTrigonometry/EulerCircle/TotDEulerFormula.pdf: «For any real or complex value of θ»; «vol. 1 of his 1748 Introductio … known in the form ln(cos θ + i sin θ) = iθ to Roger Cotes about 35 years earlier»; the full label there is e^{iτ/10} = ¼(1+√5) + ¼√(10−2√5) i. Computed: all labels of the crop are right except e^{iτ/10} = 0.8090169943749475 + 0.5877852522924731 i, where the crop shows only ¼(1+√5) = 0.8090169943749475 (imaginary part cut off).

OLD:
```
alt="THEOREM OF THE DAY: Euler’s Formula"
```
NEW:
```
alt="Μοναδιαίος κύκλος με μοιρογνωμόνιο και τιμές του e στη δύναμη iθ για διάφορες γωνίες"
```
Evidence: image th4i/24_00.jpg viewed; the title in the alt text is replaced by a description.

## 25 — Wallis product
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Ισχύει\[\begin{aligned}\frac{\pi}{2}&=\prod_{k=1}^{\infty}\frac{(2k)^2}{(2k-1)(2k+1)}\\&=\frac{2^2}{1\cdot3}\cdot\frac{4^2}{3\cdot5}\cdot\frac{6^2}{5\cdot7}\cdots\end{aligned}\]Κάθε παράγοντας είναι ρητός και μεγαλύτερος από \(1\), άρα τα μερικά γινόμενα αυξάνονται και πλησιάζουν το \(\frac{\pi}{2}\) από κάτω.</div><div style="text-align: justify;">Το διάγραμμα συγκρίνει τρεις προσεγγίσεις του \(\frac{\pi}{2}\approx1{,}5708\) (οριζόντια γραμμή). Η μπλε καμπύλη είναι το γινόμενο του Wallis: με \(250\) παράγοντες δίνει περίπου \(1{,}5692\). Η πράσινη γραμμή, που ανεβοκατεβαίνει γύρω από το όριο, είναι ο τύπος του Leibniz\[\frac{\pi}{2}=2-\frac23+\frac25-\frac27+\cdots\]Η σκούρα καμπύλη που φτάνει σχεδόν αμέσως στο όριο είναι ο τύπος του Viète, ο οποίος όμως χρησιμοποιεί τετραγωνικές ρίζες.</div><div style="text-align: justify;">Τα πρόσωπα είναι ο Leibniz (αριστερά) και ο John Wallis (1616–1703), που δημοσίευσε το γινόμενο το 1656 στην <i>Arithmetica Infinitorum</i>.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Binomial/WallisProduct/TotDWallis.pdf: the product (with τ/4 = π/2), the three curves (Viète, Wallis, Leibniz), «The images … of Leibniz, Wallis and Viète», «Proposition 191 in his 1656 Arithmetica Infinitorum». NOTE: the PDF gives «John Wallis (1606–1703)», a slip: MacTutor https://mathshistory.st-andrews.ac.uk/Biographies/Wallis/ «John Wallis (1616 - 1703)», born 23 November 1616; Wikipedia «Wallis product»: «published in 1656». Computed: 250 factors 1.5692294488358065, 19 factors 1.5507886317191355 (the blue curve enters the frame at 1.55 near 19, as drawn), Leibniz 250 terms 1.5687963347947367, π/2 = 1.5707963267948966.

OLD:
```
alt="THEOREM OF THE DAY: Wallis’s Product"
```
NEW:
```
alt="Διάγραμμα σύγκλισης προς το π/2 των τύπων των Viète, Wallis και Leibniz, με πορτρέτα του Leibniz και του Wallis"
```
Evidence: image th4i/25_00.jpg viewed; the title in the alt text is replaced by a description.

## 26 — Bondy subset theorem
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα (Bondy, 1972).</b> Έστω σύνολο \(S\) με \(n\) στοιχεία και \(n\) διαφορετικά υποσύνολά του. Τότε υπάρχει ένα στοιχείο του \(S\) που, αν το αφαιρέσουμε από όλα, τα \(n\) υποσύνολα παραμένουν διαφορετικά μεταξύ τους.</div><div style="text-align: justify;">Κάθε υποσύνολο γράφεται ως ακολουθία \(n\) ψηφίων \(0\) και \(1\), δηλαδή ως κορυφή ενός κύβου \(n\) διαστάσεων. Το θεώρημα λέει τότε ότι από \(n\) διαφορετικές ακολουθίες μπορούμε να σβήσουμε το ίδιο ψηφίο χωρίς να ταυτιστούν δύο από αυτές.</div><div style="text-align: justify;">Η εικόνα δείχνει τον κύβο τεσσάρων διαστάσεων με έξι σημειωμένες κορυφές:\[\begin{gathered}0110,\ 1110,\ 1100,\\1101,\ 0101,\ 0111.\end{gathered}\]Αν σβήσουμε το δεύτερο ψηφίο (άξονας \(y\)), μένουν έξι διαφορετικές τριάδες. Αν σβήσουμε οποιοδήποτε άλλο, μένουν μόνο τέσσερις. Το θεώρημα εγγυάται ότι υπάρχει κατάλληλο ψηφίο για οποιεσδήποτε τέσσερις κορυφές. Για πέντε δεν ισχύει πάντα: στις \(0000,1000,0100,0010,0001\) κάθε διαγραφή ταυτίζει δύο κορυφές.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/InformationTheory/Bondy/TotDBondySubset.pdf: «Let S be a set with n elements and suppose that n distinct subsets of S are chosen. Then there is a restriction to n − 1 elements of S under which these subsets remain distinct»; «Bondy’s 1972 theorem». Wikipedia «Bondy's theorem»: same statement, J. Combin. Theory B 12 (1972) 201–202. Computed: deleting digit 1, 2, 3, 4 of the six strings leaves 4, 6, 4, 4 different ones; all 4-subsets of the 16 vertices satisfy the theorem; for 0000,1000,0100,0010,0001 every deletion leaves 4.

OLD:
```
alt="THEOREM OF THE DAY: Bondy’s Subset Theorem"
```
NEW:
```
alt="Κύβος τεσσάρων διαστάσεων με κορυφές ακολουθίες των 0 και 1, έξι από αυτές σημειωμένες, και ένας απλός κύβος"
```
Evidence: image th4i/26_00.jpg viewed; the title in the alt text is replaced by a description.

## 27 — Girard–Newton
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Για τις μεταβλητές \(x_1,\ldots,x_n\) συμβολίζουμε με \(e_k\) το άθροισμα όλων των γινομένων \(k\) διαφορετικών μεταβλητών (\(e_0=1\) και \(e_k=0\) για \(k\gt n\)) και με \(p_k=x_1^k+\cdots+x_n^k\) το άθροισμα των \(k\)-οστών δυνάμεων. Τότε για κάθε \(k\ge1\)\[k\,e_k=\sum_{i=1}^{k}(-1)^{i-1}p_i\,e_{k-i}.\]Για παράδειγμα, \(2e_2=p_1^2-p_2\).</div><div style="text-align: justify;">Η εικόνα δείχνει το πλήρες γράφημα με πέντε κορυφές και τον πίνακα \(M\) που γράφει στη διαγώνιο τους βαθμούς των \(B,C,D,E\) και \(-1\) για κάθε ακμή. Το χαρακτηριστικό πολυώνυμο είναι \((t-1)(t-5)^3\), άρα οι ιδιοτιμές είναι \(1,5,5,5\) και\[\begin{aligned}p_1&=16, & p_2&=76,\\p_3&=376, & p_4&=1876.\end{aligned}\]Από τις ταυτότητες προκύπτει \(e_1=16\), \(e_2=90\), \(e_3=200\) και\[\begin{aligned}4e_4&=16\cdot200-76\cdot90\\&\quad+376\cdot16-1876=500.\end{aligned}\]Άρα \(e_4=125\). Τόσα είναι τα δέντρα που συνδέουν και τις πέντε κορυφές. Ένα από αυτά είναι σχεδιασμένο με κόκκινο.</div><div style="text-align: justify;">Τις ταυτότητες δημοσίευσε ο Albert Girard το 1629. Ο Newton τις βρήκε αργότερα, ίσως γύρω στο 1669.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Algebra/GirardNewton/TotDGirardNewton.pdf: «kek = Σ (−1)^{i−1} pi ek−i, for k ≥ 1»; number of spanning trees = e4 by the Matrix Tree Theorem; «discovered by Isaac Newton, perhaps around 1669, but had been published by Albert Girard in 1629». sympy: charpoly = (z-5)^3(z-1), det 125, traces of M^k: 16, 76, 376, 1876; recurrence gives e = 1, 16, 90, 200, 125. Red edges AB, BC, BD, DE form a tree.

OLD:
```
alt="THEOREM OF THE DAY: The Girard–Newton Identities"
```
NEW:
```
alt="Πλήρες γράφημα με κορυφές A, B, C, D, E, ένα δέντρο του με κόκκινο, και ο πίνακας M με το χαρακτηριστικό πολυώνυμό του"
```
Evidence: image th4i/27_00.jpg viewed; the title in the alt text is replaced by a description.

## 28 — Handshaking lemma
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Σε κάθε πεπερασμένο γράφημα το άθροισμα των βαθμών των κορυφών είναι διπλάσιο από το πλήθος των ακμών:\[\sum_{v\in V}\deg(v)=2|E|.\]Βαθμός μιας κορυφής είναι το πλήθος των ακμών που καταλήγουν σε αυτήν. Μια ακμή που ενώνει μια κορυφή με τον εαυτό της μετρά διπλά.</div><div style="text-align: justify;">Αν οι κορυφές είναι άτομα και οι ακμές χειραψίες, σε κάθε χειραψία συμμετέχουν δύο χέρια. Από τον τύπο προκύπτει και ότι το πλήθος των κορυφών περιττού βαθμού είναι πάντα άρτιο. Σε μια συγκέντρωση, λοιπόν, όσοι έχουν κάνει περιττό πλήθος χειραψιών είναι άρτιοι σε αριθμό.</div><div style="text-align: justify;">Η εικόνα δείχνει πώς μετράμε τις ακμές ενός μπερδεμένου σχεδίου σε πλακάκια. Αριστερά είναι το σχέδιο, στη μέση κυκλώνονται οι κορυφές και δεξιά γράφεται ο βαθμός καθεμιάς. Οι \(36\) βαθμοί έχουν άθροισμα \(220\), άρα οι ακμές είναι \(110\).</div><div style="text-align: justify;">Το λήμμα έχει τις ρίζες του στη μελέτη του Euler για τις γέφυρες του Königsberg (1736).</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/Handshaking/TotDHandshaking.pdf: statement, loops contribute 2, «the number of odd degree vertices in any graph must be even», «origins in Leonhard Euler’s famous 1736 analysis of the ‘Bridges of Königsberg’ problem», tiling photographed at Queen Mary University of London. Degrees read from the picture (enlarged 6x): 3,3,2,5,3,4,4,6,3,6,9,5,5,5,6,5,6,5,21,6,6,10,7,7,10,6,8,6,10,6,7,8,3,5,5,4: 36 numbers, sum 220, half 110; 18 are odd (even count).

OLD:
```
alt="THEOREM OF THE DAY: The Handshaking Lemma"
```
NEW:
```
alt="Σχέδιο με πολλές ακμές σε πλακάκια: το ίδιο γράφημα με κυκλωμένες τις κορυφές και με γραμμένο τον βαθμό καθεμιάς"
```
Evidence: image th4i/28_00.jpg viewed; the title in the alt text is replaced by a description.

## 29 — Change of variables
OLD:
```
<div style="text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω ότι ο μετασχηματισμός \(x=p(u,v)\), \(y=q(u,v)\), με συνεχώς παραγωγίσιμες \(p,q\), απεικονίζει ένα προς ένα το χωρίο \(B\) του επιπέδου \(uv\) πάνω στο χωρίο \(A\) του επιπέδου \(xy\). Αν η \(f\) είναι συνεχής στο \(A\) και τα ολοκληρώματα υπάρχουν, τότε\[\begin{aligned}&\iint_A f(x,y)\,dx\,dy\\&\ =\iint_B f\big(p(u,v),q(u,v)\big)\,|J|\,du\,dv,\end{aligned}\]όπου \(J\) είναι η ιακωβιανή ορίζουσα\[J=\frac{\partial p}{\partial u}\frac{\partial q}{\partial v}-\frac{\partial p}{\partial v}\frac{\partial q}{\partial u}.\]</div><div style="text-align: justify;">Στον πίνακα της εικόνας είναι γραμμένο το ολοκλήρωμα του Gauss. Εκεί \(\tau=2\pi\), άρα η τιμή του \(I=\int_{-\infty}^{\infty}e^{-x^2}dx\) είναι \(\sqrt{\pi}\). Η απόδειξη περνά σε πολικές συντεταγμένες, όπου \(J=r\):\[\begin{aligned}I^2&=\int_{-\infty}^{\infty}\!\int_{-\infty}^{\infty}e^{-(x^2+y^2)}\,dx\,dy\\&=\int_0^{2\pi}\!\int_0^{\infty}e^{-r^2}r\,dr\,d\theta=\pi.\end{aligned}\]</div><div style="text-align: justify;">Ο ομιλητής είναι ο λόρδος Kelvin. Σύμφωνα με τη βιογραφία του από τον Silvanus P. Thompson, είπε στους φοιτητές του ότι μαθηματικός είναι αυτός για τον οποίο το ολοκλήρωμα αυτό είναι τόσο φανερό όσο για εκείνους ότι δύο και δύο κάνουν τέσσερα.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/CoV/TotDCoV.pdf: statement (1−1, continuously differentiable, f continuous), I² = τ/2; «The Kelvin quote is from Silvanus P. Thompson’s Life of Lord Kelvin, vol.2». Second source of the quote: https://todayinsci.com/L/Liouville_Joseph/LiouvilleJoseph-Quotations.htm (Life of Lord Kelvin, 1910, p. 1139). Wikipedia «Integration by substitution»: φ injective with continuous partial derivatives; compact support or existence of the integral, hence the added condition. The polar map is 1–1 apart from a half line, a set of measure zero. mpmath: ∫e^{-x²} = 1.77245385090552 = √π; 2π∫ r e^{-r²}dr = 3.14159265358979. «twice two» is translated idiomatically.

OLD:
```
alt="THEOREM OF THE DAY: The Change of Variables Theorem"
```
NEW:
```
alt="Ο λόρδος Kelvin δίπλα σε πίνακα με το ολοκλήρωμα του Gauss και την καμπύλη με σχήμα καμπάνας"
```
Evidence: image th4i/29_00.jpg viewed; the title in the alt text is replaced by a description.

## 30 — Fundamental theorem of arithmetic (fallback edits; the post is proposed for deletion, see DUP)
OLD:
```
alt="Fundamental Theorem of Arithmetic"
```
NEW:
```
alt="Κάρτα με το θεμελιώδες θεώρημα της αριθμητικής: ο n ως γινόμενο δυνάμεων πρώτων αριθμών"
```
Evidence: image th4i/30_00.jpg viewed; the title in the alt text is replaced by a description.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">The Fundamental Theorem of Arithmetic states that every positive integer greater than 1 can be represented uniquely as a product of prime numbers.&nbsp;</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Κάθε ακέραιος \(n\gt1\) γράφεται ως γινόμενο πρώτων αριθμών και, αν δεν λάβουμε υπόψη τη σειρά των παραγόντων, με έναν μόνο τρόπο:\[n=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_k^{\alpha_k},\]όπου \(p_1,\ldots,p_k\) διαφορετικοί πρώτοι και \(\alpha_1,\ldots,\alpha_k\) θετικοί ακέραιοι. Για παράδειγμα, \(360=2^3\cdot3^2\cdot5\).</div>
```
Evidence: the statement of the picture; English text translated, «up to order» added. 8*9*5 = 360.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">Without this property, an irreducible number <i>(only divisible by itself or the unit)</i> would not need to be prime.</div>
```
NEW:
```
<div style="text-align: justify;">Η μοναδικότητα δεν είναι αυτονόητη. Στους αριθμούς της μορφής \(a+b\sqrt{-5}\), με \(a,b\) ακέραιους, ισχύει\[6=2\cdot3=(1+\sqrt{-5})(1-\sqrt{-5})\]και κανένας από τους τέσσερις παράγοντες δεν αναλύεται παραπέρα. Εκεί ένας αριθμός που δεν αναλύεται, όπως ο \(2\), δεν έχει απαραίτητα τη βασική ιδιότητα των πρώτων: διαιρεί το γινόμενο \((1+\sqrt{-5})(1-\sqrt{-5})\) χωρίς να διαιρεί κάποιον παράγοντα.</div>
```
Evidence: norm a²+5b²: values 2 and 3 are not attained, norms of 2, 3, 1±√−5 are 4, 9, 6, 6, so all four are irreducible; (1±√−5)/2 are not of the form a+b√−5; product computed 6.

## 31 — Basel problem
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Το άθροισμα των αντιστρόφων των τετραγώνων όλων των θετικών ακεραίων είναι\[\sum_{k=1}^{\infty}\frac{1}{k^2}=1+\frac14+\frac19+\cdots=\frac{\pi^2}{6}.\]Στην εικόνα το αποτέλεσμα γράφεται \(\frac{\tau^2}{24}\), με \(\tau=2\pi\). Η τιμή είναι η ίδια, περίπου \(1{,}6449\).</div><div style="text-align: justify;">Το ποτήρι δίνει στο άθροισμα γεωμετρική μορφή. Η καμπύλη\[y=\frac{1}{\sqrt{2(1+x^6)}},\qquad x\ge0,\]περιστρέφεται γύρω από τον άξονα \(x\). Το στερεό που προκύπτει έχει πόδι απείρου μήκους, αλλά πεπερασμένο όγκο:\[V=\pi\int_0^{\infty}\frac{dx}{2(1+x^6)}=\frac{\pi^2}{6}.\]Στο σχέδιο το πόδι έχει κοπεί και έχει προστεθεί βάση.</div><div style="text-align: justify;">Το πρόβλημα έθεσε ο Pietro Mengoli στα μέσα του 17ου αιώνα και το έλυσε ο Leonhard Euler το 1734.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/Analysis/Basel/TotDBasel.pdf: Σ1/k² = τ²/24; «the rotation of the curve y = 1/√(2(1 + x6)) through τ radians, giving the champagne coupe … (the base has been added). If the stem is extended to become infinitely long then the volume … is τ²/24»; «posed in the 1640s by Pietro Mengoli», «(1734) Euler». Wikipedia «Basel problem»: «first posed by Pietro Mengoli in 1650 and solved by Leonhard Euler in 1734» (the sources differ on the first date, hence «στα μέσα του 17ου αιώνα»). mpmath: π∫0^∞ dx/(2(1+x^6)) = 1.64493406684823 = π²/6.

OLD:
```
alt="THEOREM OF THE DAY: The Basel Problem"
```
NEW:
```
alt="Ποτήρι σαμπάνιας ως στερεό εκ περιστροφής και ο τύπος του αθροίσματος των αντιστρόφων των τετραγώνων"
```
Evidence: image th4i/31_00.jpg viewed; the title in the alt text is replaced by a description.

## 32 — Euler partition identity
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Οι διαμερίσεις ενός θετικού ακεραίου \(n\) σε διαφορετικούς προσθετέους είναι όσες οι διαμερίσεις του σε περιττούς προσθετέους, όπου επιτρέπονται επαναλήψεις. Ο Euler το δημοσίευσε το 1748.</div><div style="text-align: justify;">Για \(n=6\) είναι τέσσερις από κάθε είδος. Με διαφορετικούς προσθετέους:\[6,\quad 5+1,\quad 4+2,\quad 3+2+1.\]Με περιττούς προσθετέους:\[\begin{gathered}5+1,\quad 3+3,\quad 3+1+1+1,\\1+1+1+1+1+1.\end{gathered}\]</div><div style="text-align: justify;">Ο τροχός της εικόνας μετατρέπει το πρώτο είδος στο δεύτερο. Κάθε άρτιος αντικαθίσταται από ίσους περιττούς, όσους λέει ο αριθμός πάνω στο βέλος: ο \(20\) γίνεται \(5+5+5+5\) και ο \(24\) γίνεται οκτώ τριάρια. Οι περιττοί μένουν όπως είναι. Οι αστερίσκοι σημειώνουν τη διαμέριση\[\begin{aligned}100={}&1+2+3+6+7\\&+10+11+18+20+22.\end{aligned}\]Από αυτήν προκύπτουν τρία \(1\), τρία \(3\), έξι \(5\), ένα \(7\), δύο \(9\) και τρία \(11\), με άθροισμα πάλι \(100\). Η διαδικασία αντιστρέφεται, γι’ αυτό τα δύο πλήθη είναι ίσα.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/CombinatorialTheory/EulerPartition/TotDEulerPartition.pdf: statement, «Leonhard Euler’s 1748 identity», input 1 + 2 + 3 + 6 + 7 + 10 + 11 + 18 + 20 + 22 = 100. Computed by enumeration: distinct/odd counts for n=5,6,7,10 are 3/3, 4/4, 5/5, 10/10; every arrow of the picture satisfies even = odd × label (2=1·2, 4=1·4, 6=3·2, 8=1·8, 10=5·2, 12=3·4, 14=7·2, 16=1·16, 18=9·2, 20=5·4, 22=11·2, 24=3·8); output 1×3, 3×3, 5×6, 7×1, 9×2, 11×3, sum 100. The stars stand at 1, 2, 3, 6, 7, 10, 11, 18, 20, 22.

OLD:
```
alt="THEOREM OF THE DAY: Euler’s Partition Identity"
```
NEW:
```
alt="Τροχός με τους αριθμούς από 1 έως 24 και βέλη που οδηγούν κάθε άρτιο σε έναν περιττό"
```
Evidence: image th4i/32_00.jpg viewed; the title in the alt text is replaced by a description.

## 33 — Three-distance theorem
OLD:
```
<div style="text-align: justify;">Click on the image.</div>
```
NEW:
```
<div style="text-align: justify;"><b>Θεώρημα.</b> Έστω \(\alpha\) άρρητος στο διάστημα \((0,1)\) και \(N\) θετικός ακέραιος. Τα σημεία \(0,\alpha,2\alpha,\ldots,N\alpha\), τοποθετημένα διαδοχικά πάνω σε κύκλο με περιφέρεια \(1\), τον χωρίζουν σε \(N+1\) τόξα. Τα μήκη των τόξων παίρνουν δύο ή τρεις διαφορετικές τιμές. Αν είναι τρεις, η μεγαλύτερη ισούται με το άθροισμα των άλλων δύο.</div><div style="text-align: justify;">Η θέση του \(k\alpha\) στον κύκλο είναι το κλασματικό του μέρος. Στην εικόνα το \(\alpha\) είναι η σταθερά Euler–Mascheroni \(\gamma\approx0{,}5772\) με \(N=53\), και φαίνεται λίγο λιγότερο από το μισό διάστημα \((0,1)\). Οι κίτρινες κουκκίδες στον οριζόντιο άξονα είναι τα κλασματικά μέρη των \(k\gamma\) και το ύψος κάθε αστερίσκου είναι το ακέραιο μέρος του \(k\gamma\).</div><div style="text-align: justify;">Οι αποστάσεις γειτονικών σημείων είναι μόνο τρεις:\[\begin{aligned}26\gamma-15&\approx0{,}0076,\\26-45\gamma&\approx0{,}0253,\\11-19\gamma&\approx0{,}0329,\end{aligned}\]και η τρίτη είναι το άθροισμα των δύο πρώτων.</div><div style="text-align: justify;">Το θεώρημα ήταν εικασία του Hugo Steinhaus. Το απέδειξαν τη δεκαετία του 1950 ο Stanisław Świerczkowski, η Vera Sós και ο János Surányi.</div><div style="text-align: justify;">Πατώντας στην εικόνα ανοίγει η σελίδα του Theorem of the Day (PDF, στα αγγλικά).</div>
```
Evidence: PDF https://www.theoremoftheday.org/NumberTheory/ThreeDistance/TotDThreeDistance.pdf: statement, N = 53, distances {−45γ + 26, −19γ + 11, 26γ − 15}. Computed for N=53: gaps 0.007607287, 0.025295079, 0.032902367; 0.0076+0.0253=0.0329; the points of the picture (e.g. (0.008, 15) for k=26, (0.015, 30) for k=52, (0.154, 1) for k=2) agree. Wikipedia «Three-gap theorem»: «the largest of the three always equals the sum of the other two»; «conjectured by Hugo Steinhaus, and its first proofs were found in the late 1950s by Vera T. Sós, János Surányi, and Stanisław Świerczkowski». Whether γ is irrational is not known, but the distances of the picture were computed directly, so the text claims nothing about it.

OLD:
```
alt="THEOREM OF THE DAY: The Three-Distance Theorem"
```
NEW:
```
alt="Αστερίσκοι και κίτρινες κουκκίδες στις θέσεις των κλασματικών μερών των πολλαπλασίων της σταθεράς γ"
```
Evidence: image th4i/33_00.jpg viewed; the title in the alt text is replaced by a description.

## DUP 30 th2#43
KEEP 655144023589134749 (https://www.eisatopon.gr/2025/07/blog-post_1203.html, live 200, Greek, with example, Euclid's lemma and exercise) / DELETE 5552003269708586951 (#30). Reason: two English sentences and a MathType card with the same statement, nothing of its own; the theorem also has Greek posts th1 #49, th2 #18, th9 #27. If the coordinator prefers to keep it, the edits under «## 30» turn it into a correct Greek post.

## TITLE 17: Συναρτήσεις στάθμευσης: Γιατί το πλήθος τους είναι (n+1)ⁿ⁻¹
## TITLE 18: Θεμελιώδες θεώρημα της άλγεβρας: Κάθε πολυώνυμο έχει ρίζα στους μιγαδικούς
## TITLE 19: Θεώρημα Lutz–Nagell: Τα ρητά σημεία πεπερασμένης τάξης έχουν ακέραιες συντεταγμένες
## TITLE 20: Το εμβαδόν του συνόλου Mandelbrot και το θεώρημα Stokes (βίντεο)
## TITLE 21: Θεώρημα Gruenberg: Μηδενοδύναμες ομάδες χωρίς στρέψη και πεπερασμένες p-ομάδες
## TITLE 22: Θεωρήματα Πάππου–Guldin: Εμβαδόν και όγκος στερεού εκ περιστροφής, όπως ο τόρος
## TITLE 23: Theorema Egregium του Gauss: Η καμπυλότητα δεν αλλάζει όταν λυγίζουμε μια επιφάνεια
## TITLE 24: Τύπος του Euler e^(iθ) = cos θ + i sin θ: Οι τιμές του πάνω στον μοναδιαίο κύκλο
## TITLE 25: Γινόμενο του Wallis για το π/2: Σύγκριση με τους τύπους των Leibniz και Viète
## TITLE 26: Θεώρημα του Bondy: n διαφορετικά υποσύνολα ξεχωρίζουν και με ένα στοιχείο λιγότερο
## TITLE 27: Ταυτότητες Girard–Newton: Αθροίσματα δυνάμεων και συμμετρικά πολυώνυμα
## TITLE 28: Λήμμα της χειραψίας: Το άθροισμα των βαθμών ενός γραφήματος είναι διπλάσιο των ακμών
## TITLE 29: Αλλαγή μεταβλητών σε διπλό ολοκλήρωμα: Η ιακωβιανή και το ολοκλήρωμα του Gauss
## TITLE 30: Θεμελιώδες θεώρημα της αριθμητικής: Μοναδική ανάλυση κάθε αριθμού σε πρώτους
## TITLE 31: Πρόβλημα της Βασιλείας: Το άθροισμα 1 + 1/4 + 1/9 + … ως όγκος ενός ποτηριού
## TITLE 32: Ταυτότητα διαμερίσεων του Euler: Διαφορετικοί ή περιττοί προσθετέοι, ίδιο πλήθος
## TITLE 33: Θεώρημα των τριών αποστάσεων: Τα πολλαπλάσια ενός άρρητου πάνω σε κύκλο

## UNVERIFIED
None among the new texts. For #20 the description of the video could not be read (YouTube serves no description to scripts), so only its title and channel are reported.

## NOTES
- All PDFs of theoremoftheday.org for 17, 18, 19, 21–29, 31–33 opened (WebFetch, 200); no dead link in the group; the video of #20 is alive (oembed 200).
- #24: the label e^{iτ/10} in the crop shows only the real part ¼(1+√5); the PDF has the full value. The text says so and gives the full value, no new image needed.
- #25: the sheet itself says «John Wallis (1606–1703)»; the correct birth year is 1616 and is written so in the post. The crop has lost the label of the dark curve (Viète), explained in the text.
- #21: the remark of the sheet that every such group is a subgroup of a Heisenberg group was not taken over.
- #22: th1 #24 (Guldin, revised) treats the same theorem in a different way; #22 has its own picture and PDF: keep both.
- #24: th6 #1 is another sheet (Euler's identity) and th9 #29 the case θ = π: keep.
- #25: other Wallis posts exist (label «Αριθμός π»); this one has its own comparison diagram: keep.
- #31: post 2290607735966288025 tells the history; #31 has the sheet and the glass: keep.
- #33: th2 #8 (1653542539850140274) is mainly the story of the proofs; #33 has the sheet and the example with γ: keep both.
- #19: th8 #2 «The Nagell - Lutz Theorem» has the same subject; decide there.

## DESC
- 17: Πόσες συναρτήσεις στάθμευσης υπάρχουν για n αυτοκίνητα σε n θέσεις και πώς αντιστοιχούν σε δέντρα με αριθμημένες κορυφές.
- 18: Η διατύπωση του θεμελιώδους θεωρήματος της άλγεβρας και η παραγοντοποίηση του z³ − z² − 4z − 6 στους μιγαδικούς αριθμούς.
- 19: Τι λέει το θεώρημα Lutz–Nagell για τα ρητά σημεία πεπερασμένης τάξης ελλειπτικής καμπύλης, με ένα σημείο τάξης 7.
- 20: Βίντεο για το εμβαδόν του συνόλου Mandelbrot με το θεώρημα Stokes και τα εμβαδά των δύο μεγαλύτερων κομματιών του.
- 21: Το θεώρημα του Gruenberg για τις πεπερασμένα παραγόμενες μηδενοδύναμες ομάδες χωρίς στρέψη, με παράδειγμα την ομάδα Heisenberg.
- 22: Τα δύο θεωρήματα Πάππου–Guldin για επιφάνειες και στερεά εκ περιστροφής, με εφαρμογή στο εμβαδόν και τον όγκο του τόρου.
- 23: Το Theorema Egregium του Gauss για την καμπυλότητα επιφανειών, με παραδείγματα τον κύλινδρο, τη σφαίρα και το αλυσοειδές.
- 24: Ο τύπος του Euler και οι τιμές του e^(iθ) πάνω στον μοναδιαίο κύκλο για γωνίες όπως 36°, 45° και 180°.
- 25: Το άπειρο γινόμενο του Wallis για το π/2 και ένα διάγραμμα που συγκρίνει τη σύγκλισή του με τους τύπους των Leibniz και Viète.
- 26: Το θεώρημα του Bondy για n διαφορετικά υποσύνολα ενός συνόλου με n στοιχεία, με παράδειγμα τον κύβο τεσσάρων διαστάσεων.
- 27: Οι ταυτότητες Girard–Newton και μια εφαρμογή τους: πόσα δέντρα συνδέουν τις πέντε κορυφές ενός πλήρους γραφήματος.
- 28: Το λήμμα της χειραψίας για γραφήματα και πώς μετράμε με αυτό τις ακμές ενός μπερδεμένου σχεδίου.
- 29: Το θεώρημα αλλαγής μεταβλητών για διπλά ολοκληρώματα και ο υπολογισμός του ολοκληρώματος του Gauss με πολικές συντεταγμένες.
- 30: Κάθε ακέραιος μεγαλύτερος από το 1 γράφεται με έναν μόνο τρόπο ως γινόμενο πρώτων αριθμών, αν δεν μετρά η σειρά.
- 31: Το άθροισμα των αντιστρόφων των τετραγώνων και ένα ποτήρι, στερεό εκ περιστροφής, που ο όγκος του είναι ίσος με αυτό.
- 32: Γιατί ένας ακέραιος έχει τόσες διαμερίσεις σε διαφορετικούς προσθετέους όσες και σε περιττούς, με μια αντιστοιχία σε τροχό.
- 33: Τα πολλαπλάσια ενός άρρητου χωρίζουν τον κύκλο σε τόξα με δύο ή τρία διαφορετικά μήκη: παράδειγμα με τη σταθερά Euler–Mascheroni.
