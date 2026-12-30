# un5 group D: posts 75–100

KEEP: un5#75 6192125332014843732, un5#77 290506734453685007, un5#79 8653399406123926284, un5#80 7598592260774647879, un5#81 1300923787309581379, un5#82 3829862805660163862, un5#84 6358917248032574842, un5#85 3819698990476080674, un5#86 3437295276960260234, un5#87 6762611071813500804, un5#88 7301439723843825505, un5#90 2868950293308903039, un5#91 7730422088823265299, un5#92 3517040539911228994, un5#93 5244799476724475752, un5#94 7887344124753561179, un5#95 425316482624987134, un5#96 7518407574615064596, un5#97 5813228980811307607, un5#99 6338896056361031220, un5#100 229059670973411621.
KEEP outside the batch: 6586793592685388991, 4104565858904721169, 5248913503961417807, 5475188905133223117, 8277259405352309615.
DELETE: un5#76 3766416368417896896, un5#78 5754248989137770977, un5#83 1499977980685253118, un5#89 21679394480496409, un5#98 4905632690983778309.

## DUP un5#76 3766416368417896896 live 6586793592685388991
KEEP 6586793592685388991, DELETE un5#76 3766416368417896896. Same limit lim sin x/x = 1; #76 is one line («Να αποδειχθεί») with the usual sector figure, the live post has the full proof by areas from the same kind of figure. Five more live posts treat the limit.

## DUP un5#78 5754248989137770977 live 4104565858904721169
KEEP 4104565858904721169, DELETE un5#78 5754248989137770977. Grandi's series with brackets, Cesàro, Abel, Euler, from the same source (matematiksel.org); the live post explains more exactly (partial sums, why the grouping fails). The story of Grandi is also in the live post 4553444799833659773. #78 calls ½ «η πιο αποδεκτή προσέγγιση» and credits Euler with the methods of Cesàro and Abel, which is wrong.

## DUP un5#83 1499977980685253118 live 5248913503961417807
KEEP 5248913503961417807, DELETE un5#83 1499977980685253118. The Mathot point; the live post has definition, figure and proof for the sides. #83 has only the statement, with the two perpendiculars from the midpoints of the diagonals in addition: these go, with proof, into the kept post (un5_live_D.md).

## DUP un5#89 21679394480496409 live 5475188905133223117
KEEP 5475188905133223117, DELETE un5#89 21679394480496409. Two lines on Laurent Schwartz (born 5 March 1915, distributions, Fields 1950) with a Spanish anniversary picture; the live posts 5475188905133223117 and 714415444866384891 contain all this. The birth date goes into the kept post (un5_live_D.md).

## DUP un5#98 4905632690983778309 live 8277259405352309615
KEEP 8277259405352309615, DELETE un5#98 4905632690983778309. The same equality (27/8)^(9/4) = (9/4)^(27/8); #98 is only the formula, the live post explains it with 3/2.

The five kept posts outside the batch answer 200 (curl) and are not marked DELETE in un1–un4. #96 is no duplicate of 7544028270447289371 and 5356603180311144633 (those use √−1, this one a division by cos²x = 0); #85 and #86 have different numbers; no other post in all5.json has the content of the remaining ones.


## 75 — minimum of sin³x/cos x + cos³x/sin x
OLD:
```
$f(x)=\frac{sin^{3}x}{cosx}+\frac{cos^{3}x}{sinx}$
```
NEW:
```
$f(x)=\frac{\sin^{3}x}{\cos x}+\frac{\cos^{3}x}{\sin x}$
```
Evidence: LaTeX: the function names were set as products of letters.

OLD:
```
$0&lt;x&lt;\frac{π}{2}$
```
NEW:
```
$0\lt x\lt\frac{\pi}{2}$
```
Evidence: LaTeX.

OLD:
```
<span style="background-color: #38761d; color: #ffe599; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span style="background-color: red; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Κάνουμε τα κλάσματα ομώνυμα: $$f(x)=\frac{\sin^4x+\cos^4x}{\sin x\cos x}.$$</p>
<p>Θέτουμε $p=\sin x\cos x=\frac{1}{2}\sin 2x$, οπότε $0\lt p\leq\frac{1}{2}$. Επειδή $\sin^4x+\cos^4x=1-2p^2$, είναι $$f(x)=\frac{1}{p}-2p.$$</p>
<p>Η παράσταση αυτή μικραίνει όταν το $p$ μεγαλώνει. Άρα η ελάχιστη τιμή εμφανίζεται για $p=\frac{1}{2}$, δηλαδή για $x=\frac{\pi}{4}$, και είναι $2-1=1$.</p>
</details>
```
Evidence: The old banner («Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com») is not part of the problem; the answer takes its place. numpy, 2·10⁶ points in (0, π/2): minimum 1.0 at x = 0.785398 = π/4.


## 77 — the integral of eˣ sin x and the toy train
OLD:
```
alt="Integrating $e^x sinx$ by parts"/></a></div>
```
NEW:
```
alt="Κινούμενη εικόνα: ρομποτικός βραχίονας βάζει μπροστά από ένα κόκκινο τρενάκι το κομμάτι της γραμμής που μόλις άφησε πίσω του"/></a></div>
<div><p>Ένα ρομπότ παίρνει το κομμάτι της γραμμής πίσω από το τρενάκι και το βάζει μπροστά του. Το τρενάκι προχωρά, αλλά η γραμμή είναι πάντα η ίδια. Κάτι παρόμοιο συμβαίνει όταν υπολογίζουμε το $$I=\int e^x\sin x\,dx$$ με ολοκλήρωση κατά παράγοντες.</p>
<p>Την πρώτη φορά βρίσκουμε $$I=e^x\sin x-\int e^x\cos x\,dx.$$ Τη δεύτερη φορά το νέο ολοκλήρωμα γίνεται $$\int e^x\cos x\,dx=e^x\cos x+I.$$ Ξαναβρήκαμε το $I$, από το οποίο ξεκινήσαμε.</p>
<p>Αυτό δεν είναι αδιέξοδο. Αντικαθιστούμε και λύνουμε ως προς $I$:</p>
<div>$$\begin{aligned}2I&amp;=e^x(\sin x-\cos x),\\ I&amp;=\frac{e^x(\sin x-\cos x)}{2}+c.\end{aligned}$$</div>
</div>
```
Evidence: The GIF (261 frames) was viewed in 16 frames: the arm moves the last track piece to the front. The post had no text and an English title. sympy: d/dx[eˣ(sin x − cos x)/2] − eˣ sin x = 0.


## 79 — why QWERTY
OLD:
```
alt="Tο πληκτρολόγιο"
```
NEW:
```
alt="Ελληνικό πληκτρολόγιο στην οθόνη: η πρώτη σειρά γραμμάτων είναι Ε, Ρ, Τ, Υ, Θ, Ι, Ο, Π"
```
Evidence: The picture was viewed; the old alt text only repeated the title. The old one also had a Latin T.

OLD:
```
δεν είναι στην σειρά και είναι μπερδεμένα;</div>
```
NEW:
```
δεν είναι στη σειρά και είναι μπερδεμένα;</div>
<details><summary>Απάντηση</summary>
<p>Η διάταξη ήρθε από τις γραφομηχανές. Το πρώτο μοντέλο του Αμερικανού Christopher Latham Sholes είχε τα γράμματα σε αλφαβητική σειρά. Μετά από πολλές δοκιμές προέκυψε η διάταξη QWERTY, που πουλήθηκε με τις γραφομηχανές Remington από το 1874 και διαδόθηκε με το μοντέλο Remington No. 2 του 1878. Οι υπολογιστές και τα κινητά την κράτησαν.</p>
<p>Για το πώς διαλέχτηκαν οι θέσεις υπάρχουν δύο εξηγήσεις. Η πιο γνωστή λέει ότι τα γράμματα που γράφονται συχνά μαζί απομακρύνθηκαν, για να μη μπλέκουν οι μοχλοί της μηχανής. Οι ερευνητές Koichi και Motoko Yasuoka την αμφισβητούν: υποστηρίζουν ότι η διάταξη διαμορφώθηκε από τις ανάγκες των τηλεγραφητών.</p>
<p>Στο ελληνικό πληκτρολόγιο τα περισσότερα γράμματα μπήκαν στο πλήκτρο του αντίστοιχου λατινικού: Ε στο E, Ρ στο R, Τ στο T, Υ στο Y, Ι στο I, Ο στο O, Π στο P.</p>
</details>
```
Evidence: https://en.wikipedia.org/wiki/QWERTY : «The first model constructed by Sholes used a piano-like keyboard with two rows of characters arranged alphabetically»; «sold by E. Remington and Sons from 1874. The layout became popular with the success of the Remington No. 2 of 1878». https://www.smithsonianmag.com/arts-culture/fact-of-fiction-the-legend-of-the-qwerty-keyboard-49863249/ : jamming is a «popular theory», contested by Yasuoka and Yasuoka (2011), who point to telegraph operators. Greek letters: read off the picture of the post.


## 80 — order e³, 3ᵉ, e^π, πᵉ, 3^π, π³
OLD:
```
\[e^3,3^e,e^{\pi},\pi^e,3^{\pi},\pi^3\]
```
NEW:
```
\[e^3,\ 3^e,\ e^{\pi},\ \pi^e,\ 3^{\pi},\ \pi^3\]
```
Evidence: Layout: spaces after the commas.

OLD:
```
<span style="background-color: #38761d; color: #ffe599; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;</span><span style="background-color: red; color: #333333; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #f3f3f3;">&nbsp;www</span></span><span style="background-color: red; color: white; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">.eisatopon.blogspot.com &nbsp; &nbsp;&nbsp;</span>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>\[3^e\lt e^3\lt \pi^e\lt e^{\pi}\lt \pi^3\lt 3^{\pi}\]</p>
<p>Η συνάρτηση \(g(x)=\dfrac{\ln x}{x}\) είναι γνησίως φθίνουσα στο \([e,+\infty)\). Άρα για \(e\leq a\lt b\) είναι \(b\ln a\gt a\ln b\), δηλαδή \(a^b\gt b^a\). Αφού \(e\lt 3\lt\pi\), έχουμε \(e^3\gt 3^e\), \(e^{\pi}\gt\pi^e\) και \(3^{\pi}\gt\pi^3\).</p>
<p>Μένουν δύο συγκρίσεις, με \(\ln\pi\approx 1{,}1447\):<br />\(e\ln\pi\approx 3{,}11\gt 3\), άρα \(\pi^e\gt e^3\).<br />\(3\ln\pi\approx 3{,}43\gt\pi\), άρα \(\pi^3\gt e^{\pi}\).</p>
<p>Κατά προσέγγιση οι έξι αριθμοί είναι 19,81, 20,09, 22,46, 23,14, 31,01 και 31,54.</p>
</details>
```
Evidence: The old banner («Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com») is not part of the problem; the answer takes its place. mpmath, 30 digits: 3^e 19.81299075, e^3 20.08553692, π^e 22.45915772, e^π 23.14069263, π^3 31.00627668, 3^π 31.5442807; e ln π = 3.1116984, 3 ln π = 3.4341897.


## 81 — sin²x and cos²x as a couple
OLD:
```
alt="Ρομαντική σειρά μαθηματικών: 'Αν ήμουν $sin^2 x$ και εσύ $cos^2 x$, μαζί θα ήμασταν ΕΝΑ!'"/></a></div>
```
NEW:
```
alt="Παλιά έγχρωμη εικόνα με ένα ζευγάρι: άνδρας με παπιγιόν και γυναίκα με λουλούδια στα μαλλιά"/></a></div>
<div>
<p style="text-align: center;"><i>«Αν ήμουν $\sin^2x$ και εσύ $\cos^2x$, μαζί θα ήμασταν ένα!»</i></p>
<p>Το αστείο στηρίζεται στη βασική τριγωνομετρική ταυτότητα, που ισχύει για κάθε γωνία $x$: $$\sin^2x+\cos^2x=1.$$</p>
<p>Προκύπτει από το Πυθαγόρειο θεώρημα. Σε ορθογώνιο τρίγωνο με υποτείνουσα 1 και οξεία γωνία $x$, οι κάθετες πλευρές είναι $\sin x$ και $\cos x$. Για παράδειγμα, αν $x=30^\circ$, τα δύο τετράγωνα είναι $\frac14$ και $\frac34$.</p>
</div>
```
Evidence: The phrase stood only in the title and, with raw LaTeX, in the alt text. sin²30° + cos²30° = 1/4 + 3/4 = 1. The picture has no words. The credit to C. Pickover stays; the phrase is not attributed to him in the text, because it is found without author in many lists (e.g. onlycaptions.com).


## 82 — quadrilateral with perpendicular diagonals
OLD:
```
να δειχθεί ότι: 4PM\bot PE$, όπου $M4 το μέσο του τμήματος $KL$ και $E\equiv AB\cap DC$.
```
NEW:
```
να δειχθεί ότι $PM\bot PE$, όπου $M$ το μέσο του τμήματος $KL$ και $E\equiv AB\cap DC$.
```
Evidence: Broken LaTeX: «4» was typed for «$» twice. The figure shows PM ⊥ PE with M between K and L.

OLD:
```
τυχούσας ευθείας $\left( \varepsilon \right)\bot PZ$,
```
NEW:
```
ευθείας $\left( \varepsilon \right)\bot PZ$, που δεν περνά από το $P$,
```
Evidence: If ε passes through P, then K = L = M = P and the angle has no meaning.

OLD:
```
alt="Μια ιδιότητα τετραπλεύρου με κάθετες διαγωνίους"
```
NEW:
```
alt="Τετράπλευρο ABCD με κάθετες διαγωνίους στο P, τα σημεία E και Z όπου τέμνονται οι προεκτάσεις των απέναντι πλευρών και η ευθεία (ε) με τα K, M, L"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
">mathematica</a></div>
```
NEW:
```
">mathematica</a></div>
<details><summary>Απάντηση</summary>
<p>Βάζουμε άξονες με αρχή το $P$: $A(a,0)$, $C(c,0)$ στον έναν και $B(0,b)$, $D(0,d)$ στον άλλο.</p>
<p>Οι ευθείες $AD$ και $BC$ έχουν εξισώσεις $\frac{x}{a}+\frac{y}{d}=1$ και $\frac{x}{c}+\frac{y}{b}=1$. Αφαιρώντας βρίσκουμε ότι το $Z$ είναι πάνω στην ευθεία $$x\left(\frac1a-\frac1c\right)=y\left(\frac1b-\frac1d\right).$$</p>
<p>Με τον ίδιο τρόπο, από τις $AB$ και $DC$, το $E$ είναι πάνω στην ευθεία $$x\left(\frac1a-\frac1c\right)=-y\left(\frac1b-\frac1d\right).$$</p>
<p>Άρα, αν το $PZ$ έχει διεύθυνση $(u,v)$, το $PE$ έχει διεύθυνση $(-u,v)$: οι δύο ευθείες είναι συμμετρικές ως προς τις διαγωνίους.</p>
<p>Η $(\varepsilon)$ έχει εξίσωση $ux+vy=k$ με $k\neq 0$. Επομένως $K\left(\frac{k}{u},0\right)$, $L\left(0,\frac{k}{v}\right)$ και $M\left(\frac{k}{2u},\frac{k}{2v}\right)$. Το εσωτερικό γινόμενο του $\overrightarrow{PM}$ με το $(-u,v)$ είναι $-\frac{k}{2}+\frac{k}{2}=0$, άρα $PM\bot PE$.</p>
</details>
```
Evidence: sympy, general a, b, c, d, k: PM·PE = 0; Z = (ac(b−d), bd(a−c))/(ab−cd), E = (−ac(b−d), bd(a−c))/(ad−bc).


## 84 — permutations of four letters
OLD:
```

Mε πόσους τρόπους μπορούμε να μεταθέσουμε τέσσερα γράμματα;
```
NEW:
```

Με πόσους τρόπους μπορούμε να βάλουμε στη σειρά τέσσερα διαφορετικά γράμματα;
```
Evidence: «Mε» had a Latin M; the letters must be different, otherwise there are fewer arrangements.

OLD:
```
alt="▪ 7 - Μαθηματικό κουίζ"
```
NEW:
```
alt="Κίτρινο προσωπάκι που σκέφτεται, με δύο γαλάζια ερωτηματικά"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
$\frac{4(3 −1)}{2} = 4$
```
NEW:
```
$\frac{4(3-1)}{2} = 4$
```
Evidence: LaTeX minus.

OLD:
```
<span style="background-color: #38761d; color: #ffe599; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span style="background-color: red; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Σωστό είναι το c. Για την πρώτη θέση έχουμε 4 επιλογές, για τη δεύτερη 3, για την τρίτη 2 και για την τέταρτη 1. Συνολικά $$4!=4\cdot 3\cdot 2\cdot 1=24.$$</p>
<p>Αν κάποια γράμματα ήταν ίδια, οι διαφορετικές σειρές θα ήταν λιγότερες. Τα γράμματα Α, Α, Β, Γ, για παράδειγμα, μπαίνουν στη σειρά με $\frac{4!}{2!}=12$ τρόπους.</p>
</details>
```
Evidence: The old banner («Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com») is not part of the problem; the answer takes its place. python itertools: 24 permutations of ABCD, 12 distinct of AABC; 4(3−1)/2 = 4 and 4!3!2!1! = 288 as in the options.


## 85 — 16 letters, 5–6–16–2
OLD:
```
alt="▪ 17 - Από το Α ως το R"
```
NEW:
```
alt="Η λέξη Math γραμμένη κάθετα σε γαλάζιο φόντο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
$E + F    =    6    =    G – H$
```
NEW:
```
$E + F    =    6    =    G - H$
```
Evidence: A dash stood for the minus sign.

OLD:
```
P ÷ R$
```
NEW:
```
P\div R$
```
Evidence: LaTeX.

OLD:
```
έτσι ώστε οι ισότητες να είναι αληθείς. Κάθε ψηφίο μπορεί να χρησιμοποιηθεί το πολύ δύο φορές.
```
NEW:
```
έτσι ώστε οι ισότητες να είναι αληθείς. Κάθε ψηφίο μπορεί να χρησιμοποιηθεί το πολύ δύο φορές. Αρκεί μία λύση.
```
Evidence: The problem has more than one solution (brute force).

OLD:
```
<span style="background-color: #38761d; color: #ffe599; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span style="background-color: red; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Μία λύση είναι:<br />$0+5=5=2+3$<br />$1+5=6=7-1$<br />$7+9=16=4\times 4$<br />$0+2=2=6\div 3$</p>
<p>Τα 0, 1, 2, 3, 4, 5 και 7 μπαίνουν από δύο φορές, τα 6 και 9 από μία. Το 8 δεν χρησιμοποιείται.</p>
<p>Αν δεν μετράμε την αλλαγή σειράς στα αθροίσματα και στο γινόμενο, ούτε την ανταλλαγή των $A+B$ και $C+D$, υπάρχουν 10 λύσεις.</p>
</details>
```
Evidence: The old banner («Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com») is not part of the problem; the answer takes its place. python, full search: 640 assignments, 10 up to order of addends/factors and exchange of A+B with C+D; the printed one is in the list.


## 86 — 16 letters, 5–3–10–1
OLD:
```
alt="▪ 16 - Από το Α ως το R"
```
NEW:
```
alt="Η λέξη Math γραμμένη κάθετα σε γαλάζιο φόντο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
G – H$
```
NEW:
```
G - H$
```
Evidence: A dash stood for the minus sign.

OLD:
```
P ÷ R$
```
NEW:
```
P\div R$
```
Evidence: LaTeX.

OLD:
```
Κάθε ψηφίο μπορεί να χρησιμοποιηθεί το πολύ δύο φορές.
```
NEW:
```
Κάθε ψηφίο μπορεί να χρησιμοποιηθεί το πολύ δύο φορές. Αρκεί μία λύση.
```
Evidence: The problem has more than one solution (brute force).

OLD:
```
<span style="background-color: #38761d; color: #ffe599; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;&nbsp;www.eisatopon.blogspot.com &nbsp;</span><span style="background-color: red; color: #333333; font-family: 'Trebuchet MS', Trebuchet, sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: white;">&nbsp;&nbsp;</span><span style="color: white;">&nbsp;</span></span>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Μία λύση είναι:<br />$1+4=5=2+3$<br />$0+3=3=8-5$<br />$4+6=10=2\times 5$<br />$0+1=1=7\div 7$</p>
<p>Αν δεν μετράμε την αλλαγή σειράς στα αθροίσματα και στο γινόμενο, ούτε την ανταλλαγή των $A+B$ και $C+D$, υπάρχουν 4 λύσεις. Διαφέρουν μόνο στη διαφορά, που είναι $8-5$ ή $9-6$, και στο πηλίκο, που είναι $7\div 7$ ή ένα από τα $8\div 8$ και $9\div 9$, όποιο ψηφίο μένει ελεύθερο.</p>
</details>
```
Evidence: The old banner («Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com») is not part of the problem; the answer takes its place. python, full search: 512 assignments, 4 up to order: (8−5, 7÷7), (9−6, 7÷7), (8−5, 9÷9), (9−6, 8÷8); all other equations are the same in the four.


## 87 — two million visitors, 2015
OLD:
```
alt="2.000.000 επισκέπτες!"
```
NEW:
```
alt="Στατιστικά της 16ης Νοεμβρίου: 3.832.470 προβολές σελίδων και 2.000.001 επισκέπτες"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Σήμερα 16/11/2015 τα
```
NEW:
```
Σήμερα, 16 Νοεμβρίου 2015, τα
```
Evidence: Date written out.


## 88 — home page, 29 January 2025
OLD:
```
alt="Αποτυπώνοντας μια Στιγμή: Το Eisatopon σήμερα στις 7:43 π.μ"/></a></div>
```
NEW:
```
alt="Στιγμιότυπο ολόκληρης της αρχικής σελίδας, με φόντο ράφια βιβλιοθήκης"/></a></div>
<div>
<p>Έτσι ήταν η αρχική σελίδα του eisatopon στις 29 Ιανουαρίου 2025, στις 7:43 το πρωί. Ο τίτλος στην κορυφή ήταν «Recreational Mathematics AI Challenges» και το φόντο ήταν ράφια με βιβλία.</p>
<p>Στη μέση φαίνονται οι αναρτήσεις εκείνων των ημερών. Ανάμεσά τους είναι μια αλγεβρική παράσταση, ένας πίνακας με τύπους για τον αριθμό π και τα θέματα ρουμανικών διαγωνισμών του 1997. Αριστερά και δεξιά ήταν οι στήλες με τους συνδέσμους.</p>
</div>
```
Evidence: The post was only the picture. The original file (352 × 1600) was viewed enlarged: header text, date «29 Ιανουαρίου 2025», «How to find Pi», «R.M.C. 1997». The hour is from the title of the post.


## 90 — farewell note
OLD:
```
παρότι είναι προϊόν επίπονης, δύσκολης, και συχνά
```
NEW:
```
παρότι είναι προϊόν επίπονης, δύσκολης και συχνά
```
Evidence: Punctuation.

OLD:
```
"παιδιά" που μού έδωσαν
```
NEW:
```
"παιδιά" που μου έδωσαν
```
Evidence: Accent.

OLD:
```
ή και απλά με την ανάγνωση
```
NEW:
```
ή και απλώς με την ανάγνωση
```
Evidence: «απλώς» is the adverb meant.


## 91 — move to eisatopon.gr
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a data-end="477" data-start="433" href="https://www.eisatopon.gr" rel="noopener" target="_new"></a>
```
NEW:
```
<div class="separator" style="clear: both; text-align: center;">
```
Evidence: Empty link with nothing to click.

OLD:
```
alt="🎉 Μετακομίσαμε! Το eisatopon.blogspot.com έγινε eisatopon.gr"
```
NEW:
```
alt="Μπλε αφίσα με τις λέξεις New home, same passion for mathematics! και ένα βέλος από το eisatopon.blogspot.com στο www.eisatopon.gr"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
👉 Από εδώ και στο εξής θα μας βρίσκετε στη νέα μας διεύθυνση:
```
NEW:
```
👉 Από τις 10 Ιουλίου 2025 μας βρίσκετε στη νέα μας διεύθυνση:
```
Evidence: Date of the post (published 2025-07-10), so that the notice can be read later.


## 92 — new design, 2025
OLD:
```
alt="Νέα Αρχή για το Eisatopon / A New Beginning for Eisatopon"
```
NEW:
```
alt="Σκίτσο με μολύβι: άνδρας από πίσω κοιτάζει έναν δρόμο που οδηγεί στον ανατέλλοντα ήλιο, με τίτλο Eisatopon AI"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Με αφορμή ένα σοβαρό τεχνικό πρόβλημα, αποφάσισα
```
NEW:
```
Με αφορμή ένα σοβαρό τεχνικό πρόβλημα, τον Σεπτέμβριο του 2025 αποφάσισα
```
Evidence: Date of the post (2025-09-27).

OLD:
```
Triggered by a serious technical issue, I decided
```
NEW:
```
Triggered by a serious technical issue, in September 2025 I decided
```
Evidence: The same date in the English text.

OLD:
```
will keep coming as usual.
```
NEW:
```
will keep coming … almost as usual.
```
Evidence: The Greek text says «σχεδόν κανονικά».


## 93 — the contrapositive
OLD:
```
<div style="text-align: center;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;"><span style="vertical-align: inherit;">(Α) $Α$&nbsp; &nbsp; &nbsp; (Β) $Β$&nbsp; &nbsp; &nbsp; (Γ) $Γ$&nbsp; &nbsp; &nbsp; (Δ) $Δ$&nbsp; &nbsp; &nbsp; (Ε) $Ε$</span></span></span></span></div>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Η <b>Ε</b>. Είναι η αντιθετοαντίστροφη της αρχικής πρότασης. Οι προτάσεις «αν $p$ τότε $q$» και «αν όχι $q$ τότε όχι $p$» είναι πάντα ισοδύναμες.</p>
<p>Αν χιόνιζε, τα σχολεία θα ήταν κλειστά. Επομένως, όταν δεν είναι κλειστά, δεν χιονίζει. Αντίστροφα, αν ισχύει η Ε και χιονίζει, τα σχολεία δεν μπορεί να είναι ανοιχτά.</p>
<p>Οι υπόλοιπες δεν είναι ισοδύναμες με την αρχική. Αν, για παράδειγμα, μια μέρα δεν χιονίζει και τα σχολεία είναι κλειστά λόγω αργίας, η αρχική πρόταση δεν παραβιάζεται, αλλά οι Γ και Δ παραβιάζονται. Αν χιονίζει και τα σχολεία είναι κλειστά, παραβιάζεται η Α. Αν δεν χιονίζει και τα σχολεία είναι ανοιχτά, παραβιάζεται η Β.</p>
</details>
```
Evidence: Truth table in python (un5D_tt.py): only Ε has the same column as p→q; (p,q) = (0,1) refutes Γ and Δ, (1,1) refutes Α, (0,0) refutes Β. The old row «(Α) Α (Β) Β …» repeated the letters and said nothing.

OLD:
```
alt="Κλειστά σχολεία"
```
NEW:
```
alt="Κίτρινο σχολικό λεωφορείο σταματημένο σε χιονισμένο δρόμο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.


## 94 — age of Demochares
OLD:
```
Ο ∆ηµοχάρης έχει ζήσει ένα τέταρτο της ζωής του σαν αγόρι, ένα πέµπτο σαν νέος, ένα τρίτο σαν άνδρας και έχει µπει εδώ και 13 χρόνια στη γεροντική ηλικία. Πόσων χρονών είναι;
```
NEW:
```
Ο Δημοχάρης έχει ζήσει ένα τέταρτο της ζωής του σαν αγόρι, ένα πέμπτο σαν νέος, ένα τρίτο σαν άνδρας και έχει μπει εδώ και 13 χρόνια στη γεροντική ηλικία. Πόσων χρονών είναι;
```
Evidence: «∆» (increment sign) and «µ» (micro sign) stood for Greek letters. Same words.

OLD:
```
<b>Παλατινή Ανθολογία</b></span></div>
```
NEW:
```
<b>Παλατινή Ανθολογία</b></span> (XIV, 127)</div>
<details><summary>Απάντηση</summary>
<p>Έστω $x$ η ηλικία του. Τότε $$\frac{x}{4}+\frac{x}{5}+\frac{x}{3}+13=x.$$</p>
<p>Επειδή $\frac14+\frac15+\frac13=\frac{47}{60}$, τα 13 χρόνια είναι τα $\frac{13}{60}$ της ζωής του. Άρα $x=60$.</p>
<p>Έζησε 15 χρόνια σαν αγόρι, 12 σαν νέος, 20 σαν άνδρας και 13 στη γεροντική ηλικία. Πράγματι, $15+12+20+13=60$.</p>
</details>
```
Evidence: sympy: x = 60. https://www.proofwiki.org/wiki/Greek_Anthology_Book_XIV:_Metrodorus:_127 : Demochares, «n = n/4 + n/5 + n/3 + 13», 60 years.

OLD:
```
alt="Η ηλικία του Δημοχάρη"
```
NEW:
```
alt="Εξώφυλλο με τον τίτλο Παλατινή Ανθολογία και σχέδιο κίονα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.


## 95 — childhood then and now
OLD:
```
alt="Παιδική ηλικία: τότε και τώρα"/></p>
```
NEW:
```
alt="Σκίτσο σε δύο μέρη: αριστερά, 1980s-90s, παιδιά παίζουν σχοινάκι έξω· δεξιά, 2025, παιδιά σε καναπέ με κινητά, ακουστικά και υπολογιστή"/></p>
<div>
<p>Το σκίτσο βάζει δίπλα δίπλα δύο εικόνες της παιδικής ηλικίας. Αριστερά, στις δεκαετίες του 1980 και του 1990, τρία παιδιά παίζουν έξω και το ένα κάνει σχοινάκι. Δεξιά, το 2025, τρία παιδιά κάθονται στον ίδιο καναπέ και το καθένα κοιτάζει τη δική του οθόνη.</p>
<p>Είναι βέβαια υπερβολή: και τότε υπήρχαν οθόνες και σήμερα υπάρχουν παιδιά που παίζουν έξω. Εσείς ποιο από τα δύο βλέπετε πιο συχνά γύρω σας;</p>
</div>
```
Evidence: The post was only the picture; the text describes what is seen.


## 96 — −1 = 1 from sin⁴x − cos⁴x = 1
OLD:
```
alt="$-1=1$"
```
NEW:
```
alt="Κίτρινο προσωπάκι που σκέφτεται, με δύο ερωτηματικά"
```
Evidence: Raw LaTeX in the alt text.

OLD:
```
Που βρίσκεται το λάθος;</div>
```
NEW:
```
Πού βρίσκεται το λάθος;</div>
<details><summary>Απάντηση</summary>
<p>Στο βήμα από την τέταρτη στην πέμπτη γραμμή. Εκεί διαιρέσαμε και τα δύο μέλη με το $\cos^2x$, που εδώ είναι ίσο με $0$.</p>
<p>Πράγματι, επειδή $\sin^2x+\cos^2x=1$, η αρχική εξίσωση γράφεται $\sin^2x-\cos^2x=1$. Αφαιρώντας τις δύο σχέσεις βρίσκουμε $\cos^2x=0$, δηλαδή $x=\frac{\pi}{2}+k\pi$ με $k$ ακέραιο.</p>
<p>Για αυτά τα $x$ η τέταρτη γραμμή λέει απλώς $0=0$ και δεν επιτρέπεται να απλοποιήσουμε.</p>
</details>
```
Evidence: sympy: sin⁴x − cos⁴x = 1 on [0, 2π] ⇔ x ∈ {π/2, 3π/2}. «Που» needs the accent in a question.


## 97 — a + b/c = 11, b + a/c = 14
OLD:
```
την έκφραση (a+b)/c, αλλά κάνει λάθος στη χρήση παρενθέσεων στην αριθμομηχανή της.
```
NEW:
```
την παράσταση (a+b)/c, αλλά ξεχνά τις παρενθέσεις στην αριθμομηχανή της.
```
Evidence: What she types has no parentheses at all.

OLD:
```
alt="Ένα Λάθος στις Παρενθέσεις Οδηγεί σε Δύο Λάθος Αποτελέσματα – Μπορείς να Βρεις το Σωστό;"
```
NEW:
```
alt="Μαθήτρια γράφει σε λευκό πίνακα, δίπλα ένα μεγάλο κόκκινο ερωτηματικό"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
<p data-end="534" data-start="488"><strong data-end="534" data-start="488">Ποια είναι η σωστή τιμή του <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mo stretchy="false">(</mo><mi>a</mi><mo>+</mo><mi>b</mi><mo stretchy="false">)</mo><mi mathvariant="normal">/</mi><mi>c</mi></mrow><annotation encoding="application/x-tex">(a + b)/c</annotation></semantics></math></span></span>;</strong></p><hr data-end="539" data-start="536" /><h3 data-end="567" data-start="541">🧠 Έξτρα πρόκληση:</h3><p>






</p><p data-end="618" data-start="568">Μπορείς να βρεις τα ακριβή ακέραια <span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mi>a</mi><mo separator="true">,</mo><mi>b</mi><mo separator="true">,</mo><mi>c</mi></mrow><annotation encoding="application/x-tex">a, b, c</annotation></semantics></math></span></span>; 😉</p>

```
NEW:
```
<p><strong>Ποια είναι η σωστή τιμή του $(a+b)/c$;</strong></p><hr />
<p>Μπορείς να βρεις και τους ακέραιους $a$, $b$, $c$;</p>
<details><summary>Απάντηση</summary>
<p>Έχουμε $a+\frac{b}{c}=11$ και $b+\frac{a}{c}=14$. Προσθέτουμε κατά μέλη: $$(a+b)\cdot\frac{c+1}{c}=25,$$ δηλαδή $(a+b)(c+1)=25c$.</p>
<p>Οι διαδοχικοί αριθμοί $c$ και $c+1$ δεν έχουν κοινό διαιρέτη εκτός από το 1. Άρα ο $c+1$ διαιρεί το 25, οπότε $c=4$ ή $c=24$.</p>
<p>Αν $c=24$, τότε $a+b=24$. Αφαιρώντας τις δύο αρχικές σχέσεις βρίσκουμε $(b-a)\cdot\frac{23}{24}=3$, που δεν δίνει ακέραιο $b-a$.</p>
<p>Αν $c=4$, τότε $a+b=20$ και $(b-a)\cdot\frac34=3$, δηλαδή $b-a=4$. Άρα $a=8$, $b=12$, $c=4$ και $$\frac{a+b}{c}=\frac{20}{4}=5.$$</p>
<p>Επαλήθευση: $8+\frac{12}{4}=11$ και $12+\frac{8}{4}=14$.</p>
</details>

```
Evidence: python, all a ≤ 11, b ≤ 14, c < 400: the only solution is (8, 12, 4). The formulas copied from a chat window (MathML with hidden annotation) become normal LaTeX; the heading «Έξτρα πρόκληση» stood over an empty paragraph.


## 99 — f² differentiable
OLD:
```
Η $f ^2$ είναι παραγωγίσιμη, αν και μόνο αν η $f$ είναι παραγωγίσιμη.</div>
```
NEW:
```
Σωστό ή λάθος; Για κάθε συνάρτηση $f:\mathbb{R}\to\mathbb{R}$, η $f^2$ είναι παραγωγίσιμη, αν και μόνο αν η $f$ είναι παραγωγίσιμη.</div>
<details><summary>Απάντηση</summary>
<p>Λάθος. Ισχύει μόνο η μία κατεύθυνση: αν η $f$ είναι παραγωγίσιμη, τότε είναι και η $f^2$, με $$\left(f^2\right)^{\prime}=2f f^{\prime}.$$</p>
<p>Το αντίστροφο δεν ισχύει. Για $f(x)=|x|$ είναι $f^2(x)=x^2$, που είναι παραγωγίσιμη παντού, ενώ η $f$ δεν είναι παραγωγίσιμη στο $0$: οι πλευρικές παράγωγοι εκεί είναι $-1$ και $1$.</p>
<p>Η $f$ μπορεί να μην είναι ούτε συνεχής. Αν $f(x)=1$ για $x\geq 0$ και $f(x)=-1$ για $x\lt 0$, η $f^2$ είναι σταθερή.</p>
</details>
```
Evidence: Chain rule; counterexamples: |x|² = x² (sympy: one-sided derivatives of |x| at 0 are −1 and 1), and the step function with f² = 1. The statement did not say what is asked nor the domain.

OLD:
```
alt="Σωστό ή Λάθος"
```
NEW:
```
alt="Πράσινο σύμβολο για το σωστό και κόκκινο για το λάθος"
```
Evidence: The picture was viewed; the old alt text only repeated the title.


## 100 — empty hypotheses
OLD:
```
<span style="background-color: #38761d; color: #ffe599; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 18px; text-align: justify;">&nbsp;Διασκεδαστικά Μαθηματ</span><span style="background-color: #38761d; color: #333333; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #ffe599;">ικά&nbsp;</span><span style="color: white;">&nbsp;</span></span><span style="background-color: red; color: white; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">&nbsp;</span><span style="background-color: red; color: #333333; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;"><span style="color: #f3f3f3;">&nbsp;www</span></span><span style="background-color: red; color: white; font-family: &quot;trebuchet ms&quot; , &quot;trebuchet&quot; , sans-serif; font-size: 16px; line-height: 22px; text-align: justify;">.eisatopon.blogspot.com &nbsp; &nbsp;&nbsp;</span>
```
NEW:
```
<details><summary>Απάντηση</summary>
<p>Σωστές είναι και οι τέσσερις.</p>
<p>Στην 1) η υπόθεση $0\leq x\leq 0$ ισχύει μόνο για $x=0$, άρα το συμπέρασμα είναι σωστό.</p>
<p>Στις 2), 3) και 4) δεν υπάρχει κανένας αριθμός $x$ που να ικανοποιεί την υπόθεση, αφού θα έπρεπε να είναι $0\lt 0$. Μια πρόταση «αν $p$, τότε $q$» είναι λάθος μόνο όταν η $p$ αληθεύει και η $q$ όχι. Εδώ η $p$ δεν αληθεύει ποτέ, άρα δεν υπάρχει αντιπαράδειγμα και η πρόταση είναι σωστή.</p>
<p>Στα μαθηματικά λέμε ότι τέτοιες προτάσεις αληθεύουν κατά κενό τρόπο. Για τον ίδιο λόγο είναι σωστή και η πρόταση «αν $0\lt x\lt 0$, τότε $x=5$».</p>
</details>
```
Evidence: The old banner («Διασκεδαστικά Μαθηματικά www.eisatopon.blogspot.com») is not part of the problem; the answer takes its place. https://en.wikipedia.org/wiki/Vacuous_truth : «a conditional or universal statement … that is true because the antecedent cannot be satisfied».


## TITLE 75: Ελάχιστη τιμή της f(x) = sin³x/cos x + cos³x/sin x για 0 < x < π/2
## TITLE 77: Ολοκλήρωμα ∫ eˣ sin x dx: Γιατί η ολοκλήρωση κατά παράγοντες μας γυρίζει στην αρχή
## TITLE 79: Γιατί τα γράμματα στο πληκτρολόγιο δεν είναι σε αλφαβητική σειρά; Η διάταξη QWERTY
## TITLE 80: Βάλτε σε αύξουσα σειρά τους αριθμούς e³, 3ᵉ, e^π, πᵉ, 3^π και π³
## TITLE 81: «Αν ήμουν sin²x και εσύ cos²x»: Ένα ερωτικό αστείο με τριγωνομετρική ταυτότητα
## TITLE 82: Τετράπλευρο με κάθετες διαγωνίους στο P και ευθεία ε ⊥ PZ: Αποδείξτε ότι PM ⊥ PE
## TITLE 84: Με πόσους τρόπους μπαίνουν στη σειρά τέσσερα διαφορετικά γράμματα;
## TITLE 85: 16 γράμματα, ψηφία 0–9: A + B = C + D = 5, E + F = G − H = 6, I + J = K × L = 16
## TITLE 86: 16 γράμματα, ψηφία 0–9: A + B = C + D = 5, E + F = G − H = 3, I + J = K × L = 10
## TITLE 87: Δύο εκατομμύρια επισκέπτες στο eisatopon: Τα στατιστικά της 16ης Νοεμβρίου 2015
## TITLE 88: Πώς ήταν η αρχική σελίδα του eisatopon στις 29 Ιανουαρίου 2025: Στιγμιότυπο
## TITLE 90: Τελευταία ανάρτηση ενός συνεργάτη του eisatopon: Μήνυμα στους αναγνώστες (2013)
## TITLE 91: Από το eisatopon.blogspot.com στο eisatopon.gr: Η νέα διεύθυνση από τον Ιούλιο του 2025
## TITLE 92: Το eisatopon αλλάζει εμφάνιση: Ανακοίνωση για τον νέο σχεδιασμό (Σεπτέμβριος 2025)
## TITLE 93: «Αν χιονίζει τότε τα σχολεία είναι κλειστά»: Ποια πρόταση είναι λογικά ισοδύναμη;
## TITLE 94: Η ηλικία του Δημοχάρη: Πρόβλημα με κλάσματα από την Παλατινή Ανθολογία
## TITLE 95: Παιδική ηλικία τότε και τώρα: Σχοινάκι στην αυλή ή οθόνες στον καναπέ; (σκίτσο)
## TITLE 96: «Απόδειξη» ότι −1 = 1 από την εξίσωση sin⁴x − cos⁴x = 1: Πού είναι το λάθος;
## TITLE 97: Ξεχασμένες παρενθέσεις: Αν a + b/c = 11 και b + a/c = 14, πόσο είναι το (a + b)/c;
## TITLE 99: Σωστό ή λάθος: Η f² είναι παραγωγίσιμη αν και μόνο αν η f είναι παραγωγίσιμη;
## TITLE 100: Αν 0 < x < 0, τότε x = 0: Σωστό ή λάθος; Τέσσερις προτάσεις με ανισότητες

## DESC
- 75: Ζητείται η ελάχιστη τιμή της συνάρτησης sin³x/cos x + cos³x/sin x στο πρώτο τεταρτημόριο, με σύντομη λύση χωρίς παραγώγους.
- 77: Ένα τρενάκι που γυρίζει στην ίδια γραμμή δείχνει τι συμβαίνει στο ολοκλήρωμα του eˣ sin x και πώς βγαίνει τελικά το αποτέλεσμα.
- 79: Από τη γραφομηχανή του Sholes και τη Remington ως τα κινητά: πώς προέκυψε η διάταξη QWERTY και τι έγινε με τα ελληνικά γράμματα.
- 80: Έξι δυνάμεις με τους αριθμούς e, 3 και π για σύγκριση. Η λύση χρησιμοποιεί τη μονοτονία της συνάρτησης ln x/x.
- 81: Ένα αστείο για ερωτευμένους μαθηματικούς και η ταυτότητα sin²x + cos²x = 1 που το εξηγεί, με το Πυθαγόρειο θεώρημα.
- 82: Οι διαγώνιοι τετραπλεύρου τέμνονται κάθετα στο P. Μια ευθεία κάθετη στην PZ ορίζει τμήμα KL με μέσο M· αποδεικνύεται ότι PM ⊥ PE.
- 84: Ερώτηση με τέσσερις επιλογές για το πλήθος των μεταθέσεων τεσσάρων διαφορετικών γραμμάτων, με εξήγηση της απάντησης.
- 85: Γρίφος με οκτώ πράξεις και 16 γράμματα, από το A ως το R. Κάθε ψηφίο μπαίνει το πολύ δύο φορές και το τελευταίο αποτέλεσμα είναι 2.
- 86: Γρίφος με οκτώ πράξεις και 16 γράμματα, από το A ως το R. Κάθε ψηφίο μπαίνει το πολύ δύο φορές και το τελευταίο αποτέλεσμα είναι 1.
- 87: Στις 16 Νοεμβρίου 2015 το ιστολόγιο έφτασε τους 2.000.000 επισκέπτες, με 3.832.470 προβολές σελίδων. Ένα ευχαριστώ στους αναγνώστες.
- 88: Εικόνα ολόκληρης της αρχικής σελίδας του ιστολογίου το πρωί της 29ης Ιανουαρίου 2025, με το φόντο της βιβλιοθήκης και τις αναρτήσεις της ημέρας.
- 90: Αποχαιρετιστήριο μήνυμα συνεργάτη του ιστολογίου τον Νοέμβριο του 2013, με άδεια ελεύθερης αναπαραγωγής των κειμένων του με αναφορά στην πηγή.
- 91: Ανακοίνωση του Ιουλίου 2025: το ιστολόγιο απέκτησε δικό του όνομα, η παλιά διεύθυνση οδηγεί αυτόματα στη νέα και όλα τα άρθρα παραμένουν.
- 92: Σύντομη ανακοίνωση στα ελληνικά και στα αγγλικά για την πιο λιτή εμφάνιση που πήρε το ιστολόγιο μετά από ένα τεχνικό πρόβλημα.
- 93: Άσκηση λογικής με πέντε επιλογές: ποια πρόταση λέει ακριβώς το ίδιο με το «αν χιονίζει τότε τα σχολεία είναι κλειστά» και γιατί.
- 94: Ένα τέταρτο της ζωής του αγόρι, ένα πέμπτο νέος, ένα τρίτο άνδρας και 13 χρόνια στα γεράματα. Πρόβλημα ηλικίας που λύνεται με μία εξίσωση.
- 95: Σκίτσο που συγκρίνει τα παιδιά των δεκαετιών 1980 και 1990, που παίζουν έξω, με τα παιδιά του 2025, που κοιτάζουν οθόνες.
- 96: Επτά γραμμές με τριγωνομετρικές ταυτότητες καταλήγουν στο −1 = 1. Ζητείται το βήμα που δεν επιτρέπεται, με την εξήγησή του.
- 97: Η Ελισάβετ πληκτρολογεί χωρίς παρενθέσεις και βρίσκει 11 και 14. Ζητείται η σωστή τιμή και οι θετικοί ακέραιοι a, b, c.
- 99: Ερώτηση για το τετράγωνο μιας συνάρτησης και την παραγωγισιμότητα, με απάντηση, απόδειξη και αντιπαραδείγματα.
- 100: Τέσσερις προτάσεις της μορφής «αν … τότε x = 0», μερικές με υπόθεση που δεν ισχύει ποτέ. Ποιες είναι σωστές στη μαθηματική λογική;

## LABELS
- 75: Συναρτήσεις | Τριγωνομετρία
- 77: Ολοκληρώματα | Χιούμορ
- 79: Γνωρίζετε ότι
- 80: Ανισότητες | αριθμός e | Αριθμός π
- 81: Χιούμορ | Τριγωνομετρία | Ταυτότητες
- 82: Γεωμετρία
- 84: Συνδυαστική
- 85: Γρίφοι | Αριθμογρίφοι
- 86: Γρίφοι | Αριθμογρίφοι
- 87: Ιστοσελίδες
- 88: Ιστοσελίδες
- 90: Ιστοσελίδες
- 91: Ιστοσελίδες
- 92: Ιστοσελίδες
- 93: Λογική
- 94: Γρίφοι | Εξισώσεις | Ιστορικά στοιχεία
- 95: Εκπαίδευση | Διάφορα
- 96: Παράδοξα | Τριγωνομετρία
- 97: Γρίφοι | Συστήματα
- 99: Συναρτήσεις | Ανάλυση
- 100: Μαθηματική λογική | Ανισότητες

## IMG 79
The picture is loaded from techblog.gr, not from Blogger. curl gives 200 image/jpeg (397 × 157), but in Chromium on the live page it did NOT load (net::ERR_BLOCKED_BY_ORB, naturalWidth 0; perhaps a block of headless browsers). Upload the file un5i/79_00.jpg to Blogger and change the address; the post needs it for the paragraph on the Greek letters.

## IMG 91, 92
Keep. AI-made pictures without false statements (address banner; pencil sketch, no real person).

## UNVERIFIED
- #82: the source page (mathematica.gr, topic 56069) shows only a browser check to scripts; the link is left. The statement is proved here.
- #81: the origin of the phrase. WebSearch found it only in lists without author; the post credits C. Pickover for the picture/tweet and this stays.

## NOTES
- #87: 1,749 days before 16 November 2015 is 1 February 2011, but the blog has 118 posts with addresses of December 2010 and January 2011. The number is probably from the visitor counter; I left the owner's text as it is.
- #88: a small screenshot of the old home page, hardly legible. It got a description; if the owner does not want it as a memory of the old design, it can go.
- #87, #88, #90, #91, #92 are news of the blog itself. The old address answers 301 → https://www.eisatopon.gr/ , as #91 says.
- The kept post 6586793592685388991 ends with an advertisement box of portify.gr («Δοκίμασέ το δωρεάν»); not touched.
