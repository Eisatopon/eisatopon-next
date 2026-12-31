## 0 — Η σειρά 1 − 2 + 3 − 4 + …: Μερικά αθροίσματα και η παράδοξη ισότητα του Euler
OLD:
```
In mathematics, $1 − 2 + 3 − 4 + ···$ is an infinite series whose terms are the successive positive integers, given alternating signs.
```
NEW:
```
Η $1-2+3-4+\cdots$ είναι μια άπειρη σειρά με όρους τους διαδοχικούς θετικούς ακεραίους, με εναλλασσόμενα πρόσημα.
```
Evidence: μετάφραση του αγγλικού κειμένου

OLD:
```
Using sigma summation notation the sum of the first m terms of the series can be expressed as
```
NEW:
```
Το άθροισμα των πρώτων $m$ όρων της γράφεται:
```
Evidence: μετάφραση

OLD:
```
$\displaystyle \sum _{n=1}^{m}n(-1)^{n-1}.$</div></div>
```
NEW:
```
$\displaystyle \sum _{n=1}^{m}n(-1)^{n-1}.$</div></div>
<div style="text-align: justify;">Τα μερικά αθροίσματα είναι $1,-1,2,-2,3,-3,\ldots$ Για περιττό $m$ ισούνται με $\frac{m+1}{2}$ και για άρτιο $m$ με $-\frac m2$. Δεν πλησιάζουν κανέναν αριθμό, άρα η σειρά αποκλίνει.</div>
<div style="text-align: justify;">Παρ’ όλα αυτά, στα μέσα του 18ου αιώνα ο Euler έγραψε την παράδοξη ισότητα $1-2+3-4+\cdots=\frac14$. Σήμερα τη δικαιολογούμε με την άθροιση κατά Abel. Για $|x|\lt 1$ ισχύει $1-2x+3x^2-4x^3+\cdots=\frac{1}{(1+x)^2}$, και όταν $x\to1^-$ το όριο είναι $\frac14$. Πρόκειται για γενικευμένη τιμή και όχι για συνηθισμένο άθροισμα.</div>
```
Evidence: python: μερικά αθροίσματα m=1…8· για x=0,99 η σειρά δίνει 0,2525189 = 1/1,99²· Euler και Abel: en.wikipedia.org (ανοίχτηκε)

OLD:
```
Read more »
```
NEW:
```
Διαβάστε περισσότερα στη Wikipedia (στα αγγλικά) »
```
Evidence: μετάφραση· σύνδεσμος 200

## 1 — Σειρά Flint Hills: Το άθροισμα των 1/(n³ημ²n) και ο ρόλος του π
OLD:
```
Ένα μυστήριο συνεχίζεται. Οι άνθρωποι εξακολουθούν να μην γνωρίζουν αν η σειρά Flint Hills συγκλίνει. Ίσως δεν θα το μάθουμε ποτέ.</div>
```
NEW:
```
Η σειρά Flint Hills είναι η</div>
<div>\[\begin{aligned}S_1&=\sum_{n=1}^{\infty}\frac{\csc^2 n}{n^3}\\&=\sum_{n=1}^{\infty}\frac{1}{n^3\,\text{ημ}^2 n}\end{aligned}\]</div>
<div style="text-align: justify;">με το $n$ σε ακτίνια. Το αν συγκλίνει έμεινε για χρόνια ανοιχτό ερώτημα. Όταν το $n$ πλησιάζει πολύ κάποιο πολλαπλάσιο του $\pi$, το $\text{ημ}\,n$ γίνεται σχεδόν μηδέν και ο όρος μεγαλώνει απότομα. Για παράδειγμα, το $\frac{355}{113}$ είναι εξαιρετική προσέγγιση του $\pi$. Έτσι το μερικό άθροισμα πηδά από περίπου $4{,}81$ για $n=354$ σε περίπου $29{,}41$ για $n=355$.</div>
<div style="text-align: justify;">Το ερώτημα συνδέεται με το πόσο καλά προσεγγίζεται ο $\pi$ από κλάσματα, δηλαδή με το μέτρο αρρητότητας $\mu(\pi)$. Ο Alekseyev (2011) έδειξε ότι η σύγκλιση συνεπάγεται $\mu(\pi)\le\frac52$, και ο Meiburg (2022) ότι η σχέση $\mu(\pi)\lt\frac52$ συνεπάγεται σύγκλιση.</div>
<div style="text-align: justify;">Τον Σεπτέμβριο του 2026 ανακοινώθηκε απόδειξη ότι $\mu(\pi)=2$, από την οποία προκύπτει ότι η σειρά συγκλίνει. Την ανακοίνωση έκανε η OpenAI, σε εργασία με ημερομηνία 24 Σεπτεμβρίου 2026, και την καταγράφει το MathWorld.</div>
```
Evidence: mpmath: 4,8074 και 29,4056· Alekseyev, Meiburg και ανακοίνωση: mathworld.wolfram.com/FlintHillsSeries.html και το PDF της εργασίας (ανοίχτηκαν)· η απόδειξη δεν ελέγχθηκε

OLD:
```
Διαβάστε περισσότερα »
```
NEW:
```
Διαβάστε περισσότερα στο MathWorld (στα αγγλικά) »
```
Evidence: σύνδεσμος 200

## 2 — Σειρά Fourier και τετραγωνικό κύμα: Οι τύποι των συντελεστών σε μία εικόνα
OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<div style="text-align: justify;">Η εικόνα δείχνει πώς μια περιοδική συνάρτηση $f$ με περίοδο $2\pi$ προσεγγίζεται από ημίτονα και συνημίτονα:</div>
<div>\[f(x)\approx\frac{a_0}{2}+\sum_{k=1}^{n}\bigl(a_k\,\text{συν}\,kx+b_k\,\text{ημ}\,kx\bigr)\]</div>
<div style="text-align: justify;">Οι συντελεστές είναι:</div>
<div>\[\begin{aligned}a_0&=\frac1\pi\int_{-\pi}^{\pi}f(x)\,dx\\[4pt]a_k&=\frac1\pi\int_{-\pi}^{\pi}f(x)\,\text{συν}\,kx\,dx\\[4pt]b_k&=\frac1\pi\int_{-\pi}^{\pi}f(x)\,\text{ημ}\,kx\,dx\end{aligned}\]</div>
<div style="text-align: justify;">Η μαύρη γραμμή είναι ένα τετραγωνικό κύμα και οι χρωματιστές καμπύλες είναι οι πρώτες προσεγγίσεις του. Αν $f(x)=1$ για $0\lt x\lt\pi$ και $f(x)=-1$ για $-\pi\lt x\lt0$, τότε όλα τα $a_k$ είναι μηδέν και</div>
<div>\[f(x)=\frac4\pi\left(\text{ημ}\,x+\frac{\text{ημ}\,3x}{3}+\frac{\text{ημ}\,5x}{5}+\cdots\right)\]</div>
<div style="text-align: justify;">για κάθε $x$ με $0\lt|x|\lt\pi$.</div>
</article>
```
Evidence: μεταγραφή εικόνας· mpmath: b₁=4/π, b₂=0, b₃=4/(3π), a₁=a₂=0

## 3 — Συντελεστές Fourier: Πώς τους βρίσκουμε με την ορθογωνιότητα (βίντεο)
OLD:
```
</iframe></div></div>
</article>
```
NEW:
```
</iframe></div></div>
<div style="text-align: justify;">Βίντεο του καναλιού Lemmaxiom με αγγλικό τίτλο «Fourier Series Coefficients (In 10 Minutes)», για τους συντελεστές μιας σειράς Fourier.</div>
<div style="text-align: justify;">Δίνουμε εδώ τη βασική ιδέα, που είναι η ορθογωνιότητα. Έστω ότι</div>
<div>\[f(x)=\frac{a_0}{2}+\sum_{n=1}^{\infty}(a_n\,\text{συν}\,nx+b_n\,\text{ημ}\,nx)\]</div>
<div style="text-align: justify;">και ότι η σειρά μπορεί να ολοκληρωθεί όρο προς όρο. Για θετικούς ακεραίους $m,n$ ισχύει:</div>
<div>\[\int_{-\pi}^{\pi}\text{ημ}\,mx\;\text{ημ}\,nx\,dx=\begin{cases}\pi,&m=n\\0,&m\ne n\end{cases}\]</div>
<div style="text-align: justify;">Το ίδιο ισχύει για τα συνημίτονα, ενώ το ολοκλήρωμα του $\text{ημ}\,mx\;\text{συν}\,nx$ είναι πάντα μηδέν. Αν λοιπόν πολλαπλασιάσουμε με $\text{ημ}\,mx$ και ολοκληρώσουμε, μένει μόνο ένας όρος και προκύπτει:</div>
<div>\[b_m=\frac1\pi\int_{-\pi}^{\pi}f(x)\,\text{ημ}\,mx\,dx\]</div>
<div style="text-align: justify;">Με τον ίδιο τρόπο, πολλαπλασιάζοντας με $\text{συν}\,mx$, βρίσκουμε τα $a_m$.</div>
</article>
```
Evidence: oEmbed 200 (τίτλος, κανάλι)· mpmath: ορθογωνιότητα για m,n=1…4

## 4 — Τρεις τρόποι να γράψουμε το 1 με άπειρες σειρές: Γεωμετρική, τηλεσκοπική και e
OLD:
```
<div class="lang-toggle-bar">
      <button class="lang-toggle-btn lang-btn-el active" onclick="setLang('el','98')" type="button">
        <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" alt="Greek flag" class="lang-flag" src="https://flagcdn.com/w20/gr.png" /> Ελληνικά
      </button>
      <button class="lang-toggle-btn lang-btn-en" onclick="setLang('en','98')" type="button">
        <img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,680px);" alt="UK flag" class="lang-flag" src="https://flagcdn.com/w20/gb.png" /> English
      </button>
    </div>
```
NEW:
```

```
Evidence: αφαίρεση κουμπιών γλώσσας μαζί με την αγγλική έκδοση

OLD:
```
<!--🇬🇧 English version-->
    <div class="post-lang post-lang-en" id="post-lang-en-98" lang="en" style="display: none;">

      <h2>Fun, Fun, Fun with the Number One</h2>
      <h3>How to get from e to 1</h3>

      <p>
        The number <strong>1</strong> holds a special place in Number Theory.
        It is the multiplicative identity, the basis of measurement, and the “star”
        of Benford’s Law.
        Often called <strong>unity</strong>, the number 1 is not usually thought of
        as being built from smaller pieces.
        Yet many elegant series converge to 1.
      </p>

      <h3>1. The classic geometric series</h3>

      <p>The infinite geometric series</p>

      <p style="text-align: center;">
        ∑<sub>k=1</sub><sup>∞</sup> 1/2<sup>k</sup> = 1/2 + 1/4 + 1/8 + 1/16 + ⋯
      </p>

      <p>converges to:</p>

      <p style="text-align: center;">
        <strong>(1/2) / (1 − 1/2) = 1.</strong>
      </p>

      <h3>2. A telescoping series that also equals 1</h3>

      <p>The series</p>

      <p style="text-align: center;">
        ∑<sub>k=1</sub><sup>n</sup> 1 / (k<sup>2</sup> + k)
        = ∑<sub>k=1</sub><sup>n</sup> (1/k − 1/(k+1))
      </p>

      <p>expands as:</p>

      <p style="text-align: center;">
        (1 − 1/2) + (1/2 − 1/3) + (1/3 − 1/4) + ⋯ + (1/n − 1/(n+1))
        = 1 − 1/(n+1).
      </p>

      <p>
        Thus, as <strong>n → ∞</strong>:
      </p>

      <p style="text-align: center;">
        ∑<sub>k=1</sub><sup>∞</sup> 1 / (k<sup>2</sup> + k) = 1.
      </p>

      <h3>3. A more “magical” path: from e to 1</h3>

      <p>
        We begin with the familiar series for <strong>1/e</strong>, derived from
        the Taylor expansion of <strong>e<sup>x</sup></strong> at <strong>x = −1</strong>,
        first published by Isaac Newton in 1665:
      </p>

      <p style="text-align: center;">
        1/e = ∑<sub>n=0</sub><sup>∞</sup> (-1)<sup>n</sup> / n!.
      </p>

      <p>Since:</p>

      <p style="text-align: center;">
        <strong>1 = e · (1/e),</strong>
      </p>

      <p>we substitute the series to obtain:</p>

      <p style="text-align: center;">
        1 = e · ∑<sub>n=0</sub><sup>∞</sup> (-1)<sup>n</sup> / n!.
      </p>

      <p>But:</p>

      <p style="text-align: center;">
        e = ∑<sub>m=0</sub><sup>∞</sup> 1 / m!,
      </p>

      <p>so we obtain a double infinite sum / product:</p>

      <p style="text-align: center;">
        1 = (∑<sub>m=0</sub><sup>∞</sup> 1 / m!) · (∑<sub>n=0</sub><sup>∞</sup> (-1)<sup>n</sup> / n!).
      </p>

      <p>
        This expresses 1 using <strong>all natural numbers</strong> through their factorials —
        a surprisingly rich identity for such a simple constant.
      </p>

    </div>

  </div>
</div>

<script>
function setLang(lang, boxId) {
  const el = document.getElementById('post-lang-el-' + boxId);
  const en = document.getElementById('post-lang-en-' + boxId);
  const box = document.getElementById('post-lang-box-' + boxId);
  if (!el || !en || !box) return;

  const btnEL = box.querySelector('.lang-btn-el');
  const btnEN = box.querySelector('.lang-btn-en');

  if (lang === 'en') {
    el.style.display = 'none';
    en.style.display = 'block';
    if (btnEL) btnEL.classList.remove('active');
    if (btnEN) btnEN.classList.add('active');
  } else {
    el.style.display = 'block';
    en.style.display = 'none';
    if (btnEN) btnEN.classList.remove('active');
    if (btnEL) btnEL.classList.add('active');
  }
}
</script>
```
NEW:
```
  </div>
</div>
```
Evidence: η αγγλική έκδοση επαναλάμβανε την ελληνική

OLD:
```
<h3>2. Μια τηλεσκοπική σειρά που οδηγεί επίσης στο 1</h3>
```
NEW:
```
<div style="text-align: center;"></div>
      <p>Στο σχήμα, ένα τετράγωνο με εμβαδόν 1 κόβεται διαρκώς στη μέση. Το λευκό μέρος που απομένει γίνεται όσο μικρό θέλουμε, άρα τα χρωματιστά μέρη έχουν συνολικό εμβαδόν 1.</p>

      <h3>2. Μια τηλεσκοπική σειρά που οδηγεί επίσης στο 1</h3>
```
Evidence: ακριβές SVG· assert στο script: εμβαδά 1/2…1/128 και υπόλοιπο 1/128

OLD:
```
Η σειρά αυτή δημοσιεύθηκε για πρώτη φορά από τον Isaac Newton το 1665:
```
NEW:
```
Είναι η:
```
Evidence: η πρώτη δημοσίευση το 1665 δεν επαληθεύτηκε, οπότε αφαιρέθηκε

OLD:
```
παίρνουμε ένα διπλό άπειρο άθροισμα / γινόμενο:
```
NEW:
```
παίρνουμε το γινόμενο δύο άπειρων σειρών:
```
Evidence: ακριβέστερη διατύπωση του τύπου που ακολουθεί

OLD:
```
μέσω των παραγοντικών τους!
      </p>
```
NEW:
```
μέσω των παραγοντικών τους.
      </p>
      <p>
        Μπορούμε να το δούμε και απευθείας. Αν πολλαπλασιάσουμε τις δύο σειρές και μαζέψουμε τους όρους με m + n = N, το άθροισμά τους είναι (1 − 1)<sup>N</sup> / N!, σύμφωνα με το διώνυμο του Νεύτωνα. Αυτό είναι 0 για κάθε N ≥ 1, οπότε μένει μόνο ο πρώτος όρος, το 1.
      </p>
```
Evidence: python με κλάσματα: για N=0…12 προκύπτει 1, 0, 0, …, 0

## 5 — Οι σειρές του Madhava για ημίτονο, συνημίτονο, τόξο εφαπτομένης και π/4
OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<div style="text-align: justify;">Σειρές Madhava ονομάζονται μερικές φορές οι σειρές Maclaurin του ημιτόνου, του συνημιτόνου και του τόξου εφαπτομένης:</div>
<div>\[\begin{aligned}\text{ημ}\,x&=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}+\cdots\\[4pt]\text{συν}\,x&=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\frac{x^6}{6!}+\cdots\\[4pt]\text{τοξεφ}\,x&=x-\frac{x^3}{3}+\frac{x^5}{5}-\frac{x^7}{7}+\cdots\end{aligned}\]</div>
<div style="text-align: justify;">Οι δύο πρώτες ισχύουν για κάθε πραγματικό $x$, ενώ η τρίτη για $|x|\le1$. Αν στην τρίτη βάλουμε $x=1$, προκύπτει:</div>
<div>\[\frac{\pi}{4}=1-\frac13+\frac15-\frac17+\cdots\]</div>
<div style="text-align: justify;"><strong>Διόρθωση:</strong> στην εικόνα η σειρά του ημιτόνου αρχίζει με $1$. Το σωστό είναι να αρχίζει με $x$, αφού $\text{ημ}\,0=0$.</div>
<div style="text-align: justify;">Τις ανακάλυψε τον 14ο ή τον 15ο αιώνα ο Ινδός μαθηματικός Madhava της Sangamagrama (περίπου 1350–1425) ή οι συνεχιστές του στη σχολή της Κεράλα.</div>
</article>
```
Evidence: mpmath στο x=0,4: και οι τρεις σειρές συμφωνούν, με αρχή 1 το ημίτονο θα έβγαινε 0,989 αντί 0,389· 4·σειρά στο 1 = π· ιστορικά: en.wikipedia.org/wiki/Madhava_series

## 8 — Τύπος του Taylor με υπόλοιπο Lagrange και σειρά Maclaurin: Όλοι οι τύποι
OLD:
```
<div class="separator" style="clear: both; text-align: left;"><ul style="text-align: left;"><li><a href="https://en.wikipedia.org/wiki/Taylor_series">Taylor Series</a></li><li><a href="https://mathworld.wolfram.com/MaclaurinSeries.html">&nbsp;Maclaurin Series</a></li></ul></div>
```
NEW:
```

<div style="text-align: justify;">Έστω συνάρτηση $f$ με παραγώγους μέχρι και τάξης $n+1$ σε ένα διάστημα που περιέχει τα $a$ και $x$. Ο τύπος του Taylor με υπόλοιπο είναι:</div>
<div>\[\begin{aligned}f(x)&=f(a)+f'(a)(x-a)\\&\quad+\frac{f''(a)}{2!}(x-a)^2+\cdots\\&\quad+\frac{f^{(n)}(a)}{n!}(x-a)^n+R_n\end{aligned}\]</div>
<div>\[R_n=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}\]</div>
<div style="text-align: justify;">Το $\xi$ βρίσκεται ανάμεσα στο $a$ και στο $x$. Όταν το $R_n$ τείνει στο $0$, η συνάρτηση ισούται με τη σειρά Taylor της:</div>
<div>\[f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^n\]</div>
<div style="text-align: justify;">Για $a=0$ παίρνουμε τη σειρά Maclaurin:</div>
<div>\[f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n\]</div>
<div style="text-align: justify;">Η εικόνα γράφει $a\lt\xi\lt x$, δηλαδή την περίπτωση $a\lt x$. Γράφει επίσης το $R_n$ μετά τα αποσιωπητικά, αλλά το υπόλοιπο ανήκει στο πεπερασμένο άθροισμα και όχι στην άπειρη σειρά.</div>
<ul style="text-align: left;"><li><a href="https://en.wikipedia.org/wiki/Taylor_series">Σειρά Taylor (Wikipedia, στα αγγλικά)</a></li><li><a href="https://mathworld.wolfram.com/MaclaurinSeries.html">Σειρά Maclaurin (MathWorld, στα αγγλικά)</a></li></ul>
```
Evidence: μεταγραφή εικόνας· mpmath με eˣ, a=1, n=3: ξ=1,147 για x=1,7 και ξ=0,866 για x=0,3· σύνδεσμοι 200

## 9 — Ο Άγγλος μαθηματικός Brook Taylor και η σειρά που φέρει το όνομά του
OLD:
```
</a></div>
</article>
```
NEW:
```
</a></div>
<div style="text-align: justify;">Ο Άγγλος μαθηματικός Brook Taylor γεννήθηκε στις 18 Αυγούστου 1685 και πέθανε στις 29 Δεκεμβρίου 1731. Η εικόνα τον τιμά για τρία πράγματα: τον λογισμό των πεπερασμένων διαφορών, την ολοκλήρωση κατά παράγοντες και το ανάπτυγμα που φέρει το όνομά του.</div>
<div style="text-align: justify;">Η σειρά Taylor μιας πραγματικής ή μιγαδικής συνάρτησης $f$ γύρω από το σημείο $a$ είναι:</div>
<div>\[f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^n\]</div>
<div style="text-align: justify;">Η ισότητα ισχύει για τις αναλυτικές συναρτήσεις, κοντά στο $a$. Για παράδειγμα, με $f(x)=\frac1x$ και $a=1$ προκύπτει $\frac1x=1-(x-1)+(x-1)^2-\cdots$ για $0\lt x\lt2$.</div>
</article>
```
Evidence: μετάφραση εικόνας· ημερομηνίες και έργο: en.wikipedia.org/wiki/Brook_Taylor· mpmath: η σειρά δίνει 1/1,3 και 1/0,4

## 10 — Πολυώνυμα Taylor με εμβαδά: Από πού προέρχεται ο όρος δεύτερου βαθμού
OLD:
```
<div class="separator" style="clear: both; text-align: left;"><a href="https://www.3blue1brown.com/lessons/taylor-series-geometric-view">Taylor series (geometric view)</a></div>
```
NEW:
```

<div style="text-align: justify;">Το μάθημα του Grant Sanderson (3Blue1Brown) εξηγεί με εμβαδά από πού προέρχεται ο όρος δεύτερου βαθμού στα πολυώνυμα Taylor.</div>
<div style="text-align: justify;">Έστω $f(x)$ το εμβαδόν κάτω από ένα γράφημα, από ένα σταθερό αριστερό άκρο μέχρι το $x$. Όταν το δεξί άκρο πάει από το $a$ στο $x$, το εμβαδόν μεγαλώνει περίπου κατά ένα ορθογώνιο και ένα μικρό τρίγωνο:</div>
<div>\[\begin{aligned}f(x)&\approx f(a)+f'(a)(x-a)\\&\quad+\frac12f''(a)(x-a)^2\end{aligned}\]</div>
<div style="text-align: justify;">Το ορθογώνιο έχει βάση $x-a$ και ύψος $f'(a)$. Το τρίγωνο έχει την ίδια βάση και ύψος $f''(a)(x-a)$.</div>
<div style="text-align: justify;">Η εικόνα δείχνει το συνημίτονο (γαλάζιο) και δύο πολυώνυμα Taylor γύρω από το $0$: το $1-\frac{x^2}{2}$ (πράσινο) και το $1-\frac{x^2}{2}+\frac{x^4}{24}$ (ροζ).</div>
<div style="text-align: justify;"><a href="https://www.3blue1brown.com/lessons/taylor-series-geometric-view">Το μάθημα στο 3blue1brown.com (στα αγγλικά)</a></div>
```
Evidence: διαβάστηκε το κείμενο του μαθήματος (200)· μέτρηση pixel: ελάχιστο ροζ στο 2,45 (θεωρία √6=2,449), ρίζα πράσινης στο 1,46 (θεωρία √2=1,41)

## 11 — Τι είναι οι άπειρες σειρές; Βίντεο με κινούμενα σχέδια του MyWhyU
OLD:
```
Κάντε κλικ <a href="http://www.whyu.org/whyUPlayer.php?currentchapter=1&amp;currentbook=3&amp;youtubeid=jktaz0ZautY">εδώ</a>, για να δείτε το βίντεο. (Βάλτε ελληνικούς υποτίτλους)</div>
```
NEW:
```
Κάντε κλικ <a href="https://www.youtube.com/watch?v=jktaz0ZautY">εδώ</a> για να δείτε το βίντεο «Infinite Series» του καναλιού MyWhyU στο YouTube.</div>
<div style="text-align: justify;">Το θέμα του είναι οι άπειρες σειρές. Ένα απλό παράδειγμα είναι η σειρά $\frac12+\frac14+\frac18+\cdots$. Το άθροισμα των πρώτων $n$ όρων της είναι $1-\frac1{2^n}$, οπότε πλησιάζει όσο θέλουμε το $1$. Λέμε ότι η σειρά συγκλίνει και έχει άθροισμα $1$. Αντίθετα, η σειρά $1+1+1+\cdots$ αποκλίνει, γιατί τα μερικά αθροίσματά της μεγαλώνουν χωρίς όριο.</div>
```
Evidence: το whyu.org δείχνει «temporarily down for maintenance»· το ίδιο βίντεο στο YouTube: oEmbed 200· 1−1/2ⁿ ελέγχθηκε για n=3 και 7

## 12 — Άθροισμα αντιστρόφων του 1 + 2 + … + n και του 1² + 2² + … + n²: Δύο σειρές
OLD:
```
Παρεμπιπτόντως, είστε σίγουροι ότι αυτές οι σειρές συγκλίνουν; Πώς το γνωρίζετε;</div>
```
NEW:
```
</div>
<div>\[\sum_{n=1}^{\infty}\frac{1}{1+2+\cdots+n}=\;?\]</div>
<div>\[\sum_{n=1}^{\infty}\frac{1}{1^2+2^2+\cdots+n^2}=\;?\]</div>
<div style="text-align: justify;">Παρεμπιπτόντως, είστε σίγουροι ότι αυτές οι σειρές συγκλίνουν; Πώς το γνωρίζετε;</div>
<details style="margin: 14px 0;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<div>Σύγκλιση: οι όροι είναι θετικοί και οι παρονομαστές είναι τουλάχιστον $\frac{n^2}{2}$ και $n^2$ αντίστοιχα. Άρα και οι δύο σειρές συγκλίνουν, με σύγκριση με τη σειρά $\sum\frac{1}{n^2}$.</div>
<div>Πρώτη σειρά: $1+2+\cdots+n=\frac{n(n+1)}{2}$, οπότε</div>
<div>\[\begin{aligned}\sum_{n=1}^{\infty}\frac{2}{n(n+1)}&=2\sum_{n=1}^{\infty}\left(\frac1n-\frac1{n+1}\right)\\&=2.\end{aligned}\]</div>
<div>Δεύτερη σειρά: $1^2+\cdots+n^2=\frac{n(n+1)(2n+1)}{6}$ και</div>
<div>\[\begin{aligned}&\frac{6}{n(n+1)(2n+1)}\\&=6\left(\frac1n+\frac1{n+1}-\frac4{2n+1}\right).\end{aligned}\]</div>
<div>Με $H_N=1+\frac12+\cdots+\frac1N$, το άθροισμα των πρώτων $N$ όρων είναι</div>
<div>\[6\left(3+3H_N+H_{N+1}-4H_{2N+1}\right).\]</div>
<div>Επειδή $H_{2N+1}-H_N\to\ln2$, το άθροισμα της σειράς είναι $18-24\ln2\approx1{,}3645$.</div>
</details>
```
Evidence: mpmath nsum: 2 και 1,364467666 = 18−24ln2· ο τύπος των N όρων ελέγχθηκε με κλάσματα για N=1, 2, 7, 30

## 14 — Ζοζέφ Φουριέ: Από τη διάδοση της θερμότητας στις τριγωνομετρικές σειρές
OLD:
```
<div style="text-align: justify;">Ο <strong data-end="507" data-start="474">Ζοζέφ Φουριέ (Joseph Fourier)</strong> υπήρξε
```
NEW:
```
<div style="text-align: justify;">Στο βίντεο: διάλεξη του καθηγητή Raymond Flood για τη σειρά Fourier, από το κανάλι του Gresham College.</div><div style="text-align: justify;">Ο <strong>Ζοζέφ Φουριέ (Joseph Fourier)</strong> υπήρξε
```
Evidence: oEmbed 200: «Fourier's Series - Professor Raymond Flood», Gresham College

OLD:
```
<p data-end="1575" data-start="1288">Οι σειρές του Φουριέ αποτέλεσαν <strong data-end="1358" data-start="1320">κλειδί για τη γέννηση της ανάλυσης</strong> και για πολλές από τις <strong data-end="1421" data-start="1382">μεγαλύτερες μαθηματικές ανακαλύψεις</strong> του 19ου αιώνα.<br data-end="1440" data-start="1437" />
Ακόμη και σήμερα, βρίσκουν εφαρμογή στην <strong data-end="1541" data-start="1481">ανάλυση σήματος, στην ιατρική απεικόνιση, στην ακουστική</strong> και στην <strong data-end="1572" data-start="1551">τεχνητή νοημοσύνη</strong>.</p>
```
NEW:
```
<p>Οι σειρές Fourier βρίσκουν εφαρμογή στην <strong>ανάλυση σήματος</strong>, στην <strong>ιατρική απεικόνιση</strong> και στην <strong>ακουστική</strong>.</p>
```
Evidence: αφαίρεση υπερβολών χωρίς πηγή («γέννηση της ανάλυσης» κ.ά.)· οι εφαρμογές υπήρχαν ήδη στο κείμενο

OLD:
```
<p data-end="1729" data-start="1577">Ο Φουριέ κατάφερε να μετατρέψει τη <strong data-end="1648" data-start="1612">θερμότητα σε μουσική των αριθμών</strong> — αποδεικνύοντας ότι ακόμη και η ενέργεια έχει τη δική της μαθηματική αρμονία.</p>
```
NEW:
```
<p>Το 1807 ο Φουριέ παρουσίασε στο Ινστιτούτο του Παρισιού την εργασία του για τη διάδοση της θερμότητας στα στερεά. Το 1822 εξέδωσε το βιβλίο <em>Théorie analytique de la chaleur</em> (Αναλυτική θεωρία της θερμότητας).</p>
```
Evidence: en.wikipedia.org/wiki/Joseph_Fourier (ανοίχτηκε): 21-12-1807 και 1822

## 15 — Σειρά Taylor–Maclaurin: Τα αναπτύγματα των eˣ, ημ x και συν x
OLD:
```
κάθε αρκετά "καλή" συνάρτηση μπορεί να γραφεί ως ένα
```
NEW:
```
κάθε αναλυτική συνάρτηση μπορεί να γραφεί, κοντά σε ένα σημείο, ως ένα
```
Evidence: sympy: οι παράγωγοι τάξης 1–4 της e^(−1/x²) στο 0 είναι 0, άρα δεν αρκεί «καλή» συνάρτηση

OLD:
```
<strong>Maclaurin series</strong>
```
NEW:
```
<strong>σειρά Maclaurin</strong>
```
Evidence: μετάφραση όρου

OLD:
```
οι συναρτήσεις <strong>sin x</strong> και <strong>cos x</strong> γράφονται
```
NEW:
```
οι συναρτήσεις <strong>ημ x</strong> και <strong>συν x</strong> γράφονται
```
Evidence: ελληνικός συμβολισμός

OLD:
```
sin x = x − x³/3! + x⁵/5! − x⁷/7! + …<br />
cos x
```
NEW:
```
ημ x = x − x³/3! + x⁵/5! − x⁷/7! + …<br />
συν x
```
Evidence: ελληνικός συμβολισμός· mpmath στο x=0,4: συμφωνούν ημίτονο, συνημίτονο και eˣ

OLD:
```
<li>Αποτελούν τη βάση της <strong>ανάλυσης συναρτήσεων</strong> και του <strong>μοντέλου υπολογισμού</strong> στη σύγχρονη επιστήμη.</li>
```
NEW:
```
<li>Στην <strong>ανάλυση</strong>, βοηθούν στον υπολογισμό ορίων και ολοκληρωμάτων.</li>
```
Evidence: η παλιά φράση («μοντέλο υπολογισμού») δεν είχε σαφές νόημα

## 16 — Προσέγγιση της e^(−x²) με πολυώνυμο τετάρτου βαθμού κοντά στο 0
OLD:
```
<div class="separator" style="clear: both; text-align: left;">Click <a href="https://www.youtube.com/watch?v=3d6DsjIBzJ4">here</a>.</div>
```
NEW:
```

<div style="text-align: justify;">Κοντά στο $x=0$ ισχύει:</div>
<div>\[e^{-x^2}\approx1-x^2+\frac12x^4\]</div>
<div style="text-align: justify;">Η γαλάζια καμπύλη είναι η $y=e^{-x^2}$ και η πράσινη το πολυώνυμο. Κοντά στο $0$ σχεδόν συμπίπτουν, αλλά μακριά από αυτό χωρίζουν: η πρώτη τείνει στο $0$, ενώ το πολυώνυμο ανεβαίνει χωρίς όριο.</div>
<div style="text-align: justify;">Το πολυώνυμο προκύπτει από τη σειρά $e^t=1+t+\frac{t^2}{2!}+\cdots$ με $t=-x^2$, αν κρατήσουμε τους τρεις πρώτους όρους. Για $x=0{,}5$ οι τιμές είναι περίπου $0{,}7788$ και $0{,}7813$. Για $x=1$ είναι περίπου $0{,}3679$ και $0{,}5$.</div>
<div style="text-align: justify;">Για το θέμα δείτε το βίντεο <a href="https://www.youtube.com/watch?v=3d6DsjIBzJ4">«Taylor series», κεφάλαιο 11 της σειράς Essence of calculus του 3Blue1Brown</a>. Εικόνα: <a href="https://x.com/pickover">@pickover</a>.</div>
```
Evidence: mpmath: 0,77880/0,78125 και 0,36788/0,5· oEmbed 200· το @pickover μεταφέρεται από την ανάρτηση 13 με την ίδια εικόνα

## 17 — Εναλλασσόμενη σειρά 1 − 1/2⁴ + 1/3⁴ − 1/4⁴ + …: Υπολογισμός από το π⁴/90
OLD:
```
- \dfrac{1}{6^4} + \cdots $$</div>
```
NEW:
```
- \dfrac{1}{6^4} + \cdots $$</div>
<details style="margin: 14px 0;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<div>Έστω $S=\frac{\pi^4}{90}$ το πρώτο άθροισμα και $T$ το ζητούμενο. Οι σειρές συγκλίνουν απολύτως, άρα μπορούμε να αναδιατάξουμε τους όρους.</div>
<div>Οι όροι με άρτιο παρονομαστή έχουν άθροισμα</div>
<div>\[\frac1{2^4}+\frac1{4^4}+\frac1{6^4}+\cdots=\frac1{16}S.\]</div>
<div>Στο $T$ οι όροι αυτοί έχουν αρνητικό πρόσημο, οπότε τους αφαιρούμε από το $S$ δύο φορές:</div>
<div>\[\begin{aligned}T&=S-\frac{2}{16}S=\frac78\cdot\frac{\pi^4}{90}\\&=\frac{7\pi^4}{720}\approx0{,}9470\end{aligned}\]</div>
</details>
```
Evidence: mpmath: η(4) = 0,9470328294972 = 7π⁴/720

## 18 — Σειρά Taylor και σειρά Maclaurin: Ορισμοί και ένα αντιπαράδειγμα
OLD:
```
Έστω συνάρτηση με παραγώγους όλων των τάξεων σε κάθε σημείο ενός διαστήματος και κάποιο εσωτερικό σημείο του διαστήματος αυτού.
```
NEW:
```
Έστω συνάρτηση $f$ με παραγώγους όλων των τάξεων σε κάθε σημείο ενός διαστήματος και $a$ ένα εσωτερικό σημείο του διαστήματος αυτού.
```
Evidence: έλειπαν τα σύμβολα f και a, που χρησιμοποιούνται στη συνέχεια

OLD:
```
<div style="text-align: left;">$\sum_{k=0}^{\infty} \dfrac{f^{(k)}(a)}{k!} (x - a)^k = $</div><div style="text-align: right;">$=f(a) + f'(a)(x - a) + \dfrac{f''(a)}{2!} (x - a)^2 + \ldots + \dfrac{f^{(n)}(a)}{n!} (x - a)^n + \ldots$</div>
```
NEW:
```
<div>\[\begin{aligned}&\sum_{k=0}^{\infty}\frac{f^{(k)}(a)}{k!}(x-a)^k\\&=f(a)+f'(a)(x-a)\\&\quad+\frac{f''(a)}{2!}(x-a)^2+\cdots\\&\quad+\frac{f^{(n)}(a)}{n!}(x-a)^n+\cdots\end{aligned}\]</div>
```
Evidence: ίδιος τύπος, σπασμένος για οθόνη κινητού

OLD:
```
<div style="text-align: left;">$\sum_{k=0}^{\infty} \dfrac{f^{(k)}(0)}{k!} x^k = $</div><div style="text-align: right;">$=f(0) + f'(0)x + \dfrac{f''(0)}{2!} x^2 + \ldots + \dfrac{f^{(n)}(0)}{n!} x^n + \ldots $</div>
```
NEW:
```
<div>\[\begin{aligned}&\sum_{k=0}^{\infty}\frac{f^{(k)}(0)}{k!}x^k\\&=f(0)+f'(0)x\\&\quad+\frac{f''(0)}{2!}x^2+\cdots\\&\quad+\frac{f^{(n)}(0)}{n!}x^n+\cdots\end{aligned}\]</div>
```
Evidence: ίδιος τύπος, σπασμένος για οθόνη κινητού

OLD:
```
στο $x = 0$.</div>
```
NEW:
```
στο $x = 0$.</div>
<div style="text-align: justify;">Η σειρά Taylor ορίζεται πάντα με αυτές τις υποθέσεις, αλλά δεν ισούται πάντα με την $f$. Για παράδειγμα, αν $f(x)=e^{-1/x^2}$ για $x\ne0$ και $f(0)=0$, όλες οι παράγωγοι στο $0$ είναι μηδέν. Η σειρά Maclaurin της είναι τότε η μηδενική, ενώ $f(x)\gt0$ για $x\ne0$.</div>
```
Evidence: κλασικό αντιπαράδειγμα· sympy: τα όρια των παραγώγων τάξης 1–4 στο 0 είναι 0 (οι ανώτερες δεν υπολογίστηκαν)

## 19 — Σειρές Fourier: Ορισμός, συντελεστές και το παράδειγμα της f(x) = x
OLD:
```
$f:R\rightarrow{R}$ με περίοδο $2π$
```
NEW:
```
$f:\mathbb{R}\to\mathbb{R}$ με περίοδο $2\pi$
```
Evidence: σύμβολα

OLD:
```
$[α, α+2π]$
```
NEW:
```
$[\alpha,\alpha+2\pi]$
```
Evidence: ελληνικά γράμματα μέσα σε math

OLD:
```
</span></b> της f.</div>
```
NEW:
```
</span></b> της f.</div>
<div style="text-align: justify;">Παράδειγμα: για τη συνάρτηση με $f(x)=x$ στο $(-\pi,\pi)$ και περίοδο $2\pi$, όλα τα $a_n$ είναι μηδέν και $b_n=\frac{2(-1)^{n+1}}{n}$. Επομένως, για $-\pi\lt x\lt\pi$:</div>
<div>\[x=2\left(\sin x-\frac{\sin2x}{2}+\frac{\sin3x}{3}-\cdots\right)\]</div>
```
Evidence: mpmath: b₁…b₄ = 2, −1, 2/3, −1/2· η σειρά στο x=1 δίνει 1· a_n=0 γιατί η f είναι περιττή

## 21 — Οι σειρές Taylor, Fourier, Laurent και Riemann σε ένα μαθηματικό αστείο
OLD:
```
text-align: center;"></a>
</article>
```
NEW:
```
text-align: center;"></a></p>
<div style="text-align: justify;">Λογοπαίγνιο με τις δύο σημασίες της λέξης «σειρά»: η εικόνα παρουσιάζει τέσσερις μαθηματικές σειρές σαν τηλεοπτικές, με τον τίτλο «Οι αγαπημένες σου σειρές στο MATHFLIX».</div>
<ul>
<li><strong>Taylor:</strong> \[\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^n\] Γράφει μια συνάρτηση με δυνάμεις του $x-a$.</li>
<li><strong>Fourier:</strong> \[\begin{aligned}\frac{a_0}{2}+\sum_{n=1}^{\infty}\Bigl[&a_n\,\text{συν}\Bigl(\frac{2\pi n}{T}x\Bigr)\\&+b_n\,\text{ημ}\Bigl(\frac{2\pi n}{T}x\Bigr)\Bigr]\end{aligned}\] Γράφει μια συνάρτηση περιόδου $T$ με ημίτονα και συνημίτονα.</li>
<li><strong>Laurent:</strong> \[\sum_{n=-\infty}^{\infty}a_n(z-c)^n\] Επιτρέπει και αρνητικές δυνάμεις.</li>
<li><strong>Riemann:</strong> \[\sum_{n=1}^{\infty}\frac1{n^s}\] Ορίζει τη συνάρτηση ζήτα όταν το πραγματικό μέρος του $s$ είναι μεγαλύτερο από $1$.</li>
</ul>
</article>
```
Evidence: μεταγραφή και μετάφραση της εικόνας

## 22 — Συγκλίνει η σειρά με γενικό όρο n/(2n+1)!; Βρείτε το ακριβές άθροισμα
OLD:
```
Εάν συγκλίνει, βρείτε το ακριβές άθροισμα.</div><br /><p></p>
```
NEW:
```
Εάν συγκλίνει, βρείτε το ακριβές άθροισμα.</div>
<div>\[\sum_{n=1}^{\infty}\frac{n}{(2n+1)!}\]</div>
<details style="margin: 14px 0;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<div>Ο λόγος ενός όρου προς τον προηγούμενό του είναι</div>
<div>\[\frac{n+1}{n(2n+2)(2n+3)}=\frac{1}{2n(2n+3)}\to0,\]</div>
<div>άρα η σειρά συγκλίνει (κριτήριο λόγου). Επειδή $n=\frac{(2n+1)-1}{2}$, έχουμε</div>
<div>\[\frac{n}{(2n+1)!}=\frac12\left(\frac1{(2n)!}-\frac1{(2n+1)!}\right).\]</div>
<div>Άρα το διπλάσιο του αθροίσματος είναι</div>
<div>\[\frac1{2!}-\frac1{3!}+\frac1{4!}-\frac1{5!}+\cdots\]</div>
<div>Αυτή είναι η σειρά $e^{-1}=1-1+\frac1{2!}-\frac1{3!}+\cdots$. Επομένως το άθροισμα είναι $\frac{1}{2e}\approx0{,}1839$.</div>
</details>
```
Evidence: mpmath nsum: 0,1839397205857 = 1/(2e)· ο λόγος ελέγχθηκε με sympy

## 23 — Τηλεσκοπική σειρά με γενικό όρο (n⁴+n³+n²−n+1)/(n⁶−1): Πόσο κάνει;
OLD:
```
Υπολογίστε το άθροισμα $p+q$.</div>
```
NEW:
```
Υπολογίστε το άθροισμα $p+q$.</div>
<details style="margin: 14px 0;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<div>Ο γενικός όρος αναλύεται σε απλά κλάσματα:</div>
<div>\[\begin{aligned}&\frac12\left(\frac1{n-1}-\frac1{n+1}\right)\\&+\frac12\left(\frac1{n^2-n+1}-\frac1{n^2+n+1}\right)\end{aligned}\]</div>
<div>Οι πρώτες διαφορές, για $n=2,3,\ldots$, δίνουν τηλεσκοπικά $\frac12\left(1+\frac12\right)=\frac34$.</div>
<div>Επειδή $n^2+n+1=(n+1)^2-(n+1)+1$, οι δεύτερες διαφορές είναι επίσης τηλεσκοπικές και μένει ο πρώτος όρος για $n=2$: $\frac12\cdot\frac13=\frac16$.</div>
<div>Το άθροισμα είναι $\frac34+\frac16=\frac{11}{12}$, άρα $p+q=11+12=23$.</div>
</details>
```
Evidence: sympy apart: ίδια ανάλυση· mpmath nsum: 0,916666… = 11/12

## 25 — Λάιμπνιτς και Χόυχενς, 1672: Το άθροισμα των αντιστρόφων των τριγωνικών αριθμών
OLD:
```
S_N=
2\left(1-\frac12\right)
+
2\left(\frac12-\frac13\right)
+\cdots+
2\left(\frac1N-\frac1{N+1}\right).
\]
```
NEW:
```
\begin{aligned}
S_N&=2\left(1-\frac12\right)+2\left(\frac12-\frac13\right)\\
&\quad+\cdots+2\left(\frac1N-\frac1{N+1}\right).
\end{aligned}
\]
```
Evidence: ίδιος τύπος, σπασμένος σε γραμμές· στα 390 px έβγαινε εκτός οθόνης (μέτρηση σε Chromium)

## 26 — Σειρά Laurent: Ορισμός, συντελεστές και το παράδειγμα της e^(1/z)
OLD:
```
όπου το \( \gamma \) είναι μια αντίστροφη προς τη φορά των δεικτών του ρολογιού διαδρομή ολοκλήρωσης γύρω από μια καμπύλη Jordan που περικλείει το \( c \) και βρίσκεται μέσα σε έναν δακτύλιο \( A \), στον οποίο η \( f(z) \) είναι ολόμορφη (holomorphic).
```
NEW:
```
όπου \( \gamma \) είναι μια απλή κλειστή καμπύλη (καμπύλη Jordan) που περικλείει το \( c \) και διαγράφεται αντίθετα από τη φορά των δεικτών του ρολογιού. Η καμπύλη βρίσκεται μέσα σε έναν δακτύλιο \( A \) με κέντρο το \( c \), στον οποίο η \( f(z) \) είναι ολόμορφη. Στην εικόνα, ο δακτύλιος είναι η κόκκινη περιοχή.
```
Evidence: η ολοκλήρωση γίνεται πάνω στην καμπύλη, όχι «γύρω από» αυτήν· mpmath: ο τύπος πάνω στον μοναδιαίο κύκλο δίνει a₋₂=1/2 για την e^(1/z)

OLD:
```
Χρησιμοποιείται ακριβώς όταν μια σειρά Taylor δεν μπορεί να εφαρμοστεί — δηλαδή σε περιοχές όπου η συνάρτηση έχει ιδιομορφίες (singularities), και μια απλή ανάπτυξη Taylor θα απέτυχε.
</p>
```
NEW:
```
Είναι χρήσιμη όταν η συνάρτηση έχει ιδιομορφία στο \( c \) και δεν μπορεί να γραφεί ως σειρά Taylor γύρω από αυτό το σημείο.
</p>
<p>
Παράδειγμα: η \( e^{1/z} \) δεν ορίζεται στο \( 0 \), αλλά για κάθε \( z\ne0 \) έχει τη σειρά Laurent
</p>
<p style="margin: 16px 0px; text-align: center;">
\[ e^{1/z}=1+\frac1z+\frac1{2!\,z^2}+\frac1{3!\,z^3}+\cdots \]
</p>
```
Evidence: γραμματική· mpmath: η σειρά συμφωνεί με την e^(1/z) στο z=0,7+0,4i (διαφορά 2·10⁻¹⁶)

## 28 — Αρμονική σειρά 1 + 1/2 + 1/3 + …: Γιατί αποκλίνει τόσο αργά
OLD:
```
Αν συνεχίσετε να προσθέτετε το 1 πάνω σε διαδοχικούς φυσικούς αριθμούς, το τρέχον
```
NEW:
```
Αν προσθέτετε τους αντιστρόφους των διαδοχικών θετικών ακεραίων, το τρέχον
```
Evidence: αδέξια μετάφραση του «1 over n»

OLD:
```
Παρόλο που κάθε νέος όρος γίνεται όλο και μικρότερος, το άθροισμά τους συνεχίζει να «σκαρφαλώνει» — απλώς πολύ πιο αργά απ' όσο θα περίμενε κανείς.
</p>
```
NEW:
```
Οι όροι μικραίνουν, αλλά το άθροισμά τους συνεχίζει να μεγαλώνει.
</p>
<p>
Γιατί δεν σταματά; Ομαδοποιούμε τους όρους:
</p>
<p style="margin: 16px 0px; text-align: center;">
\[ \begin{aligned}&\frac13+\frac14\gt\frac24=\frac12\\[4pt]&\frac15+\frac16+\frac17+\frac18\gt\frac48=\frac12\end{aligned} \]
</p>
<p>
Το ίδιο ισχύει για τους επόμενους 8 όρους, τους επόμενους 16 και ούτω καθεξής. Προσθέτουμε άπειρες φορές περισσότερο από μισή μονάδα, άρα το άθροισμα ξεπερνά κάθε αριθμό. Η αύξηση όμως είναι αργή: χρειάζονται 12.367 όροι για να ξεπεράσει το 10.
</p>
```
Evidence: python με κλάσματα: οι ομάδες από r=2 έως 2048 ξεπερνούν το 1/2· mpmath: H₁₂₃₆₆=9,99996 και H₁₂₃₆₇=10,00004

## 29 — Ο ελέφαντας του von Neumann: Μια καμπύλη Fourier με τέσσερις παραμέτρους
OLD:
```
«Με τέσσερις παραμέτρους μπορώ να προσαρμόσω μια καμπύλη στο σχήμα ενός ελέφαντα και με πέντε να κάνω την προβοσκίδα του να κουνιέται».
```
NEW:
```
«Με τέσσερις παραμέτρους μπορώ να προσαρμόσω έναν ελέφαντα και με πέντε μπορώ να τον κάνω να κουνάει την προβοσκίδα του».
```
Evidence: πιστή απόδοση του «With four parameters I can fit an elephant, and with five I can make him wiggle his trunk» (en.wikipedia.org, ανοίχτηκε)

## 30 — Πολυώνυμα Taylor του ημιτόνου: Πώς πλησιάζουν την καμπύλη όσο μεγαλώνει ο βαθμός
OLD:
```
όπως φαίνεται χαρακτηριστικά στην εικόνα.
```
NEW:
```
όπως φαίνεται στο παρακάτω σχήμα.
<span style="display: block; margin: 16px 0; text-align: center;"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 290" width="380" style="max-width:100%;height:auto;" role="img" aria-label="Το ημίτονο και τα πολυώνυμα Taylor βαθμού 1, 3, 5 και 7 γύρω από το 0"><path stroke="#90a4ae" stroke-width="1" d="M0,125H380M190,12V238"/><path stroke="#90a4ae" d="M28,122V128"/><text x="28" y="141" font-size="11" text-anchor="middle" fill="#455a64">−6</text><path stroke="#90a4ae" d="M82,122V128"/><text x="82" y="141" font-size="11" text-anchor="middle" fill="#455a64">−4</text><path stroke="#90a4ae" d="M136,122V128"/><text x="136" y="141" font-size="11" text-anchor="middle" fill="#455a64">−2</text><path stroke="#90a4ae" d="M244,122V128"/><text x="244" y="141" font-size="11" text-anchor="middle" fill="#455a64">2</text><path stroke="#90a4ae" d="M298,122V128"/><text x="298" y="141" font-size="11" text-anchor="middle" fill="#455a64">4</text><path stroke="#90a4ae" d="M352,122V128"/><text x="352" y="141" font-size="11" text-anchor="middle" fill="#455a64">6</text><path stroke="#90a4ae" d="M187,197H193"/><text x="183" y="201" font-size="11" text-anchor="end" fill="#455a64">−2</text><path stroke="#90a4ae" d="M187,161H193"/><text x="183" y="165" font-size="11" text-anchor="end" fill="#455a64">−1</text><path stroke="#90a4ae" d="M187,89H193"/><text x="183" y="93" font-size="11" text-anchor="end" fill="#455a64">1</text><path stroke="#90a4ae" d="M187,53H193"/><text x="183" y="57" font-size="11" text-anchor="end" fill="#455a64">2</text><path fill="none" stroke="#d32f2f" stroke-width="1.8" d="M107.7,234.8 L109.0,233.0 L110.3,231.2 L111.7,229.4 L113.1,227.6 L114.4,225.8 L115.8,224.0 L117.1,222.2 L118.5,220.4 L119.8,218.6 L121.2,216.8 L122.5,215.0 L123.8,213.2 L125.2,211.4 L126.6,209.6 L127.9,207.8 L129.2,206.0 L130.6,204.2 L132.0,202.4 L133.3,200.6 L134.7,198.8 L136.0,197.0 L137.4,195.2 L138.7,193.4 L140.1,191.6 L141.4,189.8 L142.8,188.0 L144.1,186.2 L145.5,184.4 L146.8,182.6 L148.2,180.8 L149.5,179.0 L150.9,177.2 L152.2,175.4 L153.6,173.6 L154.9,171.8 L156.2,170.0 L157.6,168.2 L159.0,166.4 L160.3,164.6 L161.7,162.8 L163.0,161.0 L164.4,159.2 L165.7,157.4 L167.1,155.6 L168.4,153.8 L169.8,152.0 L171.1,150.2 L172.5,148.4 L173.8,146.6 L175.2,144.8 L176.5,143.0 L177.9,141.2 L179.2,139.4 L180.6,137.6 L181.9,135.8 L183.2,134.0 L184.6,132.2 L186.0,130.4 L187.3,128.6 L188.7,126.8 L190.0,125.0 L191.4,123.2 L192.7,121.4 L194.1,119.6 L195.4,117.8 L196.8,116.0 L198.1,114.2 L199.5,112.4 L200.8,110.6 L202.2,108.8 L203.5,107.0 L204.9,105.2 L206.2,103.4 L207.6,101.6 L208.9,99.8 L210.2,98.0 L211.6,96.2 L213.0,94.4 L214.3,92.6 L215.7,90.8 L217.0,89.0 L218.4,87.2 L219.7,85.4 L221.1,83.6 L222.4,81.8 L223.8,80.0 L225.1,78.2 L226.4,76.4 L227.8,74.6 L229.2,72.8 L230.5,71.0 L231.9,69.2 L233.2,67.4 L234.6,65.6 L235.9,63.8 L237.2,62.0 L238.6,60.2 L239.9,58.4 L241.3,56.6 L242.7,54.8 L244.0,53.0 L245.4,51.2 L246.7,49.4 L248.1,47.6 L249.4,45.8 L250.8,44.0 L252.1,42.2 L253.4,40.4 L254.8,38.6 L256.2,36.8 L257.5,35.0 L258.9,33.2 L260.2,31.4 L261.6,29.6 L262.9,27.8 L264.2,26.0 L265.6,24.2 L267.0,22.4 L268.3,20.6 L269.7,18.8 L271.0,17.0"/><path fill="none" stroke="#f57c00" stroke-width="1.8" d="M99.6,20.0 L100.9,28.2 L102.2,36.0 L103.6,43.6 L105.0,50.9 L106.3,57.9 L107.7,64.6 L109.0,71.0 L110.3,77.2 L111.7,83.1 L113.1,88.7 L114.4,94.1 L115.8,99.2 L117.1,104.1 L118.5,108.7 L119.8,113.1 L121.2,117.3 L122.5,121.2 L123.8,125.0 L125.2,128.5 L126.6,131.7 L127.9,134.8 L129.2,137.7 L130.6,140.3 L132.0,142.8 L133.3,145.0 L134.7,147.1 L136.0,149.0 L137.4,150.7 L138.7,152.2 L140.1,153.6 L141.4,154.8 L142.8,155.8 L144.1,156.7 L145.5,157.4 L146.8,158.0 L148.2,158.5 L149.5,158.8 L150.9,158.9 L152.2,158.9 L153.6,158.8 L154.9,158.6 L156.2,158.3 L157.6,157.8 L159.0,157.3 L160.3,156.6 L161.7,155.9 L163.0,155.0 L164.4,154.1 L165.7,153.0 L167.1,151.9 L168.4,150.7 L169.8,149.5 L171.1,148.1 L172.5,146.8 L173.8,145.3 L175.2,143.8 L176.5,142.2 L177.9,140.7 L179.2,139.0 L180.6,137.3 L181.9,135.6 L183.2,133.9 L184.6,132.2 L186.0,130.4 L187.3,128.6 L188.7,126.8 L190.0,125.0 L191.4,123.2 L192.7,121.4 L194.1,119.6 L195.4,117.8 L196.8,116.1 L198.1,114.4 L199.5,112.7 L200.8,111.0 L202.2,109.3 L203.5,107.8 L204.9,106.2 L206.2,104.7 L207.6,103.2 L208.9,101.9 L210.2,100.5 L211.6,99.3 L213.0,98.1 L214.3,97.0 L215.7,95.9 L217.0,95.0 L218.4,94.1 L219.7,93.4 L221.1,92.7 L222.4,92.2 L223.8,91.7 L225.1,91.4 L226.4,91.2 L227.8,91.1 L229.2,91.1 L230.5,91.2 L231.9,91.5 L233.2,92.0 L234.6,92.6 L235.9,93.3 L237.2,94.2 L238.6,95.2 L239.9,96.4 L241.3,97.8 L242.7,99.3 L244.0,101.0 L245.4,102.9 L246.7,105.0 L248.1,107.2 L249.4,109.7 L250.8,112.3 L252.1,115.2 L253.4,118.3 L254.8,121.5 L256.2,125.0 L257.5,128.8 L258.9,132.7 L260.2,136.9 L261.6,141.3 L262.9,145.9 L264.2,150.8 L265.6,155.9 L267.0,161.3 L268.3,166.9 L269.7,172.8 L271.0,179.0 L272.4,185.4 L273.7,192.1 L275.1,199.1 L276.4,206.4 L277.8,214.0 L279.1,221.8 L280.5,230.0"/><path fill="none" stroke="#2e7d32" stroke-width="1.8" d="M75.2,233.4 L76.6,223.7 L77.9,214.8 L79.3,206.6 L80.7,199.1 L82.0,192.2 L83.4,185.9 L84.7,180.2 L86.1,175.0 L87.4,170.3 L88.8,166.1 L90.1,162.3 L91.5,159.0 L92.8,156.1 L94.2,153.5 L95.5,151.3 L96.9,149.4 L98.2,147.9 L99.6,146.6 L100.9,145.6 L102.2,144.8 L103.6,144.3 L105.0,143.9 L106.3,143.7 L107.7,143.7 L109.0,143.9 L110.3,144.2 L111.7,144.6 L113.1,145.1 L114.4,145.7 L115.8,146.4 L117.1,147.1 L118.5,147.9 L119.8,148.8 L121.2,149.7 L122.5,150.5 L123.8,151.4 L125.2,152.3 L126.6,153.2 L127.9,154.1 L129.2,155.0 L130.6,155.8 L132.0,156.6 L133.3,157.3 L134.7,158.0 L136.0,158.6 L137.4,159.2 L138.7,159.7 L140.1,160.1 L141.4,160.5 L142.8,160.8 L144.1,161.0 L145.5,161.1 L146.8,161.2 L148.2,161.1 L149.5,161.0 L150.9,160.8 L152.2,160.5 L153.6,160.2 L154.9,159.7 L156.2,159.2 L157.6,158.6 L159.0,157.9 L160.3,157.1 L161.7,156.2 L163.0,155.3 L164.4,154.3 L165.7,153.2 L167.1,152.0 L168.4,150.8 L169.8,149.5 L171.1,148.2 L172.5,146.8 L173.8,145.3 L175.2,143.8 L176.5,142.3 L177.9,140.7 L179.2,139.0 L180.6,137.3 L181.9,135.6 L183.2,133.9 L184.6,132.2 L186.0,130.4 L187.3,128.6 L188.7,126.8 L190.0,125.0 L191.4,123.2 L192.7,121.4 L194.1,119.6 L195.4,117.8 L196.8,116.1 L198.1,114.4 L199.5,112.7 L200.8,111.0 L202.2,109.3 L203.5,107.7 L204.9,106.2 L206.2,104.7 L207.6,103.2 L208.9,101.8 L210.2,100.5 L211.6,99.2 L213.0,98.0 L214.3,96.8 L215.7,95.7 L217.0,94.7 L218.4,93.8 L219.7,92.9 L221.1,92.1 L222.4,91.4 L223.8,90.8 L225.1,90.3 L226.4,89.8 L227.8,89.5 L229.2,89.2 L230.5,89.0 L231.9,88.9 L233.2,88.8 L234.6,88.9 L235.9,89.0 L237.2,89.2 L238.6,89.5 L239.9,89.9 L241.3,90.3 L242.7,90.8 L244.0,91.4 L245.4,92.0 L246.7,92.7 L248.1,93.4 L249.4,94.2 L250.8,95.0 L252.1,95.9 L253.4,96.8 L254.8,97.7 L256.2,98.6 L257.5,99.5 L258.9,100.3 L260.2,101.2 L261.6,102.1 L262.9,102.9 L264.2,103.6 L265.6,104.3 L267.0,104.9 L268.3,105.4 L269.7,105.8 L271.0,106.1 L272.4,106.3 L273.7,106.3 L275.1,106.1 L276.4,105.7 L277.8,105.2 L279.1,104.4 L280.5,103.4 L281.8,102.1 L283.2,100.6 L284.5,98.7 L285.9,96.5 L287.2,93.9 L288.6,91.0 L289.9,87.7 L291.2,83.9 L292.6,79.7 L294.0,75.0 L295.3,69.8 L296.7,64.1 L298.0,57.8 L299.4,50.9 L300.7,43.4 L302.1,35.2 L303.4,26.3 L304.8,16.6"/><path fill="none" stroke="#1565c0" stroke-width="1.8" d="M67.2,20.3 L68.5,26.9 L69.9,33.2 L71.2,39.0 L72.6,44.5 L73.9,49.6 L75.2,54.5 L76.6,59.1 L77.9,63.4 L79.3,67.5 L80.7,71.4 L82.0,75.2 L83.4,78.7 L84.7,82.1 L86.1,85.4 L87.4,88.5 L88.8,91.6 L90.1,94.5 L91.5,97.3 L92.8,100.1 L94.2,102.8 L95.5,105.4 L96.9,107.9 L98.2,110.4 L99.6,112.8 L100.9,115.1 L102.2,117.5 L103.6,119.7 L105.0,121.9 L106.3,124.1 L107.7,126.2 L109.0,128.3 L110.3,130.3 L111.7,132.3 L113.1,134.2 L114.4,136.1 L115.8,137.9 L117.1,139.7 L118.5,141.4 L119.8,143.1 L121.2,144.6 L122.5,146.2 L123.8,147.7 L125.2,149.1 L126.6,150.4 L127.9,151.7 L129.2,152.9 L130.6,154.0 L132.0,155.0 L133.3,156.0 L134.7,156.9 L136.0,157.7 L137.4,158.4 L138.7,159.0 L140.1,159.6 L141.4,160.0 L142.8,160.4 L144.1,160.7 L145.5,160.9 L146.8,161.0 L148.2,161.0 L149.5,160.9 L150.9,160.7 L152.2,160.5 L153.6,160.1 L154.9,159.7 L156.2,159.2 L157.6,158.6 L159.0,157.9 L160.3,157.1 L161.7,156.2 L163.0,155.3 L164.4,154.3 L165.7,153.2 L167.1,152.0 L168.4,150.8 L169.8,149.5 L171.1,148.2 L172.5,146.8 L173.8,145.3 L175.2,143.8 L176.5,142.3 L177.9,140.7 L179.2,139.0 L180.6,137.3 L181.9,135.6 L183.2,133.9 L184.6,132.2 L186.0,130.4 L187.3,128.6 L188.7,126.8 L190.0,125.0 L191.4,123.2 L192.7,121.4 L194.1,119.6 L195.4,117.8 L196.8,116.1 L198.1,114.4 L199.5,112.7 L200.8,111.0 L202.2,109.3 L203.5,107.7 L204.9,106.2 L206.2,104.7 L207.6,103.2 L208.9,101.8 L210.2,100.5 L211.6,99.2 L213.0,98.0 L214.3,96.8 L215.7,95.7 L217.0,94.7 L218.4,93.8 L219.7,92.9 L221.1,92.1 L222.4,91.4 L223.8,90.8 L225.1,90.3 L226.4,89.9 L227.8,89.5 L229.2,89.3 L230.5,89.1 L231.9,89.0 L233.2,89.0 L234.6,89.1 L235.9,89.3 L237.2,89.6 L238.6,90.0 L239.9,90.4 L241.3,91.0 L242.7,91.6 L244.0,92.3 L245.4,93.1 L246.7,94.0 L248.1,95.0 L249.4,96.0 L250.8,97.1 L252.1,98.3 L253.4,99.6 L254.8,100.9 L256.2,102.3 L257.5,103.8 L258.9,105.4 L260.2,106.9 L261.6,108.6 L262.9,110.3 L264.2,112.1 L265.6,113.9 L267.0,115.8 L268.3,117.7 L269.7,119.7 L271.0,121.7 L272.4,123.8 L273.7,125.9 L275.1,128.1 L276.4,130.3 L277.8,132.5 L279.1,134.9 L280.5,137.2 L281.8,139.6 L283.2,142.1 L284.5,144.6 L285.9,147.2 L287.2,149.9 L288.6,152.7 L289.9,155.5 L291.2,158.4 L292.6,161.5 L294.0,164.6 L295.3,167.9 L296.7,171.3 L298.0,174.8 L299.4,178.6 L300.7,182.5 L302.1,186.6 L303.4,190.9 L304.8,195.5 L306.1,200.4 L307.5,205.5 L308.8,211.0 L310.2,216.8 L311.5,223.1 L312.9,229.7"/><path fill="none" stroke="#111111" stroke-width="2.8" d="M1.0,148.7 L2.3,147.3 L3.7,145.8 L5.1,144.3 L6.4,142.8 L7.8,141.2 L9.1,139.6 L10.4,137.9 L11.8,136.2 L13.2,134.5 L14.5,132.7 L15.8,131.0 L17.2,129.2 L18.6,127.4 L19.9,125.6 L21.2,123.8 L22.6,122.0 L23.9,120.2 L25.3,118.4 L26.7,116.7 L28.0,114.9 L29.3,113.2 L30.7,111.5 L32.1,109.9 L33.4,108.3 L34.8,106.7 L36.1,105.2 L37.4,103.7 L38.8,102.3 L40.2,100.9 L41.5,99.6 L42.8,98.4 L44.2,97.2 L45.6,96.1 L46.9,95.0 L48.2,94.1 L49.6,93.2 L50.9,92.4 L52.3,91.7 L53.7,91.0 L55.0,90.5 L56.4,90.0 L57.7,89.6 L59.1,89.3 L60.4,89.1 L61.8,89.0 L63.1,89.0 L64.4,89.1 L65.8,89.2 L67.2,89.5 L68.5,89.8 L69.9,90.2 L71.2,90.7 L72.6,91.3 L73.9,92.0 L75.2,92.8 L76.6,93.6 L77.9,94.5 L79.3,95.5 L80.7,96.6 L82.0,97.8 L83.4,99.0 L84.7,100.2 L86.1,101.6 L87.4,103.0 L88.8,104.4 L90.1,105.9 L91.5,107.5 L92.8,109.1 L94.2,110.7 L95.5,112.4 L96.9,114.1 L98.2,115.8 L99.6,117.6 L100.9,119.3 L102.2,121.1 L103.6,122.9 L105.0,124.7 L106.3,126.5 L107.7,128.3 L109.0,130.1 L110.3,131.9 L111.7,133.6 L113.1,135.3 L114.4,137.1 L115.8,138.7 L117.1,140.4 L118.5,142.0 L119.8,143.6 L121.2,145.1 L122.5,146.5 L123.8,148.0 L125.2,149.3 L126.6,150.6 L127.9,151.8 L129.2,153.0 L130.6,154.1 L132.0,155.1 L133.3,156.1 L134.7,156.9 L136.0,157.7 L137.4,158.4 L138.7,159.1 L140.1,159.6 L141.4,160.1 L142.8,160.4 L144.1,160.7 L145.5,160.9 L146.8,161.0 L148.2,161.0 L149.5,160.9 L150.9,160.7 L152.2,160.5 L153.6,160.1 L154.9,159.7 L156.2,159.2 L157.6,158.6 L159.0,157.9 L160.3,157.1 L161.7,156.2 L163.0,155.3 L164.4,154.3 L165.7,153.2 L167.1,152.0 L168.4,150.8 L169.8,149.5 L171.1,148.2 L172.5,146.8 L173.8,145.3 L175.2,143.8 L176.5,142.3 L177.9,140.7 L179.2,139.0 L180.6,137.3 L181.9,135.6 L183.2,133.9 L184.6,132.2 L186.0,130.4 L187.3,128.6 L188.7,126.8 L190.0,125.0 L191.4,123.2 L192.7,121.4 L194.1,119.6 L195.4,117.8 L196.8,116.1 L198.1,114.4 L199.5,112.7 L200.8,111.0 L202.2,109.3 L203.5,107.7 L204.9,106.2 L206.2,104.7 L207.6,103.2 L208.9,101.8 L210.2,100.5 L211.6,99.2 L213.0,98.0 L214.3,96.8 L215.7,95.7 L217.0,94.7 L218.4,93.8 L219.7,92.9 L221.1,92.1 L222.4,91.4 L223.8,90.8 L225.1,90.3 L226.4,89.9 L227.8,89.5 L229.2,89.3 L230.5,89.1 L231.9,89.0 L233.2,89.0 L234.6,89.1 L235.9,89.3 L237.2,89.6 L238.6,89.9 L239.9,90.4 L241.3,90.9 L242.7,91.6 L244.0,92.3 L245.4,93.1 L246.7,93.9 L248.1,94.9 L249.4,95.9 L250.8,97.0 L252.1,98.2 L253.4,99.4 L254.8,100.7 L256.2,102.0 L257.5,103.5 L258.9,104.9 L260.2,106.4 L261.6,108.0 L262.9,109.6 L264.2,111.3 L265.6,112.9 L267.0,114.7 L268.3,116.4 L269.7,118.1 L271.0,119.9 L272.4,121.7 L273.7,123.5 L275.1,125.3 L276.4,127.1 L277.8,128.9 L279.1,130.7 L280.5,132.4 L281.8,134.2 L283.2,135.9 L284.5,137.6 L285.9,139.3 L287.2,140.9 L288.6,142.5 L289.9,144.1 L291.2,145.6 L292.6,147.0 L294.0,148.4 L295.3,149.8 L296.7,151.0 L298.0,152.2 L299.4,153.4 L300.7,154.5 L302.1,155.5 L303.4,156.4 L304.8,157.2 L306.1,158.0 L307.5,158.7 L308.8,159.3 L310.2,159.8 L311.5,160.2 L312.9,160.5 L314.2,160.8 L315.6,160.9 L316.9,161.0 L318.2,161.0 L319.6,160.9 L321.0,160.7 L322.3,160.4 L323.7,160.0 L325.0,159.5 L326.4,159.0 L327.7,158.3 L329.1,157.6 L330.4,156.8 L331.8,155.9 L333.1,155.0 L334.5,153.9 L335.8,152.8 L337.2,151.6 L338.5,150.4 L339.9,149.1 L341.2,147.7 L342.6,146.3 L343.9,144.8 L345.2,143.3 L346.6,141.7 L348.0,140.1 L349.3,138.5 L350.7,136.8 L352.0,135.1 L353.4,133.3 L354.7,131.6 L356.1,129.8 L357.4,128.0 L358.8,126.2 L360.1,124.4 L361.5,122.6 L362.8,120.8 L364.2,119.0 L365.5,117.3 L366.9,115.5 L368.2,113.8 L369.6,112.1 L370.9,110.4 L372.2,108.8 L373.6,107.2 L375.0,105.7 L376.3,104.2 L377.7,102.7 L379.0,101.3"/><path stroke="#111111" stroke-width="3" d="M6,262h16"/><text x="26" y="266" font-size="12" fill="#263238">ημ x</text><path stroke="#d32f2f" stroke-width="3" d="M81,262h16"/><text x="101" y="266" font-size="12" fill="#263238">έως x</text><path stroke="#f57c00" stroke-width="3" d="M156,262h16"/><text x="176" y="266" font-size="12" fill="#263238">έως x³</text><path stroke="#2e7d32" stroke-width="3" d="M231,262h16"/><text x="251" y="266" font-size="12" fill="#263238">έως x⁵</text><path stroke="#1565c0" stroke-width="3" d="M306,262h16"/><text x="326" y="266" font-size="12" fill="#263238">έως x⁷</text></svg></span>
Στη γραφική παράσταση της αρχικής εικόνας οι καμπύλες δεν έχουν σχεδιαστεί με ακρίβεια· οι σωστές είναι αυτές του σχήματος. Επίσης, στον τύπο του \(\ln(1+x)\) της εικόνας ο δεύτερος όρος πρέπει να είναι \(-\frac{x^2}{2}\).
```
Evidence: στην εικόνα η «sin x» μηδενίζεται κοντά στο −2 και φτάνει πάνω από το 1, και γράφει t²/2· το SVG υπολογίστηκε από τους τύπους

OLD:
```
f(x)=f(a)+f'(a)(x-a)
+\frac{f''(a)}{2!}(x-a)^2
+\frac{f'''(a)}{3!}(x-a)^3+\cdots
\]
```
NEW:
```
\begin{aligned}
f(x)&=f(a)+f'(a)(x-a)\\
&\quad+\frac{f''(a)}{2!}(x-a)^2\\
&\quad+\frac{f'''(a)}{3!}(x-a)^3+\cdots
\end{aligned}
\]
```
Evidence: ίδιος τύπος, σπασμένος σε γραμμές· στα 390 px έβγαινε εκτός οθόνης (μέτρηση σε Chromium)

## 31 — Αρμονική σειρά: Απόκλιση, αθροίσματα που δεν είναι ακέραιοι και APMO 1997
OLD:
```
το συνολικό άθροισμα γίνεται όσο μεγάλο θέλουμε.
</p>
```
NEW:
```
το συνολικό άθροισμα γίνεται όσο μεγάλο θέλουμε.
</p>

<p>
Συγκεκριμένα, για \(r=1,2,4,\ldots\) προκύπτουν οι ομάδες
</p><div style="text-align: center;">\[
\frac12,\quad \frac13+\frac14,\quad \frac15+\cdots+\frac18,\ \ldots
\]</div><p>
και καθεμία είναι τουλάχιστον \(\frac12\). Η ομαδοποίηση που δείχνει η εικόνα, με φράγματα \(\frac12,\frac14,\frac18,\ldots\), δεν αρκεί για την απόδειξη, γιατί αυτά τα φράγματα έχουν πεπερασμένο άθροισμα.
</p>
```
Evidence: python με κλάσματα: και οι 10 ομάδες r=1…512 είναι ≥ 1/2· 1/2+1/4+1/8+… = 1

OLD:
```
Πολλασιάζουμε το \(H(1,n)\) με
```
NEW:
```
Πολλαπλασιάζουμε το \(H(1,n)\) με
```
Evidence: ορθογραφικό

OLD:
```
και επομένως ούτε το \(H(1,n)\) είναι ακέραιος.
</p>
```
NEW:
```
και επομένως ούτε το \(H(1,n)\) είναι ακέραιος.
</p>

<p>
<strong>Δεύτερος τρόπος.</strong> Έστω \(p\) ο μεγαλύτερος πρώτος που δεν ξεπερνά το \(n\). Από το αίτημα του Bertrand υπάρχει πρώτος ανάμεσα στο \(p\) και στο \(2p\), άρα \(n\lt 2p\). Αν το \(H(1,n)\) ήταν ακέραιος, ο αριθμός
</p><div style="text-align: center;">\[
n!\,H(1,n)=\sum_{i=1}^{n}\frac{n!}{i}
\]</div><p>
θα διαιρούνταν με το \(p\). Όμως όλοι οι προσθετέοι διαιρούνται με το \(p\) εκτός από τον \(\frac{n!}{p}\), άτοπο.
</p>
```
Evidence: σημείο (ii) της σελίδας του Excalibur (εικόνα της ανάρτησης 6)· python: n<2p και n!·H(1,n) όχι πολλαπλάσιο του p για n=2…200

OLD:
```
τη μεγαλύτερη δύναμη του \(2\) που διαιρεί τον \(k\).
</p>
```
NEW:
```
τον μεγαλύτερο εκθέτη \(a\) για τον οποίο το \(2^a\) διαιρεί τον \(k\).
</p>
```
Evidence: η πηγή ορίζει ως τάξη τον εκθέτη (2^α ∥ k)

OLD:
```
υπάρχει ακριβώς ένας με τη μεγαλύτερη τέτοια τάξη. Έστω \(q\) αυτός ο αριθμός.
```
NEW:
```
υπάρχει ακριβώς ένας με τη μεγαλύτερη τάξη \(h\). Πράγματι, ανάμεσα σε δύο αριθμούς της ίδιας τάξης υπάρχει πάντα ένας με μεγαλύτερη. Έστω \(q\) αυτός ο αριθμός. Επειδή \(m\lt n\), ισχύει \(h\ge1\).
```
Evidence: αιτιολόγηση από την πηγή· python: μοναδικό μέγιστο και h≥1 για m<40, n≤m+29

OLD:
```
Πολλασιάζουμε τώρα το
```
NEW:
```
Πολλαπλασιάζουμε τώρα το
```
Evidence: ορθογραφικό

OLD:
```
με \(2^hL\), όπου \(2^h\) είναι η μεγαλύτερη δύναμη του \(2\) που εμφανίζεται και \(L\) είναι το γινόμενο των κατάλληλων περιττών παραγόντων.
```
NEW:
```
με \(2^hL\), όπου \(L\) είναι το γινόμενο των περιττών παραγόντων που μένουν όταν διαιρέσουμε κάθε παρονομαστή με τη μεγαλύτερη δύναμη του \(2\) που τον διαιρεί.
```
Evidence: python: μόνο ο όρος του q βγαίνει περιττός για m<40, n≤m+29· με το L της πηγής η περίπτωση m=6, n=7 δίνει 14/6, όχι ακέραιο

OLD:
```
<h3 style="color: #546e7a;">3️⃣ Πρόβλημα AMPO 1997</h3>

<p>
Δίνεται το άθροισμα
</p><div style="text-align: center;">\[
S=
\frac1{1+\frac13}
+\frac1{\frac13+\frac16}
+\cdots+
\frac1{\frac1{1996}+\frac1{1993006}},
\]</div><p>
όπου οι παρονομαστές περιέχουν διαδοχικούς μερικούς όρους της ακολουθίας των αντιστρόφων των τριγωνικών αριθμών.
</p>

<p>
Να αποδειχθεί ότι</p><div style="text-align: center;">\[
\boxed{S&gt;1001}.
\]</div><h4 style="color: #607d8b;">Λύση</h4>

<p>
Έστω</p><div style="text-align: center;">\[
T_n=\frac{n(n+1)}2
\]</div><p>
ο \(n\)-οστός τριγωνικός αριθμός. Τότε</p><div style="text-align: center;">\[
\frac1{T_n}+\frac1{T_{n+1}}
=
\frac{2}{n(n+1)}
+
\frac{2}{(n+1)(n+2)}.
\]</div><p>
Με απλοποίηση παίρνουμε</p><div style="text-align: center;">\[
\frac1{T_n}+\frac1{T_{n+1}}
=
\frac{4}{n(n+2)}.
\]</div><p>
Επομένως</p>

\[
\frac{1}
{\frac1{T_n}+\frac1{T_{n+1}}}
=
\frac{n(n+2)}4.
\]

<p>
Στην πηγή το άθροισμα αναδιατάσσεται χρησιμοποιώντας την ταυτότητα</p><div style="text-align: center;">\[
1993006=\frac{1996\cdot1997}{2}.
\]</div><p>
Έτσι προκύπτει η εκτίμηση</p><div style="text-align: center;">\[
S
&gt;
\frac12
\left(
1996+1+\frac12+
\left(
\frac13+\cdots+\frac1{1024}
\right)
\right).
\]</div><p>
Το άθροισμα μέσα στην παρένθεση είναι θετικό, επομένως</p><div style="text-align: center;">\[
S&gt;
\frac12\left(1997+\frac12\right).
\]</div><p>
Με την πληρέστερη ομαδοποίηση των αρμονικών όρων που χρησιμοποιείται στην αρχική λύση, λαμβάνεται τελικά</p><div style="text-align: center;">\[
\boxed{S&gt;1001}.
\]</div>
```
NEW:
```
<h3 style="color: #546e7a;">3️⃣ Πρόβλημα APMO 1997</h3>

<p>
Δίνεται το άθροισμα
</p><div style="text-align: center;">\[
\begin{aligned}
S&=1+\frac1{1+\frac13}+\frac1{1+\frac13+\frac16}+\cdots\\[4pt]
&\quad+\frac1{1+\frac13+\frac16+\cdots+\frac1{1993006}},
\end{aligned}
\]</div><p>
όπου οι παρονομαστές είναι τα μερικά αθροίσματα των αντιστρόφων των τριγωνικών αριθμών. Να αποδειχθεί ότι \(S\gt1001\).
</p>

<h4 style="color: #607d8b;">Λύση</h4>

<p>
Έστω \(T_n=\frac{n(n+1)}2\) ο \(n\)-οστός τριγωνικός αριθμός. Επειδή \(\frac1{T_k}=2\left(\frac1k-\frac1{k+1}\right)\), οι ενδιάμεσοι όροι απαλείφονται και
</p><div style="text-align: center;">\[
\begin{aligned}
\frac1{T_1}+\cdots+\frac1{T_n}
&=2\left(1-\frac1{n+1}\right)\\[4pt]
&=\frac{2n}{n+1}.
\end{aligned}
\]</div><p>
Ισχύει \(1993006=\frac{1996\cdot1997}2=T_{1996}\), άρα το \(S\) έχει \(1996\) όρους:
</p><div style="text-align: center;">\[
\begin{aligned}
S&=\frac12\left(\frac21+\frac32+\cdots+\frac{1997}{1996}\right)\\[4pt]
&=\frac12\left(1996+1+\frac12+\cdots+\frac1{1996}\right).
\end{aligned}
\]</div><p>
Από το πρώτο πρόβλημα, για \(r=1,2,4,\ldots,512\) έχουμε 10 ομάδες με άθροισμα τουλάχιστον \(\frac12\) η καθεμία. Άρα
</p><div style="text-align: center;">\[
1+\frac12+\cdots+\frac1{1024}\ge1+10\cdot\frac12=6.
\]</div><p>
Επομένως
</p><div style="text-align: center;">\[
\boxed{S\gt\frac12(1996+6)=1001}.
\]</div><p>
<strong>Πηγή:</strong> Leung Tat-Wing, <a href="https://www.math.hkust.edu.hk/excalibur/v15_n5.pdf">«Harmonic Series (I)», Mathematical Excalibur, τόμος 15, τεύχος 5</a> (στα αγγλικά).
</p>
```
Evidence: σωστή εκφώνηση από τη σελίδα του Excalibur (v15_n5.pdf, 200)· κλάσματα: S = 1002,0882 = ½(1996+H₁₉₉₆) και H₁₀₂₄ ≥ 6· με τους παλιούς όρους το άθροισμα έβγαινε 6,6·10⁸

OLD:
```
H(m,n)=\frac1m+\frac1{m+1}+\cdots+\frac1n,
\qquad 1\le m&lt;n.
\]
```
NEW:
```
\begin{aligned}
H(m,n)&=\frac1m+\frac1{m+1}+\cdots+\frac1n,\\
&\qquad 1\le m\lt n.
\end{aligned}
\]
```
Evidence: ίδιος τύπος, σπασμένος σε γραμμές· στα 390 px έβγαινε εκτός οθόνης (μέτρηση σε Chromium)

## 32 — Πόσο κάνει η σειρά 1/2! + 2/3! + 3/4! + 4/5! + …; Ερώτηση πολλαπλής επιλογής
OLD:
```
άπειρης αριθμητικής σειράς:
```
NEW:
```
άπειρης σειράς:
```
Evidence: οι όροι 1/2, 1/3, 1/8, … δεν είναι αριθμητική πρόοδος

OLD:
```
<p>
<span class="katex-display"><span class="katex"><span class="katex-mathml"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><semantics><mrow><mfrac><mn>1</mn><mrow><mn>2</mn><mo stretchy="false">!</mo></mrow></mfrac><mo>+</mo><mfrac><mn>2</mn><mrow><mn>3</mn><mo stretchy="false">!</mo></mrow></mfrac><mo>+</mo><mfrac><mn>3</mn><mrow><mn>4</mn><mo stretchy="false">!</mo></mrow></mfrac><mo>+</mo><mfrac><mn>4</mn><mrow><mn>5</mn><mo stretchy="false">!</mo></mrow></mfrac><mo>+</mo><mo>⋯</mo></mrow></semantics></math></span></span></span></p>
```
NEW:
```
<div>\[\frac1{2!}+\frac2{3!}+\frac3{4!}+\frac4{5!}+\cdots\]</div>
```
Evidence: MathML από KaTeX σε LaTeX, ίδιοι όροι

OLD:
```
<li>Α) $\dfrac{e - 1}{e}​$</li>
```
NEW:
```
<li>Α) $\dfrac{e - 1}{e}$</li>
```
Evidence: αφαίρεση αόρατου χαρακτήρα U+200B

OLD:
```
<li>Β) $11$</li>
```
NEW:
```
<li>Β) $1$</li>
```
Evidence: διπλή αντιγραφή του «1»· mpmath nsum = 1 και οι άλλες επιλογές είναι 0,632, 0,718 και 1,5

OLD:
```
<li>Δ)$\dfrac{3}{2}$​</li></ul></h4>
```
NEW:
```
<li>Δ) $\dfrac{3}{2}$</li></ul></h4>
<details style="margin: 14px 0;"><summary style="cursor: pointer; font-weight: bold;">Απάντηση</summary>
<div>Ο γενικός όρος είναι</div>
<div>\[\frac{n}{(n+1)!}=\frac{(n+1)-1}{(n+1)!}=\frac1{n!}-\frac1{(n+1)!}.\]</div>
<div>Το άθροισμα των πρώτων $N$ όρων είναι τηλεσκοπικό και ισούται με $1-\frac1{(N+1)!}$.</div>
<div>Όταν $N\to\infty$, το άθροισμα τείνει στο $1$. Σωστή είναι η επιλογή Β.</div>
</details>
```
Evidence: mpmath nsum: 1,0

## 34 — Ο Igor Tamm και η σειρά Maclaurin: Μια ερώτηση ζωής ή θανάτου στην Οδησσό
OLD:
```
<p>Στη διάρκεια της Ρωσικής Επανάστασης, ο μαθηματικός φυσικός <strong>Igor Tamm</strong>, τότε καθηγητής στο Πανεπιστήμιο της Οδησσού, συνελήφθη από ένοπλους αντικομμουνιστές σε ένα χωριό
```
NEW:
```
<p>Την ιστορία διηγείται ο φυσικός George Gamow στην αυτοβιογραφία του <em>My World Line</em> (1970). Στα ταραγμένα χρόνια μετά τη Ρωσική Επανάσταση, ο <strong>Igor Tamm</strong>, τότε νεαρός καθηγητής φυσικής στην Οδησσό, συνελήφθη από ένοπλους του Nestor Makhno σε ένα χωριό
```
Evidence: Gamow, My World Line, σ. 19–20, στο stafforini.com/tags/ukraine (ανοίχτηκε)

OLD:
```
είχε πάει να ανταλλάξει ασημικά για τρόφιμα.
```
NEW:
```
είχε πάει να ανταλλάξει ασημένια κουτάλια με τρόφιμα.
```
Evidence: Gamow, My World Line, σ. 19–20, στο stafforini.com/tags/ukraine (ανοίχτηκε): «half a dozen silver spoons»

OLD:
```
πως ήταν καθηγητής μαθηματικών, ο αρχηγός τον κοίταξε με δυσπιστία:
```
NEW:
```
πως ήταν καθηγητής και δίδασκε μαθηματικά, ο αρχηγός τού είπε:
```
Evidence: Gamow, My World Line, σ. 19–20, στο stafforini.com/tags/ukraine (ανοίχτηκε): «I teach mathematics»

OLD:
```
περικόπτοντας τη σειρά Taylor μιας συνάρτησης μετά από n όρους. Κάν' το, και θα ελευθερωθείς. Αν αποτύχεις, θα σε πυροβολήσω».</p>
```
NEW:
```
κόβοντας τη σειρά Maclaurin στον n-οστό όρο. Κάν' το και θα φύγεις ελεύθερος. Αν αποτύχεις, θα τουφεκιστείς!»</p>
<p>Η σειρά Maclaurin είναι η σειρά Taylor γύρω από το 0.</p>
```
Evidence: Gamow, My World Line, σ. 19–20, στο stafforini.com/tags/ukraine (ανοίχτηκε): «cutting off Maclaurin’s series at the nth term…»

OLD:
```
<h3 style="color: #92400e; margin-top: 0px;">✏️ Η απάντηση στη σκόνη</h3>
<p>Με τρεμάμενο δάχτυλο, κάτω από την κάννη του όπλου, ο Tamm έγραψε αργά στη σκόνη τον τύπο του υπολοίπου <b>Taylor (μορφή Lagrange)</b>:</p>
```
NEW:
```
<h3 style="color: #92400e; margin-top: 0px;">✏️ Η απάντηση</h3>
<p>Με χέρι που έτρεμε και κάτω από την κάννη του όπλου, ο Tamm κατάφερε να βρει τη λύση. Σε άλλη εκδοχή, που αποδίδεται στην εφημερίδα The Observer, έγραψε την απάντηση με το δάχτυλο στη σκόνη. Ο Gamow δεν γράφει ποιον τύπο έδωσε. Μια γνωστή απάντηση στο ερώτημα είναι το υπόλοιπο του τύπου <b>Taylor σε μορφή Lagrange</b>:</p>
```
Evidence: Gamow, My World Line, σ. 19–20, στο stafforini.com/tags/ukraine (ανοίχτηκε)· σκόνη: αναδημοσίευση του Observer στο courses.cs.umbc.edu (ανοίχτηκε)

OLD:
```
(x-a)^{n+1}, \quad \xi \in (a,x) \]
</div>
```
NEW:
```
(x-a)^{n+1} \]
</div>
<p>Εδώ το \(\xi\) βρίσκεται ανάμεσα στο \(a\) και στο \(x\). Για τη σειρά Maclaurin θέτουμε \(a=0\).</p>
```
Evidence: mpmath με eˣ, a=1, n=3: ξ=0,866 για x=0,3, άρα ισχύει και για x<a

OLD:
```
<p>Ο αρχηγός κοίταξε την απάντηση, και του έκανε νόημα να φύγει. Ο Tamm κέρδισε το βραβείο <b>Νόμπελ Φυσικής το 1958</b>, για την ερμηνεία της <b>ακτινοβολίας Cherenkov</b> — αλλά ποτέ δεν έμαθε την ταυτότητα εκείνου του ασυνήθιστου ληστή.&nbsp;</p><p>Σύμφωνα με ορισμένες αναδιηγήσεις της ιστορίας, ο αρχηγός ανήκε πιθανότατα σε μία από τις ομάδες του Ουκρανού αναρχικού διοικητή <strong>Nestor Makhno</strong>, που δρούσαν στην περιοχή εκείνη την περίοδο — αν και η ακριβής του ταυτότητα παραμένει, μέχρι σήμερα, άγνωστη.</p>
```
NEW:
```
<p>«Σωστά!», είπε ο αρχηγός. «Τώρα βλέπω ότι είσαι πράγματι καθηγητής. Πήγαινε σπίτι σου!»</p>
<p>Ο Tamm μοιράστηκε το <b>Νόμπελ Φυσικής του 1958</b> με τους Pavel Cherenkov και Ilya Frank, για την ανακάλυψη και την ερμηνεία της <b>ακτινοβολίας Cherenkov</b>. Η ιστορία στηρίζεται στη διήγηση του Gamow, που γράφει ότι του την είπε ο ίδιος ο Tamm.</p>
<p><a href="https://stafforini.com/tags/ukraine/">Το απόσπασμα του Gamow (στα αγγλικά)</a></p>
```
Evidence: Gamow, My World Line, σ. 19–20, στο stafforini.com/tags/ukraine (ανοίχτηκε)· Νόμπελ: en.wikipedia.org/wiki/Igor_Tamm (ανοίχτηκε)

## TITLE 0: Η σειρά 1 − 2 + 3 − 4 + …: Μερικά αθροίσματα και η παράδοξη ισότητα του Euler
## TITLE 1: Σειρά Flint Hills: Το άθροισμα των 1/(n³ημ²n) και ο ρόλος του π
## TITLE 2: Σειρά Fourier και τετραγωνικό κύμα: Οι τύποι των συντελεστών σε μία εικόνα
## TITLE 3: Συντελεστές Fourier: Πώς τους βρίσκουμε με την ορθογωνιότητα (βίντεο)
## TITLE 4: Τρεις τρόποι να γράψουμε το 1 με άπειρες σειρές: Γεωμετρική, τηλεσκοπική και e
## TITLE 5: Οι σειρές του Madhava για ημίτονο, συνημίτονο, τόξο εφαπτομένης και π/4
## TITLE 6: Αρμονική σειρά: Σελίδα του περιοδικού Mathematical Excalibur με τρία παραδείγματα
## TITLE 7: Σειρά Taylor και σειρά Maclaurin: Οι τύποι με το υπόλοιπο σε μία εικόνα
## TITLE 8: Τύπος του Taylor με υπόλοιπο Lagrange και σειρά Maclaurin: Όλοι οι τύποι
## TITLE 9: Ο Άγγλος μαθηματικός Brook Taylor και η σειρά που φέρει το όνομά του
## TITLE 10: Πολυώνυμα Taylor με εμβαδά: Από πού προέρχεται ο όρος δεύτερου βαθμού
## TITLE 11: Τι είναι οι άπειρες σειρές; Βίντεο με κινούμενα σχέδια του MyWhyU
## TITLE 12: Άθροισμα αντιστρόφων του 1 + 2 + … + n και του 1² + 2² + … + n²: Δύο σειρές
## TITLE 13: Η e^(−x²) και το πολυώνυμο 1 − x² + x⁴/2: Μια εικόνα από τον Pickover
## TITLE 14: Ζοζέφ Φουριέ: Από τη διάδοση της θερμότητας στις τριγωνομετρικές σειρές
## TITLE 15: Σειρά Taylor–Maclaurin: Τα αναπτύγματα των eˣ, ημ x και συν x
## TITLE 16: Προσέγγιση της e^(−x²) με πολυώνυμο τετάρτου βαθμού κοντά στο 0
## TITLE 17: Εναλλασσόμενη σειρά 1 − 1/2⁴ + 1/3⁴ − 1/4⁴ + …: Υπολογισμός από το π⁴/90
## TITLE 18: Σειρά Taylor και σειρά Maclaurin: Ορισμοί και ένα αντιπαράδειγμα
## TITLE 19: Σειρές Fourier: Ορισμός, συντελεστές και το παράδειγμα της f(x) = x
## TITLE 20: Δυναμοσειρά Taylor γύρω από ένα σημείο x₀: Σύντομος ορισμός
## TITLE 21: Οι σειρές Taylor, Fourier, Laurent και Riemann σε ένα μαθηματικό αστείο
## TITLE 22: Συγκλίνει η σειρά με γενικό όρο n/(2n+1)!; Βρείτε το ακριβές άθροισμα
## TITLE 23: Τηλεσκοπική σειρά με γενικό όρο (n⁴+n³+n²−n+1)/(n⁶−1): Πόσο κάνει;
## TITLE 24: Σύγκλιση και απόκλιση: Δύο σειρές με log k και log log k που μοιάζουν
## TITLE 25: Λάιμπνιτς και Χόυχενς, 1672: Το άθροισμα των αντιστρόφων των τριγωνικών αριθμών
## TITLE 26: Σειρά Laurent: Ορισμός, συντελεστές και το παράδειγμα της e^(1/z)
## TITLE 27: Γαμήλια τούρτα του Γαβριήλ: Πεπερασμένος όγκος με άπειρη επιφάνεια
## TITLE 28: Αρμονική σειρά 1 + 1/2 + 1/3 + …: Γιατί αποκλίνει τόσο αργά
## TITLE 29: Ο ελέφαντας του von Neumann: Μια καμπύλη Fourier με τέσσερις παραμέτρους
## TITLE 30: Πολυώνυμα Taylor του ημιτόνου: Πώς πλησιάζουν την καμπύλη όσο μεγαλώνει ο βαθμός
## TITLE 31: Αρμονική σειρά: Απόκλιση, αθροίσματα που δεν είναι ακέραιοι και APMO 1997
## TITLE 32: Πόσο κάνει η σειρά 1/2! + 2/3! + 3/4! + 4/5! + …; Ερώτηση πολλαπλής επιλογής
## TITLE 33: Άθροισμα όλων των ακεραίων: Είναι μηδέν ή δεν υπάρχει;
## TITLE 34: Ο Igor Tamm και η σειρά Maclaurin: Μια ερώτηση ζωής ή θανάτου στην Οδησσό

## DESC
- 0: Η σειρά 1 − 2 + 3 − 4 + … αποκλίνει· δείτε τα μερικά αθροίσματά της και πώς παίρνει γενικευμένη τιμή κατά Abel.
- 1: Τι είναι η σειρά Flint Hills, γιατί το 355 προκαλεί άλμα στο άθροισμά της και πώς συνδέεται με το μέτρο αρρητότητας του π.
- 2: Οι τύποι της σειράς Fourier και των συντελεστών της, με εικόνα που δείχνει την προσέγγιση ενός τετραγωνικού κύματος.
- 3: Βίντεο για τους συντελεστές Fourier και σύντομη εξήγηση με την ορθογωνιότητα ημιτόνων και συνημιτόνων.
- 4: Μια γεωμετρική σειρά, μια τηλεσκοπική σειρά και το γινόμενο των σειρών του e και του 1/e, που δίνουν όλες τον αριθμό 1.
- 5: Οι σειρές Madhava για το ημίτονο, το συνημίτονο, το τόξο εφαπτομένης και το π/4, με διόρθωση ενός λάθους της εικόνας.
- 6: Σελίδα του Leung Tat-Wing στο Mathematical Excalibur για την αρμονική σειρά, με τρία λυμένα παραδείγματα.
- 7: Οι τύποι της σειράς Taylor με υπόλοιπο και της σειράς Maclaurin συγκεντρωμένοι σε μία εικόνα.
- 8: Ο τύπος του Taylor με υπόλοιπο Lagrange, η σειρά Taylor και η σειρά Maclaurin, με εξήγηση για τη θέση του ξ.
- 9: Ποιος ήταν ο Brook Taylor και τι λέει ο τύπος της σειράς Taylor, με παράδειγμα τη συνάρτηση 1/x γύρω από το 1.
- 10: Μάθημα του 3Blue1Brown που εξηγεί με ένα ορθογώνιο και ένα τρίγωνο τους πρώτους όρους ενός πολυωνύμου Taylor.
- 11: Βίντεο με κινούμενα σχέδια για τις άπειρες σειρές, με ένα απλό παράδειγμα σύγκλισης και ένα απόκλισης.
- 12: Δύο άπειρες σειρές με παρονομαστές 1+2+…+n και 1²+2²+…+n²: απόδειξη σύγκλισης και υπολογισμός των αθροισμάτων.
- 13: Η καμπύλη της e^(−x²) και το πολυώνυμο που την προσεγγίζει κοντά στο 0, σε εικόνα από τον λογαριασμό @pickover.
- 14: Ο Ζοζέφ Φουριέ, η μελέτη της θερμότητας και οι σειρές Fourier, με διάλεξη του Raymond Flood από το Gresham College.
- 15: Τι είναι η σειρά Taylor–Maclaurin, με τα αναπτύγματα της εκθετικής, του ημιτόνου και του συνημιτόνου και τις χρήσεις τους.
- 16: Πώς η συνάρτηση e^(−x²) προσεγγίζεται από πολυώνυμο τετάρτου βαθμού κοντά στο 0 και πού χαλάει η προσέγγιση.
- 17: Με δεδομένο ότι οι αντίστροφοι των τετάρτων δυνάμεων έχουν άθροισμα π⁴/90, ζητείται η εναλλασσόμενη σειρά τους.
- 18: Οι ορισμοί των σειρών Taylor και Maclaurin και παράδειγμα συνάρτησης που δεν ισούται με τη σειρά Maclaurin της.
- 19: Ορισμός της σειράς Fourier και των συντελεστών της για περιοδική συνάρτηση, με παράδειγμα την f(x) = x στο (−π, π).
- 20: Σύντομος ορισμός της σειράς Taylor μιας συνάρτησης γύρω από ένα σημείο και της σειράς Maclaurin.
- 21: Μια αφίσα «MATHFLIX» με τις μαθηματικές σειρές Taylor, Fourier, Laurent και Riemann και σύντομη εξήγηση για καθεμία.
- 22: Άσκηση στις άπειρες σειρές με παρονομαστή (2n+1)!: έλεγχος σύγκλισης και ακριβής υπολογισμός του αθροίσματος.
- 23: Άσκηση με τηλεσκοπική σειρά και ανάλυση σε απλά κλάσματα, όπου ζητείται το p+q του αθροίσματος p/q.
- 24: Δύο σχεδόν ίδιες σειρές με διπλό λογάριθμο: η μία συγκλίνει και η άλλη αποκλίνει, με το ολοκληρωτικό κριτήριο.
- 25: Το πρόβλημα που έθεσε ο Χόυχενς στον Λάιμπνιτς για τους αντιστρόφους των τριγωνικών αριθμών, με υπόδειξη και λύση.
- 26: Ο ορισμός της σειράς Laurent, ο τύπος των συντελεστών της και ένα παράδειγμα συνάρτησης με ιδιομορφία στο 0.
- 27: Μια τούρτα με άπειρους κυλίνδρους ακτίνας 1/n: υπολογισμός του όγκου και της επιφάνειάς της με άπειρες σειρές.
- 28: Γιατί η αρμονική σειρά ξεπερνά κάθε αριθμό, πόσο αργά μεγαλώνει και πώς συνδέεται με τον συλλέκτη κουπονιών.
- 29: Η φράση του von Neumann για τον ελέφαντα, η συνάντηση Dyson και Fermi και η καμπύλη Fourier που τον σχεδιάζει.
- 30: Τα πολυώνυμα Taylor βαθμού 1, 3, 5 και 7 δίπλα στο ημίτονο, σε ακριβές σχήμα, με τον γενικό τύπο της σειράς.
- 31: Τρία προβλήματα με λύσεις: η απόκλιση της αρμονικής σειράς, αθροίσματα που δεν είναι ακέραιοι και ένα θέμα της APMO.
- 32: Ερώτηση πολλαπλής επιλογής για το άθροισμα μιας σειράς με παραγοντικά, με σύντομη τηλεσκοπική λύση.
- 33: Γιατί η συμμετρική άθροιση των ακεραίων δίνει μηδέν, ενώ η αντίστοιχη άπειρη σειρά δεν συγκλίνει.
- 34: Η διήγηση του George Gamow για τον φυσικό Igor Tamm, που κλήθηκε να εκτιμήσει το σφάλμα μιας σειράς για να σωθεί.

## DUP 6 — 5306406050374692797, 5879134537568623537, ίδιο άρθρο· το 31 είναι η ελληνική απόδοση και πήρε τη δεύτερη απόδειξη και την πηγή

## DUP 7 — 1322773354266832355, 6713835930431687029, ίδιοι ακριβώς τύποι σε άλλη εικόνα· το 8 έχει και συνδέσμους

## DUP 13 — 7008886125018316196, 5403778396241255391, ίδια εικόνα· το 16 έχει και βίντεο και πήρε την πηγή @pickover

## DUP 20 — 7023546229230842070, 6787057669139528384, ίδιοι ορισμοί Taylor/Maclaurin με λάθη· το 18 είναι πληρέστερο

## DUP 14 — 8994157158935630492, 1603862988270022217, εκτός παρτίδας: ίδιο βίντεο 3bQz6k2FRu4 με μία γενική φράση

## IMG 4 — 5769959610650861505: διακοσμητική εικόνα με ανύπαρκτους τύπους και τη λέξη «Telescping»· προτείνεται να φύγει, προστέθηκε ακριβές SVG

## IMG 5 — 836103410214902300: η σειρά του ημιτόνου αρχίζει με 1 αντί για x· γράφτηκε διόρθωση κάτω από την εικόνα

## IMG 30 — 3171209920797909982: λάθος γράφημα του ημιτόνου και t²/2 αντί x²/2· προστέθηκε ακριβές SVG και διόρθωση

## IMG 31 — 5879134537568623537: τα φράγματα ≥1/2, ≥1/4, ≥1/8 δεν αποδεικνύουν απόκλιση· γράφτηκε διευκρίνιση

## NOTES
- 1: η σύγκλιση διατυπώνεται ως ανακοίνωση (OpenAI, 24-9-2026, μέσω MathWorld). Η απόδειξη δεν ελέγχθηκε και μια αναζήτηση στον ιστό δεν βρήκε ανεξάρτητη επιβεβαίωση.
- 24: χωρίς αλλαγές· άθροισμα 38,406768 (Euler–Maclaurin με N=2000 και 20000).
- 25: άλλαξε μόνο το σπάσιμο ενός τύπου· άθροισμα 2 (mpmath). Το ότι ο Χόυχενς έθεσε το πρόβλημα το 1672 το αναφέρει ο S. Strogatz (New York Times, 30-6-2025), όπως παρατίθεται στο simanaitissays.com. Οι δύο πηγές της ανάρτησης (MAA, ΑΠΘ) δεν ανοίχτηκαν. Η εικόνα δείχνει την απάντηση.
- 27: χωρίς αλλαγές· π³/6 = 5,16771 και οριζόντιες επιφάνειες π (mpmath). Το άρθρο του Fleron επιβεβαιώθηκε στο Crossref, δεν διαβάστηκε.
- 29: οι εξισώσεις και τα στοιχεία Dyson–Fermi συμφωνούν με τη Wikipedia και το εύρος της καμπύλης με την εικόνα. Οι εργασίες επιβεβαιώθηκαν μόνο στο Crossref.
- 33: χωρίς αλλαγές· S_n = 0 και T_n = n+1 για n = 1, 5, 50.
- 34: η εικόνα δείχνει τον τύπο της δευτεροβάθμιας, όχι σειρά Taylor (διακοσμητική). Το αν συνέβη πράγματι το περιστατικό δεν επαληθεύτηκε· αποδίδεται στον Gamow.
- 15, 17: ψευδοτύποι στο φόντο των εικόνων (διακοσμητικοί).
- 3, 11, 14, 16: τα βίντεο ελέγχθηκαν μόνο με oEmbed· δεν προβλήθηκαν.
- 14: οι τομείς εφαρμογής των σειρών Fourier (γεωλογία, αστρονομία κ.ά.) υπήρχαν ήδη και δεν ελέγχθηκαν με πηγή.
