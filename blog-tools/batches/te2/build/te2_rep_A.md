# te2 group A: posts 0–38

## DUP te2#24 te2#47
Post ids 9062543039430922776 and 2410048544448306716: the same picture (Ferdinand Bol, Portrait of a mathematician). KEEP te2#24, DELETE te2#47 (no comments in either; #47 has nothing of its own). Checked over all 77 posts (contact sheets, file names, difference hash against te1–te4): no other duplicates inside te2. #60 and #61 share only a file name, the pictures differ.

## DUP te2#17 272621412788182182
KEEP 272621412788182182 «Το «Δύσκολο πρόβλημα» του πίνακα του Μπογκντάνοφ-Μπέλσκι: Πόσο κάνει;» (https://www.eisatopon.gr/2025/08/bogdanov-belsky.html, HTTP 200, with picture, hint and answer), DELETE te2#17 (8608744903828282369): same painting, same fraction, broken picture (the address returns an HTML page, not an image), no comments. The same subject is also in 3763594737556385095 and 6713500844256069585, both live (outside this batch).

## DEADLINK 4
post 6952778159195015932. The only link, http://www.psc.edu.gr/video-library.php?1, does not open: www.psc.edu.gr and psc.edu.gr do not resolve (dns.google: Status 2, «Lame delegation at psc.edu.gr»). The post is only an announcement of that lecture.

## DEADLINK 16
post 5952896929313413180. www.venetokleio.gr and venetokleio.gr do not exist in the DNS (dns.google: Status 3, NXDOMAIN); the dl.dropboxusercontent.com/u/… PDF gives HTTP 404. Nothing else in the post.

## 0 — Origami
OLD:
```
&nbsp;Ο στόχος αυτής της τέχνης είναι να δημιουργηθεί μια αναπαράσταση ενός αντικειμένου με δίπλωμα, και όχι τσαλάκωμα κατά προτίμηση, ενός γεωμετρικού σχήματος,&nbsp;χωρίς χρήση κόλλας ή κοπής του χαρτιού, και χρησιμοποιώντας μόνο ένα κομμάτι χαρτί.
```
NEW:
```
 Στην κλασική μορφή της φτιάχνουμε ένα αντικείμενο ή ένα γεωμετρικό σχήμα μόνο με διπλώσεις, από ένα φύλλο χαρτί, χωρίς ψαλίδι και κόλλα. Στο <b>αρθρωτό origami</b> (modular origami) διπλώνουμε πολλά ίδια κομμάτια και τα συνδέουμε μεταξύ τους. Έτσι φτιάχνονται τα πολύεδρα των εικόνων.
```
Evidence: The text said «only one sheet», but the polyhedra and the swans of the pictures are made of many units. https://en.wikipedia.org/wiki/Modular_origami : «individual modules or units are created out of sheets of paper and assembled…», «the rule of restriction to one sheet of paper is abandoned».

OLD:
```
alt="▪ Η τέχνη του Origami"
```
NEW:
```
alt="Τουλίπα origami με πορτοκαλί άνθος και πράσινο κοτσάνι"
```
Evidence: Picture opened.

OLD:
```
alt="Origami εικοσάεδρο" src="http://
```
NEW:
```
alt="Δύο εικοσάεδρα origami από πολύχρωμα κομμάτια χαρτιού" src="https://
```
Evidence: https works (HTTP 200).

OLD:
```
alt="▪ Η τέχνη του Origami - Εικόνα 2"
```
NEW:
```
alt="Φωτογραφική μηχανή διπλωμένη από χαρτονόμισμα"
```
Evidence: Picture opened.

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:auto;max-width:min(100%,340px);" src="http://mathworld.wolfram.com/images/gifs/icosah-o.jpg" alt="▪ Η τέχνη του Origami - Εικόνα 3"/></div>
```
NEW:
```

```
Evidence: The same picture (icosah-o.jpg) appears twice in the post; the second copy goes.

OLD:
```
alt="▪ Η τέχνη του Origami - Εικόνα 4"
```
NEW:
```
alt="Δύο κύκνοι από πολλά μικρά διπλωμένα κομμάτια χαρτιού"
```
Evidence: Picture opened.

OLD:
```
alt="▪ Η τέχνη του Origami - Εικόνα 5"
```
NEW:
```
alt="Στρουθοκάμηλος origami"
```
Evidence: Picture opened.

OLD:
```
alt="▪ Η τέχνη του Origami - Εικόνα 6"
```
NEW:
```
alt="Κόκκινο λουλούδι origami με μυτερά πέταλα"
```
Evidence: Picture opened.

OLD:
```
alt="Origami μεγάλη rhombicosidodecahedron" src="http://
```
NEW:
```
alt="Μεγάλο ρομβοεικοσιδωδεκάεδρο origami" src="https://
```
Evidence: MathWorld Origami page: «Origami great rhombicosidodecahedron»; https works.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Τα δύο πολύεδρα των εικόνων έχουν όνομα. Το <b>εικοσάεδρο</b> έχει 20 τριγωνικές έδρες, 30 ακμές και 12 κορυφές. Το <b>μεγάλο ρομβοεικοσιδωδεκάεδρο</b> έχει 62 έδρες (30 τετράγωνα, 20 κανονικά εξάγωνα και 12 κανονικά δεκάγωνα), 180 ακμές και 120 κορυφές.</p>
<p style="text-align: justify;">Και στα δύο ισχύει ο τύπος του Euler, κορυφές − ακμές + έδρες = 2:</p>
<div style="text-align: center;">\(12-30+20=2\)<br />\(120-180+62=2\)</div>
<p style="text-align: justify;">Οι ακμές του δεύτερου βγαίνουν από τις έδρες, αφού κάθε ακμή ανήκει σε δύο έδρες: \((30\cdot4+20\cdot6+12\cdot10):2=180\).</p>
</article>
```
Evidence: Computed: 30+20+12=62; (120+120+120)/2=180; 180 edges with 3 faces per vertex → 120 vertices; 120-180+62=2; 12-30+20=2. Names of the pictures: https://mathworld.wolfram.com/Origami.html (icosah-o «Origami icosahedron», grrhoi-o «Origami great rhombicosidodecahedron»).


## 1 — Euclid, Urbino studiolo
OLD:
```
alt="▪ O Ευκλείδης Γεωμετρεί"
```
NEW:
```
alt="Ο Ευκλείδης με διαβήτη και πινακίδα, πίνακας από το studiolo του Ουρμπίνο"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ο πίνακας ανήκει στη σειρά με τους 28 «επιφανείς άνδρες» που κοσμούσαν το σπουδαστήριο (<em>studiolo</em>) του δούκα Federico da Montefeltro στο Ουρμπίνο. Η σειρά αποδίδεται στους <b>Justus van Gent</b> και <b>Pedro Berruguete</b> και ζωγραφίστηκε τη δεκαετία του 1470. Σήμερα είναι μοιρασμένη ανάμεσα στο Λούβρο και στην Εθνική Πινακοθήκη των Μάρκε στο Ουρμπίνο· ο Ευκλείδης βρίσκεται στο Ουρμπίνο.</p>
<p style="text-align: justify;">Ο Ευκλείδης κρατά διαβήτη πάνω από μια πινακίδα. Η επιγραφή κάτω γράφει <b>EVCLIDI MEGAREN</b>, δηλαδή «στον Ευκλείδη τον Μεγαρέα», και κρύβει ένα λάθος της εποχής: ο συγγραφέας των <em>Στοιχείων</em> έδρασε στην Αλεξάνδρεια γύρω στο 300 π.Χ. Ο Ευκλείδης από τα Μέγαρα ήταν παλαιότερος φιλόσοφος, μαθητής του Σωκράτη. Βυζαντινοί και λόγιοι της Αναγέννησης τους μπέρδευαν.</p>
</article>
```
Evidence: it.wikipedia Studiolo di Federico da Montefeltro (raw): «Euclide» marked «A Urbino», file «Euclidi Megaren (Euclide) - Studiolo di Federico da Montefeltro.jpg». https://en.wikipedia.org/wiki/Renaissance_in_Urbino : «twenty-eight portraits of illustrious men…, the work of Justus van Gent and Pedro Berruguete, and today divided between the Louvre Museum and the National Gallery of the Marches». https://en.wikipedia.org/wiki/Justus_van_Gent : in Urbino documented 1473–1475, died around 1480. https://en.wikipedia.org/wiki/Euclid : «early Renaissance scholars mistook him for the earlier philosopher Euclid of Megara»; «a pupil of Socrates». Inscription read in the picture.


## 2 — Archimedes statue by Giuseppe Villa
OLD:
```
alt="▪ Άγαλμα Αρχιμήδη"
```
NEW:
```
alt="Άγαλμα του Αρχιμήδη με κοίλο κάτοπτρο, έργο του Giuseppe Villa"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
<div class="separator" style="clear: both; text-align: center;"><b style="background-color: #ffe599;"><span style="text-align: -webkit-auto;">Giuseppe Villa (c. 1870) -&nbsp;</span><span style="text-align: -webkit-auto;">Liceo Scientifico “Corbino”</span></b></div>
```
NEW:
```
<div style="text-align: center;"><b>Giuseppe Villa, 1870 – Liceo Scientifico «Corbino», Συρακούσες</b></div>
```
Evidence: Caption out of the separator; source gives 1870 and the city.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το άγαλμα είναι έργο του γλύπτη Giuseppe Villa και βρίσκεται στο λύκειο «Orso Mario Corbino» των Συρακουσών. Ο Αρχιμήδης σκιάζει τα μάτια με το χέρι και κοιτάζει μακριά. Δίπλα του, πάνω σε βάση με κοχλία, στέκεται ένα κοίλο κάτοπτρο.</p>
<p style="text-align: justify;">Η σκηνή θυμίζει την παράδοση για τα <b>κάτοπτρα που έκαψαν τα ρωμαϊκά πλοία</b> στην πολιορκία των Συρακουσών. Σύμφωνα με τοπική αφήγηση, το έργο αρχικά υποτιμήθηκε, επειδή το γερασμένο πρόσωπο δεν ταίριαζε με το νεανικό και αθλητικό σώμα.</p>
<p style="text-align: justify;">Η γεωμετρία πίσω από την παράδοση είναι σωστή: ένα παραβολικό κάτοπτρο \(y=\dfrac{x^2}{4f}\) στέλνει όλες τις ακτίνες που έρχονται παράλληλα στον άξονά του στο ίδιο σημείο, την εστία, σε απόσταση \(f\) από την κορυφή. Το αν χρησιμοποιήθηκε πράγματι τέτοιο όπλο παραμένει στον χώρο της παράδοσης.</p>
</article>
```
Evidence: https://www.balarm.it/eventi/gli-strumenti-scientifici-sotto-l-occhio-di-archimede-visita-al-liceo-corbino-di-siracusa-91137 : «la famosa statua di Archimede che ricorda la leggenda degli specchi ustori usati per bruciare le navi romane. La scultura, opera di Giuseppe Villa, risale al 1870… Non convinceva il volto vecchio che contrasta con il corpo giovane e atletico.» Focal property computed in sympy (te2A_chk2.py).


## 3 — Four Mathematica surfaces
OLD:
```
alt="▪ Gallery Mathematica"
```
NEW:
```
alt="Πορτοκαλί επιφάνεια με ανοίγματα, σχεδιασμένη με το Mathematica"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
alt="▪ Gallery Mathematica - Εικόνα 2"
```
NEW:
```
alt="Μπλε και μοβ ελικοειδής επιφάνεια με γραμμές πλέγματος"
```
Evidence: Picture opened.

OLD:
```
alt="▪ Gallery Mathematica - Εικόνα 3"
```
NEW:
```
alt="Κιτρινοπράσινη επιφάνεια σαν βεντάλια με γραμμές πλέγματος"
```
Evidence: Picture opened.

OLD:
```
alt="▪ Gallery Mathematica - Εικόνα 4"
```
NEW:
```
alt="Κυματιστή λωρίδα στον χώρο με γραμμές πλέγματος"
```
Evidence: Picture opened.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Τέσσερις επιφάνειες στον χώρο, σχεδιασμένες στον υπολογιστή με το πρόγραμμα <em>Mathematica</em>:</p>
<ol style="text-align: justify;">
<li>Μια πορτοκαλί, ημιδιαφανής επιφάνεια με πολλά ανοίγματα, κομμένη ώστε να μοιάζει με σφαίρα.</li>
<li>Μια μπλε και μοβ επιφάνεια που τυλίγεται σαν έλικας γύρω από έναν άξονα.</li>
<li>Μια κιτρινοπράσινη επιφάνεια που ανοίγει σαν βεντάλια και διπλώνει πάνω στον εαυτό της.</li>
<li>Μια λεπτή κυματιστή λωρίδα με ανοίγματα.</li>
</ol>
<p style="text-align: justify;">Οι μαύρες γραμμές στις τρεις τελευταίες βοηθούν να διαβάσουμε το σχήμα. Σε μια παραμετρική επιφάνεια \((x(u,v),\,y(u,v),\,z(u,v))\) κρατάμε σταθερό το \(u\) και αφήνουμε το \(v\) να μεταβάλλεται, ή αντίστροφα. Κάθε τέτοια επιλογή δίνει μία γραμμή, όπως οι παράλληλοι και οι μεσημβρινοί στη σφαίρα.</p>
<p style="text-align: justify;">Η ανάρτηση δεν δίνει τις εξισώσεις των επιφανειών και δεν εντοπίσαμε την αρχική τους πηγή.</p>
</article>
```
Evidence: Pictures opened and described; no equations or names in the post. Search («Gallery Mathematica» minimal surfaces, Weber, 3DXM) did not find the origin.


## 5 — Imagination by Neave
OLD:
```
alt="▪ Κύματα"
```
NEW:
```
alt="Φωτεινές πράσινες και κίτρινες καμπύλες από το διαδραστικό Imagination του Neave"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```

Κάντε κλικ <a href="http://neave.com/imagination/">εδώ</a> και κινήστε το ποντίκι σας πάνω - κάτω, δεξιά - αριστερά και δημιουργήστε...
```
NEW:
```

```
Evidence: Moved to the end with the https address.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το <b>Imagination</b> είναι μια μικρή διαδραστική σελίδα του προγραμματιστή <b>Neave</b>. Η εικόνα δείχνει τι φτιάχνει: φωτεινές καμπύλες σε πράσινο, κίτρινο και λευκό πάνω σε σκούρο φόντο.</p>
<p style="text-align: justify;">Σε κάθε καρέ η σελίδα σκουραίνει λίγο ό,τι υπάρχει ήδη και σχεδιάζει από πάνω νέες γραμμές. Εκεί όπου οι γραμμές επικαλύπτονται, το φως τους προστίθεται και το χρώμα γίνεται πιο έντονο. Γι’ αυτό τα παλιά ίχνη σβήνουν σταδιακά, ενώ τα νέα λάμπουν.</p>
<p style="text-align: justify;">Δείτε το στο <a href="https://neave.com/imagination/">neave.com/imagination</a>: κινήστε το ποντίκι πάνω-κάτω και δεξιά-αριστερά και δημιουργήστε τα δικά σας κύματα.</p>
</article>
```
Evidence: https://neave.com/imagination/ redirects (HTTP) to codepen.io/neave/full/WNvGNez; codepen answers 403 to scripts (Cloudflare challenge = bot block, not dead), and the pen is indexed by search as «Imagination by @neave»: «each frame paints a translucent black fill to fade the previous frame, then draws the lines with the lighter blend mode».


## 6 — Circles in motion
OLD:
```
alt="intothecontinuum:


Mathematica code:
G[t_, h_, o_, s_, P_] := Graphics[{   {White, Thickness[h], Opacity[o],    Table[     Circle[      {i + t, -1}, s],     {i, -1, .8, .2}],    Table[     Circle[      {i - t, 1}, s],     {i, -.8, 1, .2}],    Table[     Circle[      {-1, j - t}, s],      {j, -.8, 1, .2}],    Table[     Circle[      {1, j + t}, s],     {j, -1, .8, .2}]    }   },  Background -&amp;gt; Black,  ImageSize -&amp;gt; 500,  PlotRange -&amp;gt; P]ListAnimate[ Table[  G[t, .005, 1, 1, 2.1], {t , 0 , .18, .02}]]

"
```
NEW:
```
alt="Σαράντα λευκοί κύκλοι με κέντρα στην περίμετρο τετραγώνου"
```
Evidence: Code out of the alt attribute.

OLD:
```
src="http://24.media.tumblr.com/
```
NEW:
```
src="https://64.media.tumblr.com/
```
Evidence: The old address redirects to 64.media.tumblr.com (HTTP 200, GIF 603365 bytes).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Στην κινούμενη εικόνα υπάρχουν <b>40 ίσοι κύκλοι</b> ακτίνας 1. Τα κέντρα τους βρίσκονται στην περίμετρο ενός τετραγώνου πλευράς 2, δέκα σε κάθε πλευρά, και απέχουν μεταξύ τους 0,2. Όλα μετακινούνται με την ίδια ταχύτητα γύρω από το τετράγωνο, αντίθετα από τους δείκτες του ρολογιού.</p>
<p style="text-align: justify;">Η κίνηση έχει μόνο 10 καρέ, με βήμα 0,02. Στο επόμενο βήμα κάθε κέντρο θα έχει προχωρήσει κατά 0,2 και θα βρεθεί εκεί όπου ήταν το γειτονικό του. Η εικόνα είναι ίδια με την πρώτη, και έτσι η κίνηση φαίνεται να μη σταματά ποτέ.</p>
<p style="text-align: justify;">Ο φωτεινός σταυρός στη μέση έχει απλή εξήγηση. Ένας κύκλος με κέντρο \((a,-1)\) και ακτίνα 1 εφάπτεται στον άξονα \(x\), στο σημείο \((a,0)\). Το ίδιο ισχύει για τους κύκλους της πάνω πλευράς, ενώ όσοι έχουν κέντρο στις πλάγιες πλευρές εφάπτονται στον άξονα \(y\).</p>
<p style="text-align: justify;">Ο κώδικας είναι από το ιστολόγιο <em>intothecontinuum</em>:</p>
<pre style="overflow-x:auto;font-size:14px">G[t_, h_, o_, s_, P_] := Graphics[{
  {White, Thickness[h], Opacity[o],
   Table[Circle[{i + t, -1}, s], {i, -1, .8, .2}],
   Table[Circle[{i - t, 1}, s], {i, -.8, 1, .2}],
   Table[Circle[{-1, j - t}, s], {j, -.8, 1, .2}],
   Table[Circle[{1, j + t}, s], {j, -1, .8, .2}]}},
  Background -&gt; Black, ImageSize -&gt; 500, PlotRange -&gt; P]
ListAnimate[Table[G[t, .005, 1, 1, 2.1], {t, 0, .18, .02}]]</pre>
</article>
```
Evidence: Read from the code of the post: 4 families × 10 = 40 circles; steps t=0,…,0.18 (10 values), spacing 0.2=10·0.02. GIF: 10 frames (PIL), the pattern agrees with the code. Direction: bottom i+t, right j+t, top i−t, left j−t → counterclockwise. The line «Mathematica code» stood as raw text in the alt attribute.


## 7 — Breather pseudospherical surface
OLD:
```
alt="▪Ψευδοσφαίρα"
```
NEW:
```
alt="Επιφάνεια breather με σταθερή αρνητική καμπυλότητα, απεικόνιση του Paul Nylander"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Η επιφάνεια της εικόνας λέγεται <b>breather</b>. Την απεικόνισε ο Paul Nylander το 2006 με τίτλο «Breather Pseudosphere». Δεν είναι η γνωστή ψευδόσφαιρα του Beltrami, που μοιάζει με δύο χωνιά ενωμένα στα στόμιά τους. Έχει όμως την ίδια ιδιότητα: η καμπυλότητα Gauss είναι παντού \(K=-1\), εκτός από τις αιχμές.</p>
<p style="text-align: justify;">Για σύγκριση, μια σφαίρα ακτίνας \(R\) έχει σταθερή θετική καμπυλότητα \(K=\dfrac{1}{R^2}\) και το επίπεδο έχει \(K=0\). Σε επιφάνεια με \(K=-1\) η γεωμετρία είναι τοπικά υπερβολική: ένα μικρό γεωδαισιακό τρίγωνο με γωνίες \(\alpha,\beta,\gamma\) έχει εμβαδόν \(\pi-(\alpha+\beta+\gamma)\), άρα το άθροισμα των γωνιών του είναι μικρότερο από \(180^\circ\).</p>
<p style="text-align: justify;">Οι επιφάνειες αυτού του είδους αντιστοιχούν σε λύσεις της εξίσωσης sine-Gordon. Η συγκεκριμένη προκύπτει από μια λύση που πάλλεται περιοδικά, και από εκεί έρχεται το όνομα (<em>to breathe</em>: αναπνέω).</p>
</article>
```
Evidence: Same picture (compared) at https://www.rudyrucker.com/blog/images2/breathersphere.jpg, signed «Paul Nylander, bugman123.com», caption «Breather Pseudosphere, Copyright (C) 2006 by Paul Nylander»; also https://nylander.wordpress.com/2006/06/21/breather-pseudosphere/ . https://www.math.uci.edu/~vmm/Surface/breather/breather.html : «The Breather surface is the surface of Gaussian curvature -1 that corresponds to the following solution of the Sine-Gordon equation». Curvature recomputed numerically from this parametrization in te2A_chk2.py. Triangle area: Gauss–Bonnet.


## 8 — Line art
OLD:
```
alt="▪ Τέχνη και Μαθηματικά"
```
NEW:
```
alt="Ασπρόμαυρο συμμετρικό σχέδιο από πυκνές ευθείες που σχηματίζουν καμπύλες"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το ασπρόμαυρο σχέδιο αποτελείται από ευθύγραμμα τμήματα. Κι όμως, το μάτι βλέπει καμπύλες: όταν πολλά τμήματα μετακινούνται λίγο λίγο, εφάπτονται σε μια κοινή καμπύλη, την <b>περιβάλλουσά</b> τους. Εκεί οι γραμμές πυκνώνουν και σχηματίζονται οι σκούρες ζώνες.</p>
<p style="text-align: justify;">Στη μέση υπάρχει ένα λευκό κανονικό εξάγωνο με ομόκεντρους κύκλους. Γύρω του απλώνονται έξι «κουρτίνες» από γραμμές, μία πάνω, μία κάτω και δύο σε κάθε πλευρά. Το πλαίσιο είναι ορθογώνιο, γι’ αυτό το σύνολο δεν έχει εξαπλή συμμετρία. Μένει ίδιο σε δύο ανακλάσεις, ως προς τον κατακόρυφο και τον οριζόντιο άξονα, άρα και σε στροφή \(180^\circ\).</p>
<p style="text-align: justify;">Δεν εντοπίσαμε τον δημιουργό του σχεδίου· η εικόνα δεν έχει υπογραφή.</p>
</article>
```
Evidence: Picture opened at full size (895×1028): description and symmetry; mirror correlation computed in te2A_chk2.py. File name «Untitled.png», no signature.


## 9 — Synchronised walking
OLD:
```
alt="▪ Χορός και Μαθηματικά"
```
NEW:
```
alt="Νέοι με μαύρα κοστούμια βαδίζουν συγχρονισμένα σε γυμναστήριο"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
Κάντε κλικ <a href="http://www.youtube.com/watch?feature=player_embedded&amp;v=4p0DsVPkyZg#!">εδώ</a>.
```
NEW:
```

```
Evidence: Link moved to the end, https.

OLD:
```
Δεν είναι ο χορός, δεν είναι μαθηματικά, είναι και τα δύο. Δείτε το, θα σας εντυπωσιάσει η ιαπωνική ακρίβεια.
```
NEW:
```
Δεν είναι χορός, δεν είναι μαθηματικά, είναι και τα δύο.
```
Evidence: Grammar («ο χορός»), hype sentence out.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Στην εικόνα, νέοι με μαύρα κοστούμια βαδίζουν σε σχηματισμούς μέσα σε γυμναστήριο, με ακριβώς ίδιο βήμα. Η πειθαρχημένη αυτή άσκηση λέγεται στην Ιαπωνία <em>shūdan kōdō</em>, «συλλογική δράση». Πολύ γνωστές είναι οι επιδείξεις των φοιτητών του πανεπιστημίου αθλητικών επιστημών Nippon Sport Science University.</p>
<p style="text-align: justify;">Τα μαθηματικά της χορογραφίας είναι απλά και αυστηρά. Όταν μια ομάδα προχωρεί με το ίδιο βήμα και την ίδια κατεύθυνση, κάνει <b>παράλληλη μεταφορά</b>: οι αποστάσεις και οι γωνίες στο εσωτερικό της δεν αλλάζουν. Όταν δύο ομάδες διασταυρώνονται, κάθε γραμμή περνά από τα κενά της άλλης. Αυτό πετυχαίνει μόνο αν τα κενά είναι ίσα και ο συγχρονισμός ακριβής.</p>
<p style="text-align: justify;">Δείτε το <a href="https://www.youtube.com/watch?v=4p0DsVPkyZg">βίντεο στο YouTube</a> (τίτλος: «Amazing Japanese Precision»).</p>
</article>
```
Evidence: YouTube oembed for 4p0DsVPkyZg: HTTP 200, title «Amazing Japanese Precision (posted by Sanitaryum | Clean Humor)». https://www.enca.com/lifestyle/synchronised-steps-japan-walking-art-tradition-marches : «students at Nippon Sport Science University… a practice known as Shudan Kodo, meaning "collective action"». The university in this particular video is not named by its title, so the text does not claim it.


## 10 — Cerchi, Woman and tree
OLD:
```
alt="▪ 1 - Γεωμετρική ζωγραφική (Sergio Cerchi)"
```
NEW:
```
alt="Γυναίκα με γαλάζιο φόρεμα κάτω από κλαδιά με λευκούς καρπούς, έργο του Sergio Cerchi"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Μια γυναίκα με κόκκινα μαλλιά και μακρύ γαλάζιο φόρεμα απλώνει το χέρι σε κλαδιά φορτωμένα με λευκούς, στρογγυλούς καρπούς.</p>
<p style="text-align: justify;">Πάνω από τη σκηνή περνά ένα πλέγμα από λεπτές οριζόντιες και κατακόρυφες γραμμές. Τα ορθογώνια που ορίζουν μοιάζουν με φύλλα που επικαλύπτονται, γιατί δίπλα σε μερικές πλευρές τους πέφτει σκιά. Μέσα σε κάθε ορθογώνιο αλλάζει λίγο ο τόνος, κι έτσι το φόρεμα χωρίζεται σε ζώνες, ενώ η μορφή μένει ενιαία. Το έργο στηρίζεται στην αντίθεση: κύκλοι και καμπύλες στα κλαδιά και στο σώμα, ορθές γωνίες στο φόντο.</p>
<p style="text-align: justify;">Ο Ιταλός ζωγράφος Sergio Cerchi (γενν. 1957) σπούδασε στο Ινστιτούτο Τέχνης της Porta Romana και παρακολούθησε μαθήματα στο ωδείο Cherubini της Φλωρεντίας. Η γκαλερί που τον εκπροσωπεί ονομάζει το ύφος του «quadrant-ism»: δεν σπάει τα αντικείμενα, αλλά την ίδια την επιφάνεια του πίνακα.</p>
</article>
```
Evidence: https://www.galleriagagliardi.com/en/artist-biography/cerchi-sergio : «Sergio Cerchi 1957. He graduated from the Art Institute of Porta Romana and attended the courses of the Cherubini Conservatory (Florence)… Sergio Cerchi works in what could be called quadrant-ism, a unique style whereby the actual pictorial surface-rather than objects depicted-is fractured». Picture opened; title and year of the painting not found, so not given.


## 11 — Cerchi, Jazz trio
OLD:
```
alt="▪ 2 - Γεωμετρική ζωγραφική (Sergio Cerchi)"
```
NEW:
```
alt="Πιανίστας, τρομπονίστας και κοντραμπασίστας μπροστά σε τοίχο με ορθογώνια, έργο του Sergio Cerchi"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Τρεις μουσικοί: ένας πιανίστας καθιστός, ένας τρομπονίστας όρθιος στη μέση και ένας κοντραμπασίστας σκυμμένος πάνω στο όργανό του.</p>
<p style="text-align: justify;">Ο γκρίζος τοίχος πίσω τους είναι χωρισμένος σε ορθογώνια με σκιασμένες άκρες, σαν πλάκες σε διαφορετικό βάθος. Πάνω σε αυτό το πλαίσιο ξεχωρίζουν οι διαγώνιοι: τα χέρια του τρομπονίστα, ο λαιμός του κοντραμπάσου και η πλάτη του πιανίστα. Το μακρύ οριζόντιο τρομπόνι δένει την ομάδα στο πάνω μέρος, ενώ το πιάνο κάνει το ίδιο στο μέσο του πίνακα.</p>
<p style="text-align: justify;">Το θέμα δεν είναι τυχαίο για τον ζωγράφο. Ο Sergio Cerchi (γενν. 1957) σπούδασε στο Ινστιτούτο Τέχνης της Porta Romana, παρακολούθησε μαθήματα στο ωδείο Cherubini της Φλωρεντίας και έπαιξε σε διάφορα μουσικά σχήματα.</p>
</article>
```
Evidence: https://www.galleriagagliardi.com/en/artist-biography/cerchi-sergio : «Sergio Cerchi 1957. He graduated from the Art Institute of Porta Romana and attended the courses of the Cherubini Conservatory (Florence)… Sergio Cerchi works in what could be called quadrant-ism, a unique style whereby the actual pictorial surface-rather than objects depicted-is fractured». Picture opened; title and year of the painting not found, so not given.


## 12 — Cerchi, Harpist
OLD:
```
alt="▪ 3 - Γεωμετρική ζωγραφική (Sergio Cerchi)"
```
NEW:
```
alt="Γυναίκα με ασημένιο φόρεμα παίζει άρπα δίπλα σε ιωνικό κιονόκρανο, έργο του Sergio Cerchi"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Μια γυναίκα με ασημένιο φόρεμα παίζει άρπα. Πίσω της διακρίνεται ένα <b>ιωνικό κιονόκρανο</b> με τις δύο χαρακτηριστικές σπείρες του.</p>
<p style="text-align: justify;">Η άρπα έχει τη δική της γεωμετρία: οι χορδές είναι σχεδόν παράλληλες και μικραίνουν προς τη μία πλευρά. Για χορδές με ίδιο υλικό, πάχος και τάση, η συχνότητα είναι αντιστρόφως ανάλογη του μήκους· χορδή με το μισό μήκος δίνει διπλάσια συχνότητα, δηλαδή μία οκτάβα ψηλότερα. Στις πραγματικές άρπες αλλάζουν και το πάχος και η τάση, ώστε οι χαμηλές χορδές να μη γίνονται υπερβολικά μακριές.</p>
<p style="text-align: justify;">Τα ορθογώνια του φόντου προχωρούν και πάνω στη μορφή: κόβουν το φόρεμα και τα μαλλιά σε περιοχές με διαφορετικό τόνο. Ο ζωγράφος, ο Ιταλός Sergio Cerchi (γενν. 1957), έχει σπουδάσει και μουσική, στο ωδείο Cherubini της Φλωρεντίας.</p>
</article>
```
Evidence: https://www.galleriagagliardi.com/en/artist-biography/cerchi-sergio : «Sergio Cerchi 1957. He graduated from the Art Institute of Porta Romana and attended the courses of the Cherubini Conservatory (Florence)… Sergio Cerchi works in what could be called quadrant-ism, a unique style whereby the actual pictorial surface-rather than objects depicted-is fractured». Picture opened; title and year of the painting not found, so not given.


## 13 — Cerchi, Four fruits
OLD:
```
alt="▪ 4 - Γεωμετρική ζωγραφική (Sergio Cerchi)"
```
NEW:
```
alt="Τέσσερα πορτοκαλοκίτρινα φρούτα στη σειρά που τα κόβουν κατακόρυφες λωρίδες, έργο του Sergio Cerchi"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Τέσσερα μεγάλα πορτοκαλοκίτρινα φρούτα, που μοιάζουν με βερίκοκα, στέκονται στη σειρά πάνω σε έναν ανοιχτόχρωμο τοίχο.</p>
<p style="text-align: justify;">Τα φρούτα είναι σχεδόν σφαιρικά και οι σκιές τούς δίνουν όγκο. Κι όμως, στενές κατακόρυφες λωρίδες περνούν μπροστά από τα τρία και κόβουν το σχήμα τους, σαν να ανήκουν σε ένα άλλο, επίπεδο φύλλο. Μόνο το τρίτο μένει ακέραιο. Ο θεατής βλέπει ταυτόχρονα τρισδιάστατα αντικείμενα και επίπεδα ορθογώνια: αυτή η σύγκρουση είναι το γεωμετρικό παιχνίδι του πίνακα.</p>
<p style="text-align: justify;">Ο Ιταλός ζωγράφος Sergio Cerchi (γενν. 1957) σπούδασε στο Ινστιτούτο Τέχνης της Porta Romana και παρακολούθησε μαθήματα στο ωδείο Cherubini της Φλωρεντίας.</p>
</article>
```
Evidence: https://www.galleriagagliardi.com/en/artist-biography/cerchi-sergio : «Sergio Cerchi 1957. He graduated from the Art Institute of Porta Romana and attended the courses of the Cherubini Conservatory (Florence)… Sergio Cerchi works in what could be called quadrant-ism, a unique style whereby the actual pictorial surface-rather than objects depicted-is fractured». Picture opened; title and year of the painting not found, so not given.


## 14 — Cerchi, Tree with white fruits
OLD:
```
alt="▪ 5 - Γεωμετρική ζωγραφική (Sergio Cerchi)"
```
NEW:
```
alt="Δέντρο με λευκούς καρπούς μπροστά σε φόντο από γκρίζα και κόκκινα ορθογώνια, έργο του Sergio Cerchi"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
src="http://www.galleriagagliardi.com/
```
NEW:
```
src="https://www.galleriagagliardi.com/
```
Evidence: https works (HTTP 200, 119449 bytes).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ένα δέντρο γεμάτο λευκούς, στρογγυλούς καρπούς γέρνει πάνω από έναν ανοιχτόχρωμο τοίχο. Στον τοίχο ακουμπούν τρεις μεγαλύτεροι καρποί, ένας μόνος και δύο που σχεδόν αγγίζονται.</p>
<p style="text-align: justify;">Τα κλαδιά χωρίζονται ξανά και ξανά σε λεπτότερα. Αν κάθε κλαδί χωριζόταν σε δύο, ύστερα από \(n\) διακλαδώσεις θα είχαμε \(2^n\) άκρες: με \(n=8\) είναι ήδη 256. Ένα πραγματικό δέντρο δεν ακολουθεί τόσο αυστηρό κανόνα, αλλά ο υπολογισμός εξηγεί γιατί λίγες διακλαδώσεις αρκούν για τόσο πυκνή κόμη.</p>
<p style="text-align: justify;">Πίσω από τα ακανόνιστα κλαδιά, το φόντο είναι χωρισμένο σε ορθογώνια με γκρίζους και κόκκινους τόνους, όπως συμβαίνει συχνά στο έργο του Ιταλού ζωγράφου Sergio Cerchi (γενν. 1957).</p>
</article>
```
Evidence: https://www.galleriagagliardi.com/en/artist-biography/cerchi-sergio : «Sergio Cerchi 1957. He graduated from the Art Institute of Porta Romana and attended the courses of the Cherubini Conservatory (Florence)… Sergio Cerchi works in what could be called quadrant-ism, a unique style whereby the actual pictorial surface-rather than objects depicted-is fractured». Picture opened; title and year of the painting not found, so not given.


## 15 — Cerchi, Light bulbs
OLD:
```
alt="▪ 7 - Γεωμετρική ζωγραφική (Sergio Cerchi)"
```
NEW:
```
alt="Διάφανοι λαμπτήρες που κρέμονται μπροστά σε σκούρα ορθογώνια, έργο του Sergio Cerchi"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Διάφανοι λαμπτήρες πυρακτώσεως κρέμονται μπροστά σε σκούρα ορθογώνια επίπεδα. Δύο φαίνονται ολόκληροι και τρεις κόβονται από το πλαίσιο.</p>
<p style="text-align: justify;">Το γυάλινο περίβλημα του λαμπτήρα είναι <b>επιφάνεια εκ περιστροφής</b>: παράγεται όταν μια καμπύλη \(r=r(z)\) περιστραφεί γύρω από τον κατακόρυφο άξονα. Ο όγκος που περικλείει είναι \(V=\pi\int_a^b r(z)^2\,dz\).</p>
<p style="text-align: justify;">Οι κορδέλες και οι πλευρές των ορθογωνίων είναι κατακόρυφες και οριζόντιες, άρα οι μόνες μεγάλες καμπύλες του πίνακα είναι τα γυαλιά. Πίσω από τον δεξιό λαμπτήρα περνά μια κόκκινη κορδέλα, που μέσα από το γυαλί φαίνεται θαμπή και λυγισμένη. Το έργο είναι του Ιταλού ζωγράφου Sergio Cerchi (γενν. 1957).</p>
</article>
```
Evidence: https://www.galleriagagliardi.com/en/artist-biography/cerchi-sergio : «Sergio Cerchi 1957. He graduated from the Art Institute of Porta Romana and attended the courses of the Cherubini Conservatory (Florence)… Sergio Cerchi works in what could be called quadrant-ism, a unique style whereby the actual pictorial surface-rather than objects depicted-is fractured». Picture opened; title and year of the painting not found, so not given.


## 18 — Incircle and three excircles
OLD:
```
alt="▪ 1 - Geometric Art"
```
NEW:
```
alt="Πίνακας με τρεις ευθείες, τον εγγεγραμμένο και τους τρεις παρεγγεγραμμένους κύκλους του τριγώνου τους"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Κάτω από τις πιτσιλιές χρώματος κρύβεται ένα γνωστό θέμα της Ευκλείδειας γεωμετρίας. Τρεις ευθείες που διασχίζουν τον πίνακα ορίζουν στο κέντρο ένα μικρό <b>τρίγωνο</b>. Οι τέσσερις κύκλοι εφάπτονται και στις τρεις ευθείες:</p>
<ul style="text-align: justify;">
<li>ο μικρός μαύρος είναι ο <b>εγγεγραμμένος</b> κύκλος του τριγώνου,</li>
<li>ο κίτρινος, ο γαλάζιος και ο μεγάλος κόκκινος είναι οι τρεις <b>παρεγγεγραμμένοι</b>. Καθένας εφάπτεται σε μία πλευρά και στις προεκτάσεις των άλλων δύο.</li>
</ul>
<p style="text-align: justify;">Άλλος κύκλος που να εφάπτεται και στις τρεις ευθείες δεν υπάρχει. Αν \(r\) είναι η ακτίνα του εγγεγραμμένου και \(r_a,r_b,r_c\) οι ακτίνες των παρεγγεγραμμένων, ισχύει</p>
<div style="text-align: center;">\(\dfrac1r=\dfrac1{r_a}+\dfrac1{r_b}+\dfrac1{r_c}\)</div>
<p style="text-align: justify;">Παράδειγμα: στο ορθογώνιο τρίγωνο με πλευρές 3, 4, 5 οι ακτίνες είναι \(r=1\) και \(2,\,3,\,6\). Πράγματι, \(\dfrac12+\dfrac13+\dfrac16=1\).</p>
<p style="text-align: justify;">Δεν εντοπίσαμε τον δημιουργό του πίνακα· δεν φαίνεται υπογραφή.</p>
</article>
```
Evidence: Measured in the picture (te2A_chk.py): the three lines give a triangle with r=21.1, excircles 74.7 (centre 170,264), 39.3 (321,300), 117.7 (229,457); the painted circles: black r≈22 at (262,317), yellow r≈70 at (177,268), blue r≈37 at (319,301), red r≈113 at (233,451). Identity computed: 0.0473298=0.0473298. For 3-4-5: area 6, s=6, r=1, exradii 6/3, 6/2, 6/1.


## 19 — Andrew Reach, Three Comma One
OLD:
```
alt="3,1"
```
NEW:
```
alt="Three Comma One του Andrew Reach: τέσσερα τετράγωνα γύρω από το σημείο (3,1)"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
src="http://www.andrewreach.com/
```
NEW:
```
src="https://www.andrewreach.com/
```
Evidence: https works (HTTP 200).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το έργο λέγεται <b>Three Comma One</b> (2012) και είναι ψηφιακή εκτύπωση σε καμβά του Andrew Reach, 54 × 54 ίντσες (περίπου 137 × 137 cm). Ο τίτλος είναι ένα σημείο: το \((3,1)\), κέντρο όλης της σύνθεσης. Οι άξονες \(x\) και \(y\) φαίνονται καθαρά, με \(-2\le x\le 8\) και \(-4\le y\le 6\).</p>
<p style="text-align: justify;">Τα τέσσερα χρωματιστά τετράγωνα έχουν κέντρα \((0,0)\), \((2,4)\), \((6,2)\) και \((4,-2)\). Όλα απέχουν από το \((3,1)\) το ίδιο: \(\sqrt{3^2+1^2}=\sqrt{10}\). Με στροφή \(90^\circ\) γύρω από το \((3,1)\) το καθένα πηγαίνει στη θέση του επόμενου.</p>
<p style="text-align: justify;">Κάθε χρωματιστό τετράγωνο έχει διαγώνιο 4, άρα πλευρά \(2\sqrt2\) και εμβαδόν 8. Τα τέσσερα μαζί καλύπτουν 32 από τις 100 τετραγωνικές μονάδες του σχεδίου. Τα διακεκομμένα τετράγωνα έχουν πλευρά 2 και κέντρα \((5,5)\), \((-1,3)\), \((1,-3)\), \((7,-1)\), σε απόσταση \(\sqrt{20}\) από το ίδιο σημείο.</p>
<p style="text-align: justify;">Ο Andrew Reach ήταν αρχιτέκτονας για 21 χρόνια. Μια πάθηση της σπονδυλικής στήλης τον ανάγκασε το 2005 να αφήσει το επάγγελμα και στράφηκε στην ψηφιακή γεωμετρική τέχνη.</p>
</article>
```
Evidence: https://andrewreach.com/three-comma-one/ (WordPress API): «Three Comma One – 2012 Epson GS Ultrachrome Print on Canvas, 54 x 54 inches, Edition of 3», picture uploads/2013/02/31.jpg. Coordinates read in the picture; distances √10 and √20 and the quarter turn computed in te2A_chk2.py. Artist: https://www.heightsarts.org/oxy_staff/andrew-reach/ : «For 21 years he was an architect… in 2005, the progression of a spine disease resulted in him being unable to continue… using Photoshop to create two-dimensional geometric art».


## 20 — Andrew Reach, Breathing In Color
OLD:
```
alt="Breathing In Color"
```
NEW:
```
alt="Breathing In Color του Andrew Reach: πολύχρωμοι ίσοι δίσκοι σε δύο στρώματα"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
src="http://www.andrewreach.com/
```
NEW:
```
src="https://www.andrewreach.com/
```
Evidence: https works (HTTP 200).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το <b>Breathing In Color</b> (2012) είναι ψηφιακή εκτύπωση σε καμβά του Andrew Reach, 54 × 54 ίντσες (περίπου 137 × 137 cm). Ο τίτλος είναι γραμμένος και μέσα στο έργο, με μικρές λευκές κουκκίδες.</p>
<p style="text-align: justify;">Ίσοι δίσκοι γεμίζουν όλο τον πίνακα. Κάτω από καθέναν φαίνεται ένας δεύτερος, μετατοπισμένος προς άλλη κατεύθυνση, σαν σκιά ή σαν αντίλαλος του πρώτου. Κανένας από τους πάνω δίσκους δεν αγγίζει άλλον και η διάταξη δεν ακολουθεί πλέγμα.</p>
<p style="text-align: justify;">Αν οι δίσκοι ήταν τοποθετημένοι όσο πιο πυκνά γίνεται, σε εξαγωνική διάταξη, θα κάλυπταν το \(\dfrac{\pi}{2\sqrt3}\approx 90{,}7\%\) του επιπέδου. Εδώ τα κενά είναι φανερά μεγαλύτερα και από αυτά φαίνεται το δεύτερο στρώμα.</p>
<p style="text-align: justify;">Ο Andrew Reach ήταν αρχιτέκτονας για 21 χρόνια. Μια πάθηση της σπονδυλικής στήλης τον ανάγκασε το 2005 να αφήσει το επάγγελμα και στράφηκε στην ψηφιακή γεωμετρική τέχνη.</p>
</article>
```
Evidence: https://andrewreach.com/breathing-in-color-2/ : «Breathing In Color, 2012 Epson GS Ultrachrome Print on Canvas, 54 x 54 inches». π/(2√3)=0.9068997. Artist: https://www.heightsarts.org/oxy_staff/andrew-reach/ : «For 21 years he was an architect… in 2005, the progression of a spine disease resulted in him being unable to continue… using Photoshop to create two-dimensional geometric art».


## 21 — Andrew Reach, Middle of the Night
OLD:
```
alt="▪ 4 - Geometric Art"
```
NEW:
```
alt="Έργο του Andrew Reach: λουλούδια από δίσκους σε εξαγωνική διάταξη"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
src="http://www.andrewreach.com/
```
NEW:
```
src="https://www.andrewreach.com/
```
Evidence: https works (HTTP 200).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το <b>Middle of the Night in a Digital Dream</b> (2012) είναι ψηφιακή εκτύπωση σε καμβά του Andrew Reach, 54 × 54 ίντσες (περίπου 137 × 137 cm).</p>
<p style="text-align: justify;">Το μοτίβο είναι ένα «λουλούδι»: ένας κεντρικός δίσκος και γύρω του έξι μικρότεροι, στις κορυφές κανονικού εξαγώνου. Τα λουλούδια απλώνονται σε <b>εξαγωνική διάταξη</b>, οπότε κάθε μικρός δίσκος ανήκει και σε γειτονικά λουλούδια. Η γεωμετρία μένει σχεδόν ίδια· αλλάζουν τα χρώματα, οι ρίγες και η διαφάνεια, και έτσι κανένα λουλούδι δεν μοιάζει ακριβώς με άλλο.</p>
<p style="text-align: justify;">Γιατί έξι; Τα κέντρα γειτονικών δίσκων σχηματίζουν ισόπλευρα τρίγωνα. Κάθε γωνία τους είναι \(60^\circ\) και \(6\cdot60^\circ=360^\circ\), άρα γύρω από κάθε κέντρο χωρούν ακριβώς έξι.</p>
<p style="text-align: justify;">Ο Andrew Reach ήταν αρχιτέκτονας για 21 χρόνια. Μια πάθηση της σπονδυλικής στήλης τον ανάγκασε το 2005 να αφήσει το επάγγελμα και στράφηκε στην ψηφιακή γεωμετρική τέχνη.</p>
</article>
```
Evidence: https://andrewreach.com/middle-of-night-in-a-digital-dream/ : «Middle of the Night in a Digital Dream, 2012 Epson GS Ultrachrome Print on Canvas, 54 x 54 inches, Edition of 3». Picture opened. Artist: https://www.heightsarts.org/oxy_staff/andrew-reach/ : «For 21 years he was an architect… in 2005, the progression of a spine disease resulted in him being unable to continue… using Photoshop to create two-dimensional geometric art».


## 22 — Rotating square from stripes
OLD:
```
alt="Borders of Brilliance"
```
NEW:
```
alt="Τετράγωνο που σχηματίζεται μόνο από την αλλαγή διεύθυνσης ασπρόμαυρων ριγών"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
Αυτό το έργο τέχνης δείχνει πώς ο ανθρώπινος εγκέφαλος επεξεργάζεται τα όρια σχημάτων (όπως διαμάντια, κύκλοι, τετράγωνα, τρίγωνα κ.λπ.) που ορίζονται από αντιθετικά μοτίβα γραμμών σε πολλαπλά οπτικά στρώματα του φλοιού.<br />
```
NEW:
```

```
Evidence: Unsourced and does not agree with the animation (only a square is shown).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Στην κινούμενη εικόνα υπάρχουν μόνο ασπρόμαυρες ρίγες. Κι όμως βλέπουμε καθαρά ένα <b>τετράγωνο που περιστρέφεται</b>. Το περίγραμμά του δεν είναι σχεδιασμένο: εμφανίζεται εκεί όπου οι ρίγες αλλάζουν ξαφνικά διεύθυνση.</p>
<p style="text-align: justify;">Μέσα στο τετράγωνο οι ρίγες είναι παράλληλες προς τη μία διαγώνιό του. Έξω είναι κάθετες σε αυτές. Κάθε πλευρά του τετραγώνου σχηματίζει γωνία \(45^\circ\) και με τις δύο οικογένειες, γι’ αυτό οι ρίγες συναντιούνται ακριβώς πάνω της. Οι ρίγες γυρίζουν μαζί με το τετράγωνο και οι γωνίες μένουν σταθερές.</p>
<p style="text-align: justify;">Το μάτι μας, λοιπόν, δεν χρειάζεται γραμμή ή διαφορά χρώματος για να δει ένα σχήμα· αρκεί μια αλλαγή στον προσανατολισμό του μοτίβου.</p>
</article>
```
Evidence: GIF: 200 frames, 29 of them inspected: only a rotating square; no circles or triangles as the old text said. Interior stripes parallel to one diagonal, exterior perpendicular. The old sentence about layers of the cortex has no source (search «Borders of Brilliance» NIH/NEI: nothing).


## 23 — Magritte, Les Promenades d’Euclide
OLD:
```
alt="Οι Ευκλείδειοι Περίπατοι του Μαγκρίτ (1955)"
```
NEW:
```
alt="Magritte, Οι περίπατοι του Ευκλείδη: καβαλέτο μπροστά σε παράθυρο, κωνικός πύργος και δρόμος"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
στους Ευκλείδειους Περίπατους του, μια
```
NEW:
```
στους <em>Ευκλείδειους Περιπάτους</em> του μια
```
Evidence: Accent and comma.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ο πίνακας <em>Les Promenades d’Euclide</em> (1955) είναι λάδι σε καμβά, 162,9 × 129,9 cm, και ανήκει στο Minneapolis Institute of Art. Μπροστά σε ένα παράθυρο στέκεται ένα καβαλέτο με καμβά. Ο καμβάς μοιάζει να δείχνει ακριβώς το κομμάτι της πόλης που κρύβει.</p>
<p style="text-align: justify;">Ο κωνικός πύργος και ο δρόμος έχουν σχεδόν το ίδιο περίγραμμα, δύο γραμμές που συγκλίνουν προς τα πάνω. Στον πύργο συναντιούνται πραγματικά, στην κορυφή του κώνου. Στον δρόμο οι δύο άκρες είναι παράλληλες στην πραγματικότητα και συναντιούνται μόνο στην εικόνα, στο <b>σημείο φυγής</b>.</p>
<p style="text-align: justify;">Ο υπολογισμός είναι απλός. Αν το μάτι απέχει \(d\) από τον καμβά, ένας δρόμος πλάτους \(w\) σε βάθος \(z\) ζωγραφίζεται με πλάτος \(\dfrac{dw}{z}\). Σε διπλάσιο βάθος το πλάτος γίνεται μισό και τείνει στο 0 όσο το \(z\) μεγαλώνει.</p>
</article>
```
Evidence: https://search.artsmia.org/id/1670 : «The Promenades of Euclid… Oil on canvas… 64 1/8 x 51 1/8 in. (162.88 x 129.86 cm) (canvas)… dated 1955… LES PROMENADES D'EUCLIDE 1955… René Magritte Belgian, 1898–1967… the canvas in front of the window seems to exactly replicate the section of city it blocks from view». Width dw/z: similar triangles.


## 24 — Ferdinand Bol, Portrait of a mathematician
OLD:
```
alt="Τριγωνομετρικό μάθημα"
```
NEW:
```
alt="Πορτρέτο μαθηματικού του Ferdinand Bol, με τριγωνομετρικό σχήμα στον τοίχο"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
Δάσκαλος σχεδιάζει ένα γεωμετρικό σχήμα (1658).&nbsp;
```
NEW:
```
Μαθηματικός δείχνει ένα γεωμετρικό σχήμα (1658).
```
Evidence: He holds a ruler or stick and points at the figure.

OLD:
```
Αυτός είναι ένας από τους πίνακες που μπορείτε να δείτε στο Μουσείο του Λούβρου!&nbsp;
```
NEW:
```

```
Evidence: Commons category «Paintings … in the Louvre - not on display»: the promise «μπορείτε να δείτε» is not safe.

OLD:
```
Ο Ολλανδός Ferdinand Bol ζωγράφισε έναν δάσκαλο μαθηματικών εξηγώντας ένα μάθημα για την Τριγωνομετρία με τη βοήθεια του διάσημου τριγωνομετρικού κύκλου και της γεωμετρικής τους αναπαράστασης.
```
NEW:
```
Ο Ολλανδός ζωγράφος Ferdinand Bol απεικόνισε έναν μαθηματικό που εξηγεί, με τη βοήθεια ενός κύκλου, τους τριγωνομετρικούς αριθμούς μιας γωνίας.
```
Evidence: Syntax («εξηγώντας» refers to the painter).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ο πίνακας είναι γνωστός ως <b>«Πορτρέτο μαθηματικού»</b>: λάδι σε καμβά, 77 × 63 cm, στη συλλογή του Λούβρου. Ο Ferdinand Bol ήταν μαθητής του Rembrandt.</p>
<p style="text-align: justify;">Το σχήμα δεξιά, μόλις μερικές λεπτές λευκές γραμμές, είναι μάθημα τριγωνομετρίας. Σε ημικύκλιο με κέντρο \(B\) και ακτίνα 1 έχει σχεδιαστεί η ακτίνα \(BA\), που σχηματίζει γωνία \(\theta\) με τη διάμετρο. Τότε:</p>
<ul style="text-align: justify;">
<li>το κάθετο τμήμα \(AC\) είναι το \(\eta\mu\theta\),</li>
<li>το \(BC\) είναι το \(\sigma\upsilon\nu\theta\),</li>
<li>το τμήμα της εφαπτομένης του κύκλου στο άκρο \(d\) της διαμέτρου, ως την προέκταση της \(BA\), είναι η \(\varepsilon\varphi\theta\).</li>
</ul>
<p style="text-align: justify;">Από τα όμοια τρίγωνα προκύπτει αμέσως \(\varepsilon\varphi\theta=\dfrac{\eta\mu\theta}{\sigma\upsilon\nu\theta}\). Εξηγείται έτσι και το όνομα «εφαπτομένη». Στον πίνακα η γωνία είναι περίπου \(68^\circ\).</p>
</article>
```
Evidence: https://commons.wikimedia.org/wiki/File:Ferdinand_Bol_-_Portret_van_een_mathematicus.jpg : «Portrait of a mathematician | 1658 | Oil on canvas | 77 × 63 | Louvre», category «not on display». https://en.wikipedia.org/wiki/Ferdinand_Bol : «24 June 1616 - 24 August 1680», «apprentice of Rembrandt». Diagram enlarged and read: g, B, C, d on the diameter, A on the arc; angle from the coordinates 67.5° (tangent) and 68.0° (point A).


## 25 — Hinged decagons and stars
OLD:
```
alt="Πολύγωνα και αστέρια"
```
NEW:
```
alt="Πέντε δεκάγωνα και έξι πεντάκτινα αστέρια ενωμένα με αρθρώσεις"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
<div class="separator" style="clear: both; text-align: left;">Kάντε κλικ στην εικόνα.</div>
```
NEW:
```

```
Evidence: Latin K in «Kάντε»; text was inside a separator. Moved into the new text.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Κάντε κλικ στην εικόνα για να δείτε την κίνηση (βίντεο 10 δευτερολέπτων, χωρίς λόγια).</p>
<p style="text-align: justify;">Στο σχέδιο υπάρχουν <b>5 κανονικά δεκάγωνα</b> και <b>6 πεντάκτινα αστέρια</b>, ένα στο κέντρο και πέντε γύρω του. Οι μαύρες κουκκίδες είναι 15 αρθρώσεις, τρεις σε κάθε δεκάγωνο: εκεί ενώνονται τα σχήματα και μπορούν να στρίβουν.</p>
<p style="text-align: justify;">Στην αρχή όλα είναι κλειστά, το ένα δίπλα στο άλλο. Ύστερα τα αστέρια στρίβουν ως προς τα δεκάγωνα, ανοίγουν κενά και το σχέδιο μεγαλώνει. Στη συνέχεια κλείνει ξανά, στραμμένο. Τα σχήματα δεν αλλάζουν μέγεθος· αλλάζουν μόνο οι γωνίες στις αρθρώσεις.</p>
<p style="text-align: justify;">Το ταίριασμα οφείλεται στις γωνίες. Η γωνία του κανονικού δεκαγώνου είναι \(\dfrac{8\cdot180^\circ}{10}=144^\circ\) και η γωνία στη μύτη του πεντάκτινου αστεριού \(36^\circ\). Μαζί δίνουν \(180^\circ\), γι’ αυτό στην κλειστή θέση οι πλευρές τους πέφτουν στην ίδια ευθεία.</p>
</article>
```
Evidence: Video HTTP 200, 302 frames at 30 fps = 10.07 s; 12 frames inspected. Counts by script: 5 blue polygons, each with 10 vertices; 15 dots; 6 stars. 144+36=180.


## 26 — Bouquet of curves
OLD:
```
alt="Μία μαθηματική ανθοδέσμη"
```
NEW:
```
alt="Ανθοδέσμη από γραφικές παραστάσεις, ελλείψεις και σύμβολα του απείρου"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Μια ανθοδέσμη φτιαγμένη από μαθηματικά σχήματα. Τα «άνθη» είναι γραφικές παραστάσεις πάνω σε άξονες:</p>
<ul style="text-align: justify;">
<li>επάνω αριστερά, ένα λουλούδι με <b>10 πέταλα</b>, από καμπύλες διαφορετικού μεγέθους η μία μέσα στην άλλη,</li>
<li>επάνω δεξιά, ένα <b>αστέρι με 8 ακτίνες</b>,</li>
<li>κάτω δεξιά, ένας ρόδακας από πολλούς ίσους κύκλους που περνούν γύρω από το ίδιο κέντρο.</li>
</ul>
<p style="text-align: justify;">Στη μέση υπάρχει μια έλλειψη χωρισμένη σε χρωματιστά ορθογώνια, τρία μικρά άνθη από ελλείψεις και δύο σύμβολα του απείρου, ∞, για φιόγκους.</p>
<p style="text-align: justify;">Ένα λουλούδι με πέταλα γράφεται εύκολα σε πολικές συντεταγμένες. Η καμπύλη \(r=5+4\,\sigma\upsilon\nu(10\theta)\), για παράδειγμα, έχει 10 πέταλα: το \(r\) παίρνει τη μέγιστη τιμή 9 δέκα φορές σε κάθε στροφή, στις γωνίες \(0^\circ,36^\circ,72^\circ,\dots\) Οι ακριβείς εξισώσεις της εικόνας δεν δίνονται.</p>
<p style="text-align: justify;">Το λογότυπο κάτω δεξιά γράφει «Minor». Δεν βρήκαμε άλλα στοιχεία για τον δημιουργό.</p>
</article>
```
Evidence: Picture enlarged and counted: 10 petals, 8 rays. Maximum of 5+4cos(10θ)=9 at θ=36k° (10 values). Blog search for «Minor»: no other post with this logo.


## 27 — Rhombus flower
OLD:
```
alt="Λουλούδι από ρόμβους"
```
NEW:
```
alt="Λουλούδι από δακτυλίους ρόμβων με εννεαπλή συμμετρία"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Όλα τα κομμάτια του λουλουδιού είναι <b>ρόμβοι με ίσες πλευρές</b>. Στο κέντρο ενώνονται 9 μπεζ ρόμβοι με γωνία \(40^\circ\), αφού \(9\cdot40^\circ=360^\circ\). Κάθε επόμενος δακτύλιος έχει μεγαλύτερη γωνία:</p>
<ul style="text-align: justify;">
<li>9 μπεζ ρόμβοι: \(40^\circ\)</li>
<li>9 μπλε ρόμβοι: \(80^\circ\)</li>
<li>9 γαλάζιοι ρόμβοι: \(120^\circ\)</li>
</ul>
<p style="text-align: justify;">Ακολουθούν 18 ρόμβοι, κίτρινοι και πράσινοι εναλλάξ, που μοιάζουν με τετράγωνα αλλά έχουν γωνίες \(80^\circ\) και \(100^\circ\). Γύρω γύρω ανοίγουν 9 μικρότερα λουλούδια με 8 ρόμβους των \(40^\circ\) το καθένα. Χωράει και ένατος, αλλά η θέση του έμεινε κενή.</p>
<p style="text-align: justify;">Οι γωνίες κλείνουν τέλεια γύρω από κάθε σημείο. Στην κορυφή ενός γαλάζιου ρόμβου, για παράδειγμα, συναντιούνται ο ίδιος, δύο ρόμβοι του επόμενου δακτυλίου και ένα κόκκινο πέταλο:</p>
<div style="text-align: center;">\(120^\circ+100^\circ+100^\circ+40^\circ=360^\circ\)</div>
</article>
```
Evidence: Picture enlarged and counted (9, 9, 9, 18, 9 flowers of 8). Angles: ring k of a 9-fold rhombus star has 40k°; at the inner vertex 60+60+80+80+80=360, at the outer vertex 120+100+100+40=360 (computed).


## 28 — Curve stitching
OLD:
```
alt="Ζωγραφίζοντας με ευθείες!"
```
NEW:
```
alt="Αστέρι από ευθύγραμμα τμήματα που σχηματίζουν τόξα παραβολής"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
Σχεδιάστε μια ευθεία γραμμή και από μία άκρη της προς το κέντρο, μετακινούμενοι κατά $1$ βήμα, σχεδιάστε άλλη μια ευθεία γραμμή, και άλλη μία, συνεχίστε έτσι.&nbsp;
```
NEW:
```

```
Evidence: The instruction was not executable, and text stood inside a separator; exact version in the new text.

OLD:
```
Οι ευθείες που σχεδιάζετε σχηματίζουν αυτή την πολύ όμορφη εικόνα!&nbsp;
```
NEW:
```

```
Evidence: Same, text inside a separator.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Το σχέδιο είναι χριστουγεννιάτικη κάρτα των μαθηματικών της Οξφόρδης. Στο τέλος της κίνησης γράφει ότι την κάρτα σχεδίασε η <b>Vicky Neale</b> και την κίνηση έκανε ο <b>James Munro</b>.</p>
<p style="text-align: justify;">Για να το φτιάξετε, σχεδιάστε δύο κάθετες ευθείες και χωρίστε κάθε ημιευθεία σε 8 ίσα μέρη, με αρίθμηση από το κέντρο προς τα έξω. Ενώστε το 1 της μιας με το 7 της άλλης, το 2 με το 6, το 3 με το 5 και ούτω καθεξής: το άθροισμα είναι πάντα 8. Κάθε τεταρτημόριο χρειάζεται 7 πλάγιες γραμμές, δηλαδή \(4\cdot7=28\) συνολικά.</p>
<p style="text-align: justify;">Όλες οι γραμμές είναι ίσιες, αλλά εφάπτονται σε τόξα <b>παραβολής</b>. Αν τα άκρα των αξόνων είναι σε απόσταση \(a\) και \(b\) από το κέντρο, το τόξο έχει εξίσωση</p>
<div style="text-align: center;">\(\sqrt{\dfrac{x}{a}}+\sqrt{\dfrac{y}{b}}=1\)</div>
</article>
```
Evidence: GIF: 449 frames; last frames read «Card design by Vicky Neale / Animation by James Munro», first «Merry Christmas from Oxford Mathematics». Divisions measured: arms 267, 334, 468 px, steps 33.4, 41.5, 58.5 → 8 parts. Envelope by sympy: at x=a t², y=b(1−t)² both F and ∂F/∂t vanish for F = x/(ta)+y/((1−t)b)−1; hence √(x/a)+√(y/b)=1, a parabola. https://aperiodical.com/2018/12/aperiodvent-day-7-parabolic-sewing/ : «Oxford’s Vicky Neale has explained how the process can be used to create a parabola».


## 29 — Rings of rotated squares
OLD:
```
alt="Τέχνη και Μαθηματικά: Τριγωνική σύνθεση"
```
NEW:
```
alt="Τρεις ομόκεντροι δακτύλιοι από 16 χρωματιστά ορθογώνια τρίγωνα, ακουαρέλα"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Τρεις δακτύλιοι από τρίγωνα σε χρώματα του ουράνιου τόξου, ζωγραφισμένοι στο χέρι. Κάθε δακτύλιος έχει <b>16 ορθογώνια τρίγωνα</b>. Τα οκτώ χρώματα επαναλαμβάνονται δύο φορές, ώστε απέναντι τρίγωνα να έχουν το ίδιο χρώμα.</p>
<p style="text-align: justify;">Η κατασκευή ξεκινά από ένα τετράγωνο που στρέφεται γύρω από το κέντρο του κατά \(22{,}5^\circ\), \(45^\circ\) και \(67{,}5^\circ\). Με το αρχικό γίνονται 4 τετράγωνα, δηλαδή \(4\cdot4=16\) κορυφές, μία για κάθε τρίγωνο. Η ορθή γωνία κάθε τριγώνου είναι γωνία τετραγώνου. Η μικρότερη γωνία του είναι ίση με τη στροφή, \(22{,}5^\circ\).</p>
<p style="text-align: justify;">Οι κορυφές του μεσαίου δακτυλίου ακουμπούν στα μέσα των πλευρών του εξωτερικού. Άρα τα τετράγωνά του έχουν πλευρά μικρότερη κατά \(\sqrt2\) και το μισό εμβαδόν.</p>
<p style="text-align: justify;">Το έργο είναι του χρήστη <b>odonodo</b> του DeviantArt και έχει ημερομηνία 29 Σεπτεμβρίου 2015 (20150929) κάτω δεξιά.</p>
</article>
```
Evidence: File name «20150929_by_odonodo…», inscription 20150929 in the picture, profile https://www.deviantart.com/odonodo exists. Counted 3×16 triangles. Measured: outer corner radius 424 px, middle 298 px, ratio 0.703 ≈ 1/√2=0.7071.


## 30 — Nested tangent circles
OLD:
```
alt="Math and Beauty"
```
NEW:
```
alt="Πέντε κύκλοι ο ένας μέσα στον άλλο, εφαπτόμενοι, με ακτίνες που υποδιπλασιάζονται"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Πέντε κύκλοι, ο ένας μέσα στον άλλο. Καθένας έχει <b>τη μισή ακτίνα</b> του προηγούμενου και εφάπτεται σε αυτόν εσωτερικά. Στην αρχή όλοι ακουμπούν στο ίδιο σημείο, στο κάτω μέρος.</p>
<p style="text-align: justify;">Όταν αρχίσει η κίνηση, ο δεύτερος κύκλος ολοκληρώνει μία στροφή γύρω από το κέντρο του πρώτου. Στον ίδιο χρόνο ο τρίτος κάνει δύο στροφές γύρω από το κέντρο του δεύτερου, ο τέταρτος τρεις και ο πέμπτος τέσσερις. Οι ταχύτητες έχουν λόγο \(1:2:3:4\), γι’ αυτό έπειτα από έναν γύρο όλοι ξαναβρίσκονται μαζί στο αρχικό σημείο.</p>
<p style="text-align: justify;">Στο μέσο του γύρου ο δεύτερος και ο τέταρτος έχουν κάνει μισές στροφές (½ και 1½) και ακουμπούν επάνω, ενώ ο τρίτος και ο πέμπτος έχουν κάνει ακέραιες (1 και 2) και ακουμπούν κάτω.</p>
<p style="text-align: justify;">Αφού οι ακτίνες υποδιπλασιάζονται, τα εμβαδά υποτετραπλασιάζονται: ο πέμπτος κύκλος έχει εμβαδόν \(\left(\frac14\right)^4=\frac1{256}\) του πρώτου.</p>
</article>
```
Evidence: GIF: 100 frames. Radii measured 188, 94, 47, 23.5, 12 px. Contact angles fitted by script: frame 10: +16, +30, +46, +64 degrees; frame 50: 270, 90, 270, 90 (90 = bottom) → 180, 360, 540, 720.


## 31 — Triangles become circles
OLD:
```
alt="Math and Beauty - 2"
```
NEW:
```
alt="Πλέγμα από ισόπλευρα τρίγωνα που μεταμορφώνονται σε κύκλους"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ένα πλέγμα από <b>42 ισόπλευρα τρίγωνα</b> μεταμορφώνεται σε 42 κύκλους και ύστερα πάλι σε τρίγωνα. Τα τρίγωνα σχηματίζουν επτά κανονικά εξάγωνα, ένα στο κέντρο και έξι γύρω του, με έξι τρίγωνα το καθένα: \(7\cdot6=42\).</p>
<p style="text-align: justify;">Η αλλαγή δεν γίνεται παντού ταυτόχρονα. Ξεκινά από το κέντρο και απλώνεται προς τα έξω σαν κύμα. Σε κάθε στιγμή το σχέδιο μένει ίδιο όταν στραφεί κατά \(60^\circ\).</p>
<p style="text-align: justify;">Για ποιον λόγο ανοίγουν κενά; Τα ισόπλευρα τρίγωνα γεμίζουν το επίπεδο χωρίς κενά, οι κύκλοι όχι. Ένας κύκλος εγγεγραμμένος σε ισόπλευρο τρίγωνο καλύπτει μόνο το \(\dfrac{\pi}{3\sqrt3}\approx 60{,}5\%\) του τριγώνου.</p>
</article>
```
Evidence: GIF: 96 frames, 12 inspected; closed triangles/circles counted 7×6=42. π/(3√3)=0.6045998.


## 32 — Tetrahedron with ball
OLD:
```
alt="Math and Beauty - 3"
```
NEW:
```
alt="Χρυσαφένιο τετράεδρο με σφαιρική κοιλότητα και μπάλα στο εσωτερικό του"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ένα χρυσαφένιο <b>κανονικό τετράεδρο</b> περιστρέφεται. Στο εσωτερικό του έχει κοπεί μια σφαιρική κοιλότητα και μέσα της στέκεται μια γυαλιστερή μπάλα. Κάθε έδρα έχει έτσι μια στρογγυλή τρύπα.</p>
<p style="text-align: justify;">Το περίγραμμα αλλάζει καθώς γυρίζει. Όταν κοιτάμε μια έδρα κατά μέτωπο, βλέπουμε ισόπλευρο τρίγωνο. Όταν κοιτάμε κατά μήκος της ευθείας που ενώνει τα μέσα δύο απέναντι ακμών, βλέπουμε <b>τετράγωνο</b>, με διαγωνίους τις δύο αυτές ακμές.</p>
<p style="text-align: justify;">Οι τρύπες αγγίζουν τις πλευρές των εδρών, άρα η κοιλότητα εφάπτεται στις έξι ακμές. Αν η ακμή είναι \(a\), η σφαίρα αυτή έχει ακτίνα \(\dfrac{a}{2\sqrt2}\). Τέμνει κάθε έδρα στον εγγεγραμμένο κύκλο της, με ακτίνα \(\dfrac{a\sqrt3}{6}\). Η εγγεγραμμένη σφαίρα του τετραέδρου είναι μικρότερη: \(\dfrac{a}{2\sqrt6}\).</p>
</article>
```
Evidence: GIF: 180 frames, 12 inspected. Frame 0: triangle side 276 px, hole radius 80 px = a√3/6 (79.7). Frame 60: square with diagonal 276 px. sqrt(a²/12+a²/24)=a/√8 (te2A_chk2.py).


## 33 — Twisting tower of slabs
OLD:
```
alt="Math and Beauty - 3"
```
NEW:
```
alt="Πύργος από 30 πλάκες που συστρέφεται"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ένας πύργος από <b>30 ίδιες πλάκες</b>. Στην αρχή είναι ευθυγραμμισμένες. Ύστερα κάθε πλάκα στρίβει λίγο ως προς την προηγούμενη, ο πύργος συστρέφεται όλο και περισσότερο και στο τέλος οι πλάκες ευθυγραμμίζονται πάλι.</p>
<p style="text-align: justify;">Αν κάθε πλάκα είναι στραμμένη κατά γωνία \(\varphi\) ως προς την από κάτω, η \(k\)-οστή έχει στραφεί κατά \((k-1)\varphi\) και οι γωνίες της σχηματίζουν <b>έλικες</b> γύρω από τον άξονα. Από την πρώτη ως την τελευταία η συνολική στροφή είναι \(29\varphi\). Με \(\varphi=3^\circ\), για παράδειγμα, φτάνει τις \(87^\circ\).</p>
<p style="text-align: justify;">Ο όγκος δεν αλλάζει όσο κι αν στρίψει ο πύργος: σε κάθε ύψος η διατομή έχει το ίδιο εμβαδόν. Αυτό είναι η <b>αρχή του Cavalieri</b>.</p>
</article>
```
Evidence: GIF: 65 frames, 11 inspected; 30 slabs counted by script on frame 0 (30 white bands of 9–10 px). 29·3=87.


## 34 — Mountains from curves
OLD:
```
alt="Math and Beauty - 5"
```
NEW:
```
alt="Λευκές καμπύλες με εξάρσεις που μοιάζουν με οροσειρά σε μπλε φόντο"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Λευκές καμπύλες πάνω σε σκούρο μπλε φόντο μοιάζουν με οροσειρά που κινείται αργά προς τα πάνω. Καθεμία είναι οριζόντια σχεδόν παντού και έχει μία ομαλή έξαρση, άλλοτε αριστερά και άλλοτε δεξιά.</p>
<p style="text-align: justify;">Ο χώρος κάτω από κάθε καμπύλη είναι βαμμένος στο χρώμα του φόντου. Έτσι κρύβει τα τμήματα των καμπυλών που βρίσκονται πίσω της, και από επίπεδες γραμμές προκύπτει η αίσθηση του <b>βάθους</b>. Με τον ίδιο τρόπο σχεδιάζουμε την επιφάνεια \(z=f(x,y)\): για διαδοχικές τιμές του \(y\) χαράζουμε τις τομές της και τις μετατοπίζουμε λίγο λίγο.</p>
<p style="text-align: justify;">Μια έξαρση με τέτοιο σχήμα δίνει, για παράδειγμα, η συνάρτηση \(f(x)=h\,e^{-(x-c)^2}\), με ύψος \(h\) και κορυφή στο \(x=c\). Αν τα \(h\) και \(c\) μεταβάλλονται περιοδικά, οι κορυφές ανεβοκατεβαίνουν και μετακινούνται. Ο ακριβής τύπος της εικόνας δεν δίνεται.</p>
</article>
```
Evidence: GIF: 30 frames, 8 inspected (motion upwards, left/right humps alternate). Formula given only as an example, said so.


## 35 — Composition of half discs
OLD:
```
alt="Math and Beauty - 6"
```
NEW:
```
alt="Αφίσα με ημικύκλια, κύκλους και ριγέ ορθογώνιο τρίγωνο"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Η αφίσα χρησιμοποιεί λίγα απλά σχήματα: κύκλους, μισούς κύκλους, ένα ορθογώνιο και ένα <b>ορθογώνιο τρίγωνο</b> με κατακόρυφες ρίγες.</p>
<p style="text-align: justify;">Η σύνθεση οργανώνεται γύρω από μία κατακόρυφη ευθεία. Αριστερά της απλώνεται ένα μεγάλο γκριζοπράσινο ημικύκλιο, ενώ δεξιά, χαμηλά, ένα μικρότερο πορτοκαλί. Μέσα στο μεγάλο ημικύκλιο, το μαύρο ορθογώνιο κόβεται από τη διαγώνιό του, και το κάτω μισό του είναι το ριγέ τρίγωνο. Οι υπόλοιποι κύκλοι και ημικύκλια στηρίζονται σε οριζόντιες ή κατακόρυφες πλευρές.</p>
<p style="text-align: justify;">Για κάθε ημικύκλιο ισχύει το <b>θεώρημα του Θαλή</b>: αν ενώσουμε ένα σημείο του τόξου με τα άκρα της διαμέτρου, η γωνία που σχηματίζεται είναι ορθή. Δοκιμάστε το στο πορτοκαλί ημικύκλιο, με διάμετρο την κατακόρυφη πλευρά του.</p>
<p style="text-align: justify;">Δεν εντοπίσαμε τον δημιουργό· η εικόνα δεν έχει υπογραφή και το όνομα του αρχείου δείχνει μόνο ότι προέρχεται από το Tumblr.</p>
</article>
```
Evidence: Picture opened: shapes read off. File name tumblr_o3exzzcOR61qc9kwoo1_1280.jpg, no signature.


## 36 — James Wyper
OLD:
```
alt="Όμορφοι γεωμετρικοί πίνακες"
```
NEW:
```
alt="Εξάγωνο με εξάκτινο αστέρι και κύκλους, πίνακας του James Wyper"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
alt="Όμορφοι γεωμετρικοί πίνακες - Εικόνα 2"
```
NEW:
```
alt="Καμπύλες που ανοίγουν σαν πέταλα γύρω από κύκλο, πίνακας του James Wyper"
```
Evidence: Picture opened.

OLD:
```
alt="Όμορφοι γεωμετρικοί πίνακες - Εικόνα 3"
```
NEW:
```
alt="Πλέγμα από ίσους επικαλυπτόμενους κύκλους, πίνακας του James Wyper"
```
Evidence: Picture opened.

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Τρεις πίνακες του Καναδού ζωγράφου James Wyper (γενν. 1971), που είναι γνωστός για τα έντονα χρώματα και τη γεωμετρία των έργων του.</p>
<ol style="text-align: justify;">
<li><b>Εξάγωνο και εξάκτινο αστέρι.</b> Δύο ισόπλευρα τρίγωνα με κορυφές στις κορυφές του κανονικού εξαγώνου σχηματίζουν το αστέρι. Το αστέρι καλύπτει ακριβώς τα \(\frac23\) του εξαγώνου. Στο κέντρο, έξι κύκλοι περνούν από το ίδιο σημείο.</li>
<li><b>Άνοιγμα από το κέντρο.</b> Καμπύλες ξεκινούν από έναν μικρό κύκλο, χωρισμένο σε πέντε τομείς, και διασταυρώνονται. Τα τετράπλευρα που σχηματίζονται μεγαλώνουν προς τα έξω, σαν πέταλα.</li>
<li><b>Επικαλυπτόμενοι κύκλοι.</b> Όλοι έχουν την ίδια ακτίνα και καθένας περνά από τα κέντρα των γειτόνων του. Τα στενά «πέταλα» είναι οι κοινές περιοχές.</li>
</ol>
<p style="text-align: justify;">Στον τρίτο πίνακα δύο γειτονικοί κύκλοι ακτίνας \(r\) έχουν κέντρα σε απόσταση \(r\). Η κοινή τους περιοχή έχει εμβαδόν \(\left(\dfrac{2\pi}{3}-\dfrac{\sqrt3}{2}\right)r^2\approx 1{,}228\,r^2\), δηλαδή περίπου το 39% κάθε κύκλου.</p>
</article>
```
Evidence: https://mastersgalleryltd.com/artists/94-james-wyper/biography : «James Wyper b. 1971», «born in British Columbia in 1971, and raised in Saskatoon», «His bright, geometric paintings». Star/hexagon: √3R² : (3√3/2)R² = 2/3. Lens 2π/3−√3/2=1.2283697; /π=0.3910.


## 37 — Grid of cut squares
OLD:
```
alt="Math and Beauty - 7"
```
NEW:
```
alt="Πλέγμα 8 επί 8 με μαύρα τετράγωνα κομμένα από ευθεία που στρέφεται"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Σε πλέγμα \(8\times8\) υπάρχουν <b>64 μαύρα τετράγωνα</b>. Από καθένα μια ευθεία κόβει ένα κομμάτι, και η ευθεία αυτή στρέφεται. Το σχήμα που απομένει γίνεται διαδοχικά τετράγωνο, τραπέζιο και τρίγωνο. Το μαύρο εμβαδόν μεταβάλλεται ανάμεσα στο ολόκληρο και στο μισό του τετραγώνου.</p>
<p style="text-align: justify;">Κάθε κελί κάνει την ίδια κίνηση με το διπλανό του, αλλά με <b>καθυστέρηση ενός βήματος</b>. Στην πρώτη εικόνα τα κελιά μιας διαγωνίου, από πάνω αριστερά προς τα κάτω δεξιά, είναι ίδια. Σε κάθε σειρά τα εμβαδά ακολουθούν τον κύκλο</p>
<div style="text-align: center;">\(1,\ \tfrac78,\ \tfrac34,\ \tfrac58,\ \tfrac12,\ \tfrac58,\ \tfrac34,\ \tfrac78\)</div>
<p style="text-align: justify;">με οκτώ βήματα, όσα και τα κελιά της σειράς. Η διαφορά φάσης δίνει την εντύπωση ότι ένα κύμα διατρέχει το πλέγμα.</p>
<p style="text-align: justify;">Η εικόνα φέρει την υπογραφή <em>dailydrawbot.tumblr.com</em>.</p>
</article>
```
Evidence: GIF: 200 frames, 12 inspected. Black fraction of the 64 cells of frame 0 measured: rows are shifts of 1.0, .88, .75, .63, .51, .63, .75, .88; one step right and one down gives the same value. Signature read in the picture.


## 38 — Square into a flask
OLD:
```
alt="Σύνθεση τεταρτοκυκλίων"
```
NEW:
```
alt="Τετράγωνο που μετατρέπεται σε φιάλη με τη μεταφορά τριών τεταρτοκυκλίων"
```
Evidence: Alt text from what the picture shows (picture opened).

OLD:
```
</article>
```
NEW:
```
<p style="text-align: justify;">Ένα τετράγωνο γίνεται φιάλη χωρίς να αλλάξει το εμβαδόν του. Από τρεις γωνίες του κόβονται τρία <b>τεταρτοκύκλια</b> με ακτίνα τη μισή πλευρά. Μεταφέρονται, χωρίς να στραφούν, γύρω από την τέταρτη κορυφή και σχηματίζουν την κοιλιά της φιάλης.</p>
<p style="text-align: justify;">Πόσο είναι το εμβαδόν της φιάλης; Αν η πλευρά του τετραγώνου είναι \(2r\), αφαιρέσαμε τρία τεταρτοκύκλια ακτίνας \(r\) και τα προσθέσαμε ξανά αλλού:</p>
<div style="text-align: center;">\(\left(4r^2-\dfrac{3\pi r^2}{4}\right)+\dfrac{3\pi r^2}{4}=4r^2\)</div>
<p style="text-align: justify;">Η φιάλη έχει λοιπόν το εμβαδόν του τετραγώνου. Το σχήμα έχει καμπύλες πλευρές, αλλά το \(\pi\) δεν εμφανίζεται στο αποτέλεσμα.</p>
<p style="text-align: justify;">Η περίμετρος, αντίθετα, αλλάζει. Η φιάλη περιβάλλεται από έξι τεταρτοκυκλικά τόξα, άρα έχει περίμετρο \(6\cdot\dfrac{\pi r}{2}=3\pi r\approx 9{,}42\,r\), ενώ το τετράγωνο έχει \(8r\).</p>
</article>
```
Evidence: GIF: 81 frames, 12 inspected: sectors cut at the left, top and right corner, translated (same orientation) to the lower corner. Areas and boundary (3 concave + 3 convex quarter arcs) computed; 3π=9.42478.


## TITLE 0: Origami και πολύεδρα: Εικοσάεδρο και ρομβοεικοσιδωδεκάεδρο από χαρτί
## TITLE 1: Ο Ευκλείδης με διαβήτη στο Ουρμπίνο: Ο πίνακας που τον λέει Μεγαρέα
## TITLE 2: Άγαλμα του Αρχιμήδη με κάτοπτρο στις Συρακούσες (Giuseppe Villa, 1870)
## TITLE 3: Τέσσερις επιφάνειες στον χώρο σχεδιασμένες με το Mathematica
## TITLE 4: Διάλεξη του Θεοδόση Τάσιου για μαθηματικά, τέχνη και τεχνολογία
## TITLE 5: Φωτεινά κύματα με το ποντίκι: Το διαδραστικό Imagination του Neave
## TITLE 6: Σαράντα κύκλοι γύρω από τετράγωνο: Κινούμενο σχέδιο με κώδικα Mathematica
## TITLE 7: Η επιφάνεια breather: Μια συγγενής της ψευδόσφαιρας με καμπυλότητα −1
## TITLE 8: Καμπύλες από ευθείες: Συμμετρικό σχέδιο με εξάγωνο και κύκλους
## TITLE 9: Συγχρονισμένο βάδισμα στην Ιαπωνία: Η γεωμετρία του shūdan kōdō (βίντεο)
## TITLE 10: Sergio Cerchi: Γυναίκα και κλαδιά με λευκούς καρπούς σε πλέγμα ορθογωνίων
## TITLE 11: Sergio Cerchi: Τρίο μουσικών με πιάνο, τρομπόνι και κοντραμπάσο σε γεωμετρικό φόντο
## TITLE 12: Sergio Cerchi: Γυναίκα με άρπα και ιωνικό κιονόκρανο
## TITLE 13: Sergio Cerchi: Τέσσερα φρούτα στη σειρά και επίπεδα που τα κόβουν
## TITLE 14: Sergio Cerchi: Δέντρο με λευκούς καρπούς και οι διακλαδώσεις 2ⁿ
## TITLE 15: Sergio Cerchi: Λαμπτήρες, επιφάνειες εκ περιστροφής σε φόντο ορθογωνίων
## TITLE 16: Μαθηματικοί και μαθηματικά στη λογοτεχνία, τον κινηματογράφο και τη μουσική
## TITLE 17: «Ένα δύσκολο πρόβλημα» του Bogdanov-Belsky: (10² + 11² + 12² + 13² + 14²)/365
## TITLE 18: Εγγεγραμμένος και τρεις παρεγγεγραμμένοι κύκλοι τριγώνου σε πίνακα ζωγραφικής
## TITLE 19: Το σημείο (3,1) γίνεται έργο τέχνης: Three Comma One του Andrew Reach
## TITLE 20: Ίσοι δίσκοι σε δύο στρώματα: Breathing In Color του Andrew Reach (2012)
## TITLE 21: Εξαγωνική διάταξη δίσκων σε έργο του Andrew Reach (2012)
## TITLE 22: Τετράγωνο χωρίς περίγραμμα: Οπτική ψευδαίσθηση με ασπρόμαυρες ρίγες
## TITLE 23: Ο κώνος και ο δρόμος του Magritte: Οι «Ευκλείδειοι περίπατοι» (1955)
## TITLE 24: Πορτρέτο μαθηματικού του Ferdinand Bol (1658): Ημίτονο και εφαπτομένη σε κύκλο
## TITLE 25: Δεκάγωνα και πεντάκτινα αστέρια με αρθρώσεις: Σχέδιο που ανοίγει και κλείνει
## TITLE 26: Ανθοδέσμη από μαθηματικές καμπύλες: Πέταλα σε πολικές συντεταγμένες
## TITLE 27: Λουλούδι από ρόμβους με εννεαπλή συμμετρία: Πώς ταιριάζουν οι γωνίες
## TITLE 28: Παραβολές από ευθείες γραμμές: Το αστέρι στην κάρτα της Οξφόρδης
## TITLE 29: Στρεφόμενα τετράγωνα: Τρεις δακτύλιοι από 16 ορθογώνια τρίγωνα
## TITLE 30: Πέντε εφαπτόμενοι κύκλοι σε κίνηση: Στροφές με λόγο 1:2:3:4
## TITLE 31: Από τρίγωνα σε κύκλους: Εξαγωνικό πλέγμα με 42 σχήματα που αλλάζουν μορφή
## TITLE 32: Τετράεδρο που περιστρέφεται με μπάλα στο εσωτερικό: Πότε φαίνεται τετράγωνο;
## TITLE 33: Πύργος από 30 πλάκες που στρίβει: Έλικες και η αρχή του Cavalieri
## TITLE 34: Βουνά από καμπύλες: Πώς οι τομές μιας επιφάνειας δίνουν βάθος
## TITLE 35: Ημικύκλια και ορθογώνιο τρίγωνο: Γεωμετρική αφίσα και το θεώρημα του Θαλή
## TITLE 36: Εξάγωνα, αστέρια και κύκλοι σε τρεις πίνακες του James Wyper
## TITLE 37: Πλέγμα 8×8 από κομμένα τετράγωνα: Πώς η διαφορά φάσης γίνεται κύμα
## TITLE 38: Από τετράγωνο σε φιάλη με τρία τεταρτοκύκλια: Ποιο είναι το εμβαδόν της;

## UNVERIFIED
- 3, 8, 18, 35: creator not found (no signature, no useful file name; web search for 3, for the others only the marks in the picture and the file name).
- 10–15 (Cerchi): title and year of the six paintings not found on the pages opened (gallery biography, search results).
- 26: what «Minor» in the logo stands for.
- 9: which university or year the YouTube video shows; the post does not claim it.

## NOTES
- 19–21: the site of Andrew Reach says «The use of any image from this site is prohibited unless prior written permission from the artist is obtained». The three posts hotlink his pictures. Owner should decide.
- 5: codepen.io answers 403 to scripts (bot check), so the page was not seen running here.
- 2: the statue is a different one from the bronze statue of post 7964861871398112695; no duplicate.
- 32 and 33 had the same title «Math and Beauty - 3».
- 28, 38, 30–34, 37: animated GIFs; Vicky Neale and James Munro are named only because the animation itself names them.

## DESC
- 0: Τι είναι το origami και το αρθρωτό origami, με εικόνες και δύο πολύεδρα από χαρτί που επαληθεύουν τον τύπο του Euler.
- 1: Ο Ευκλείδης στη σειρά των επιφανών ανδρών του Ουρμπίνο και το λάθος της επιγραφής, που τον συγχέει με τον φιλόσοφο από τα Μέγαρα.
- 2: Το άγαλμα του Αρχιμήδη στο λύκειο Corbino των Συρακουσών και η παράδοση για τα κάτοπτρα που έκαψαν τα ρωμαϊκά πλοία.
- 3: Τέσσερις καμπύλες επιφάνειες σχεδιασμένες στον υπολογιστή και τι δείχνουν οι γραμμές του πλέγματος πάνω τους.
- 4: Ανακοίνωση διάλεξης του Θεοδόση Τάσιου για τα μαθηματικά, την τέχνη και την τεχνολογία στη βιβλιοθήκη επιστημονικών διαλέξεων.
- 5: Μια διαδραστική σελίδα όπου η κίνηση του ποντικιού σχεδιάζει φωτεινές καμπύλες που σβήνουν σταδιακά.
- 6: Σαράντα ίσοι κύκλοι κινούνται με τα κέντρα τους πάνω σε τετράγωνο· ο κώδικας Mathematica και γιατί σχηματίζεται ο σταυρός.
- 7: Μια επιφάνεια με σταθερή αρνητική καμπυλότητα σε απεικόνιση του Paul Nylander και η σχέση της με την υπερβολική γεωμετρία.
- 8: Ένα ασπρόμαυρο σχέδιο από ευθύγραμμα τμήματα δείχνει πώς οι ευθείες σχηματίζουν καμπύλες, με δύο άξονες συμμετρίας.
- 9: Βίντεο με ομάδα που βαδίζει σε τέλειο συγχρονισμό και η γεωμετρία της παράλληλης μεταφοράς πίσω από τους σχηματισμούς.
- 10: Ζωγραφικό έργο του Sergio Cerchi όπου οριζόντιες και κατακόρυφες γραμμές χωρίζουν τη σκηνή σε ορθογώνια.
- 11: Τρεις μουσικοί σε έργο του Sergio Cerchi: διαγώνιοι από σώματα και όργανα μπροστά σε τοίχο με ορθογώνια.
- 12: Έργο του Sergio Cerchi με αρπίστρια και ιωνικό κιονόκρανο και η σχέση μήκους χορδής και συχνότητας.
- 13: Νεκρή φύση του Sergio Cerchi: τέσσερα στρογγυλά φρούτα και επίπεδες λωρίδες που κόβουν το σχήμα τους.
- 14: Ένα δέντρο με λευκούς καρπούς σε έργο του Sergio Cerchi και πόσες άκρες δίνουν οι διαδοχικές διακλαδώσεις.
- 15: Λαμπτήρες σε έργο του Sergio Cerchi και γιατί το γυαλί τους είναι επιφάνεια εκ περιστροφής.
- 16: Ερευνητική εργασία μαθητών του Βενετόκλειου Λυκείου Ρόδου για τους μαθηματικούς και τα μαθηματικά στις τέχνες.
- 17: Ο πίνακας του Bogdanov-Belsky (1895) με το πρόβλημα νοερού υπολογισμού στον μαυροπίνακα ενός αγροτικού σχολείου.
- 18: Σε έναν πολύχρωμο πίνακα τέσσερις κύκλοι εφάπτονται στις ίδιες τρεις ευθείες· ποιοι είναι και πώς συνδέονται οι ακτίνες τους.
- 19: Στο έργο Three Comma One τέσσερα τετράγωνα στρέφονται γύρω από το σημείο (3,1)· συντεταγμένες, αποστάσεις και εμβαδά.
- 20: Το έργο Breathing In Color με ίσους πολύχρωμους δίσκους και σύγκριση με την πυκνότερη δυνατή τοποθέτηση κύκλων.
- 21: Ένα ψηφιακό έργο του Andrew Reach με έξι δίσκους γύρω από κάθε κέντρο και γιατί ο αριθμός είναι ακριβώς έξι.
- 22: Ένα τετράγωνο που περιστρέφεται γίνεται ορατό μόνο επειδή οι ασπρόμαυρες ρίγες αλλάζουν διεύθυνση στις πλευρές του.
- 23: Στον πίνακα του Magritte ένας κωνικός πύργος και ένας δρόμος έχουν το ίδιο περίγραμμα· η εξήγηση με την προοπτική.
- 24: Στον πίνακα του Ferdinand Bol στο Λούβρο ένα μικρό σχήμα ορίζει ημίτονο, συνημίτονο και εφαπτομένη μέσα σε κύκλο.
- 25: Πέντε κανονικά δεκάγωνα και έξι αστέρια ενωμένα σε 15 αρθρώσεις ανοίγουν και κλείνουν· οι γωνίες εξηγούν το ταίριασμα.
- 26: Μια ανθοδέσμη από γραφικές παραστάσεις, ελλείψεις και σύμβολα του απείρου και μια πολική εξίσωση με δέκα πέταλα.
- 27: Δακτύλιοι από ίσους σε πλευρά ρόμβους γύρω από ένα κέντρο· οι γωνίες 40°, 80° και 120° κλείνουν χωρίς κενά.
- 28: Πώς 28 ευθύγραμμα τμήματα σχηματίζουν ένα αστέρι με τόξα παραβολής, από χριστουγεννιάτικη κάρτα της Οξφόρδης.
- 29: Ζωγραφισμένη σύνθεση με τρεις δακτυλίους από 16 ορθογώνια τρίγωνα, που προκύπτουν από στροφές τετραγώνου κατά 22,5°.
- 30: Πέντε κύκλοι με ακτίνες που υποδιπλασιάζονται κυλούν ο ένας μέσα στον άλλο και συναντιούνται ξανά σε κάθε γύρο.
- 31: Κινούμενο σχέδιο όπου 42 ισόπλευρα τρίγωνα γίνονται κύκλοι και αντίστροφα, με συμμετρία στροφής 60 μοιρών.
- 32: Ένα τετράεδρο με σφαιρική κοιλότητα περιστρέφεται και το περίγραμμά του γίνεται άλλοτε τρίγωνο και άλλοτε τετράγωνο.
- 33: Τριάντα ίδιες πλάκες στρίβουν η μία πάνω στην άλλη· ο όγκος μένει ίδιος σύμφωνα με την αρχή του Cavalieri.
- 34: Κινούμενες λευκές καμπύλες σχηματίζουν οροσειρά και δείχνουν πώς σχεδιάζεται μια επιφάνεια με διαδοχικές τομές.
- 35: Μια αφίσα από κύκλους, ημικύκλια και ένα ορθογώνιο τρίγωνο, με αφορμή το θεώρημα του Θαλή για τη γωνία σε ημικύκλιο.
- 36: Τρεις γεωμετρικοί πίνακες του James Wyper και ο υπολογισμός δύο εμβαδών: του εξάκτινου αστεριού και των τεμνόμενων κύκλων.
- 37: Σε πλέγμα 64 τετραγώνων κάθε κελί εκτελεί την ίδια κίνηση με μικρή καθυστέρηση και εμφανίζεται ένα κύμα.
- 38: Τρία τεταρτοκύκλια μεταφέρονται και το τετράγωνο γίνεται φιάλη· υπολογισμός του εμβαδού και της περιμέτρου.
