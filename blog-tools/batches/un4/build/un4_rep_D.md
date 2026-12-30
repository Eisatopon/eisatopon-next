# un4 group D: posts 75–100

KEEP: un4#76, 77, 78, 80, 81, 82, 83, 84, 85, 86, 87, 89, 90, 91, 93, 94, 95, 96, 97, 98, 99; outside the batch 8629703634627363888 and 4758934484502025271.
DELETE as duplicates: un4#75 529271605246860816, un4#79 3470904910200873579, live 9121878046316071919, live 2071978907350096219.
Dead: un4#88, un4#100. Draft: un4#92.

## DUP un4#75 529271605246860816 live 8629703634627363888
KEEP 8629703634627363888, DELETE un4#75 529271605246860816. Same riddle 28x + 30y + 31z = 365; the live post has hint and answer (checked by brute force: (1,4,7), (2,1,9), (0,7,5) are all the solutions). The source «Quantum» goes into the kept post, un4_live_D.md.

## DUP un4#78 7806864812605586645 live 9121878046316071919
KEEP un4#78 7806864812605586645, DELETE 9121878046316071919 (live, «Η Μαθηματική Θεωρία του Κυνηγιού Λιονταριών»). Same article of 1938. #78 shows more methods and has the link to the paper; the Bolzano–Weierstrass paragraph of the other one is moved into it. The deleted post also has a false last sentence (the 1919 eclipse «with the companion of Sirius»).

## DUP un4#79 3470904910200873579 live 4758934484502025271 live 2071978907350096219
KEEP 4758934484502025271, DELETE un4#79 3470904910200873579 and DELETE 2071978907350096219 (live, «Ο φοιτητής που έλυσε άλυτα προβλήματα…»). Same story of Dantzig; the kept one has the two problems, the thesis, the simplex method and sources. The idea «the optimum is at a vertex» of #79 goes into the kept post, corrected, un4_live_D.md. #79 has an AI portrait of Dantzig.

The two kept posts outside the batch answer 200 (curl). None of the kept ids is marked DELETE in un1–un3. The other posts have no duplicate: compared by title and text in all5.json and un_index.txt (Ramanujan's letter: 612878974353612998 and 2083139870782092811 show other documents; pyramid of Thales: 5070740953896086306 has its own riddle; Bolyai: 8273751941521019239 is another text; Clay problems: 3245429802804132842 is a book, 6135040504671008526 is about prizes).

## DEADLINK 88
The post is only the notice of the lecture of 30 November 2012 with the video link http://www.blod.gr/lectures/Pages/viewlecture.aspx?LectureID=632 . curl -I: 307 → https://www.blod.gr/r.ashx/?ck=l&r=632 → 302 → «/», the home page. The event has passed and the video link is dead.

## DEADLINK 100
All seven documents are on dl.dropbox.com/u/67695746/… and give 404 (link script, whole list). The post has only the list of titles.

## DRAFT 92
A riddle («which mathematician?») with one picture and no answer; no comment gives it. The writing on the blackboard at the top left looks like the word «Erdő…» (Erdős), but this can also be the subject of the talk, and I found no source for the picture. Without the name from the owner the post cannot get an answer. If the owner confirms the name, it can stay.


## 76 — proton, three quarks
OLD:
```
alt="Γιατί το Πρωτόνιο Αποτελείται από 3 Quarks;"
```
NEW:
```
alt="Σχέδιο πρωτονίου με τρία χρωματιστά κουάρκ, δύο u και ένα d, που τα ενώνουν κυματιστές γραμμές"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
Ένα πρωτόνιο αποτελείται κυρίως από:
```
NEW:
```
Τα τρία κουάρκ που καθορίζουν την ταυτότητα του πρωτονίου (κουάρκ σθένους, valence quarks) είναι:
```
Evidence: https://en.wikipedia.org/wiki/Proton : «Protons are … composed of three valence quarks»; «A modern perspective has a proton composed of the valence quarks (up, up, down), the gluons, and transitory pairs of sea quarks».

OLD:
```
\[
    proton = uud
    \]
```
NEW:
```
\[
    p=uud
    \]
```
Evidence: «proton» inside math was typeset as a product of six letters.

OLD:
```
    <p>
      Δηλαδή, στην ουσία:
    </p>

    \[
    E = mc^2
    \]

    <p style="margin-bottom: 0px;">
      η ενέργεια μετατρέπεται σε μάζα.
    </p>
```
NEW:
```
    <p>
      Οι μάζες των τριών κουάρκ δίνουν μόνο περίπου το 1% της μάζας του πρωτονίου. Το υπόλοιπο αντιστοιχεί στην ενέργεια των κουάρκ και των γκλουονίων, σύμφωνα με τη σχέση:
    </p>

    \[
    m=\frac{E}{c^2}
    \]

    <p style="margin-bottom: 0px;">
      Η ενέργεια δεν μετατρέπεται σε κάτι άλλο: η ενέργεια του δέσμιου συστήματος είναι αυτό που μετράμε ως μάζα του.
    </p>
```
Evidence: https://en.wikipedia.org/wiki/Proton : «The rest masses of quarks contribute only about 1% of a proton's mass. The remainder … is due to quantum chromodynamics binding energy, which includes the kinetic energy of the quarks and the energy of the gluon fields». The old sentence «η ενέργεια μετατρέπεται σε μάζα» was wrong.

OLD:
```
      Γιατί υπάρχουν quarks;
      Γιατί ακριβώς τρία μέσα στο πρωτόνιο;

```
NEW:
```
      Για τον αριθμό τρία υπάρχει απάντηση. Τα κουάρκ έχουν τρία «χρώματα» και στο πρωτόνιο πρέπει να υπάρχουν και τα τρία, ώστε το σύνολο να είναι ουδέτερο ως προς το χρώμα. Ταιριάζει και το ηλεκτρικό φορτίο: \(\frac23+\frac23-\frac13=1\).
    </p>

    <p>
      Άλλα ερωτήματα μένουν ανοιχτά.
      Γιατί υπάρχουν κουάρκ;

```
Evidence: https://en.wikipedia.org/wiki/Proton : «The color assignment of individual quarks is arbitrary, but all three colors must be present»; «two up quarks of charge +2/3 e each, and one down quark of charge −1/3 e». The post called the question in its own title unanswered. python: 2/3+2/3−1/3 = 1.


## 77 — the Bohr brothers
OLD:
```
alt="Illustration showing Niels Bohr with Harald Bohr playing football."
```
NEW:
```
alt="Οι αδελφοί Harald και Niels Bohr με μακριά παλτά και δίπλα μια παλιά μπάλα με την επιγραφή Olympic Games, London, 1908"
```
Evidence: The picture was viewed: the two brothers stand in long coats, nobody plays football; the ball carries the inscription.

OLD:
```
ο Niels Bohr πρότεινε το πρώτο κβαντικό μοντέλο του ατόμου του υδρογόνου
```
NEW:
```
ο Niels Bohr πρότεινε το κβαντικό μοντέλο του για το άτομο του υδρογόνου
```
Evidence: «πρώτο» is not needed and not supported in the sources used here; softened.

OLD:
```
όχι μόνο ως σημαντικός μαθηματικός της θεωρίας αριθμών, αλλά
```
NEW:
```
όχι μόνο ως μαθηματικός της ανάλυσης, αλλά
```
Evidence: https://en.wikipedia.org/wiki/Harald_Bohr : «Bohr worked in mathematical analysis; much of his early work was devoted to Dirichlet series».

OLD:
```
Οι δύο αδελφοί άρχισαν να ασχολούνται με το ποδόσφαιρο στην εφηβεία τους.
        Το 1905 έπαιξαν μαζί στην ομάδα <em>Akademisk Boldklub</em>.
        Ο Niels ήταν τερματοφύλακας — αλλά όχι καλός.
```
NEW:
```
Οι δύο αδελφοί μπήκαν το 1899 στην ομάδα νέων της <em>Akademisk Boldklub</em> στην Κοπεγχάγη.
        Το 1905 έπαιζαν μαζί στην πρώτη ομάδα: ο Niels τερματοφύλακας, ο Harald μέσος.
```
Evidence: https://www.aip.org/library/ex-libris-universum/field-theory-the-soccer-careers-of-the-bohr-brothers : «In 1899 … recruited by … Akademisk Boldklub (AB) to play on the club’s junior team. By the 1905 season, both brothers were playing together on the club’s first-team: … Niels was a goalkeeper and … Harald was a midfielder». «Όχι καλός» has no source.

OLD:
```
Σε έναν αγώνα με τη γερμανική ομάδα <em>Mittweida</em>, στεκόταν ακουμπισμένος στο δοκάρι όταν ένας αντίπαλος εκτέλεσε ένα μακρινό σουτ.
        Ο Niels δέχθηκε ένα εύκολο γκολ.
        Αργότερα παραδέχθηκε ότι εκείνη τη στιγμή σκεφτόταν ένα μαθηματικό πρόβλημα και… ξέχασε τον αγώνα.
```
NEW:
```
Μια γνωστή ιστορία λέει ότι, σε αγώνα με γερμανική ομάδα, η μπάλα κυλούσε προς την εστία και ο Niels κοιτούσε το δοκάρι. Τον ξύπνησαν οι φωνές ενός θεατή.
        Μετά τον αγώνα εξήγησε ότι του είχε έρθει στον νου ένα μαθηματικό πρόβλημα και έκανε υπολογισμούς πάνω στο δοκάρι.
```
Evidence: AIP, same page, quotes the account: «the ball came rolling toward the Danish goal … The ball would certainly have gone in if the shouts of a resolute spectator had not awakened Bohr … a mathematical problem had suddenly occurred to him … he had carried out some calculations on the goal post». The conceded goal and the name Mittweida are in later retellings only (vavel.com).

OLD:
```
<strong>Δανία – Γαλλία (κύρια ομάδα): 17–1</strong><br />
      Η μεγαλύτερη νίκη στην ιστορία των Ολυμπιακών Αγώνων ποδοσφαίρου.
```
NEW:
```
<strong>Δανία – Γαλλία (κύρια ομάδα): 17–1</strong><br />
      Ρεκόρ τερμάτων μιας ομάδας σε αγώνα Ολυμπιακού τουρνουά.
```
Evidence: AIP: «their semi-final match against France holds the record for most goals scored by a team in an Olympic soccer match to this day».

OLD:
```
Οι Γάλλοι αρνήθηκαν να παίξουν τον αγώνα για το χάλκινο μετάλλιο από την απογοήτευση.
```
NEW:
```
Οι γαλλικές ομάδες γύρισαν αμέσως στην πατρίδα τους και δεν έπαιξαν για το χάλκινο μετάλλιο.
```
Evidence: https://en.wikipedia.org/wiki/Football_at_the_1908_Summer_Olympics : «both French teams had returned home immediately after their crushing defeats to Denmark».

OLD:
```
Αγωνίστηκε άλλη μία φορά με την εθνική, νικώντας την Αγγλία 2–1, και στη συνέχεια
```
NEW:
```
Αγωνίστηκε άλλη μία φορά με την εθνική, το 1910, στη νίκη 2–1 επί της ερασιτεχνικής ομάδας της Αγγλίας, και στη συνέχεια
```
Evidence: https://en.wikipedia.org/wiki/Harald_Bohr : «one further appearance for the national team, in a 2–1 victory against an England amateur team in 1910».

OLD:
```
πρωτοπόρος στις <em>almost periodic functions</em>.
```
NEW:
```
θεμελιωτής της θεωρίας των σχεδόν περιοδικών συναρτήσεων (<em>almost periodic functions</em>).
```
Evidence: https://en.wikipedia.org/wiki/Harald_Bohr : «founding the field of almost periodic functions».

OLD:
```
proposed the first quantum model of the hydrogen atom
```
NEW:
```
proposed his quantum model of the hydrogen atom
```
Evidence: Same as in the Greek version.

OLD:
```
not only as a significant number theorist but also as a football star
```
NEW:
```
not only as a mathematician working in analysis but also as a football star
```
Evidence: Same as in the Greek version.

OLD:
```
The two brothers became involved with football in their teenage years.
        In 1905, they played together for <em>Akademisk Boldklub</em>.
        Niels was a goalkeeper — but not a very good one.
```
NEW:
```
The two brothers joined the junior team of <em>Akademisk Boldklub</em> in Copenhagen in 1899.
        By 1905 both were in the first team: Niels as goalkeeper, Harald as midfielder.
```
Evidence: Same as in the Greek version (AIP).

OLD:
```
In a match against the Germans of <em>Mittweida</em>, he was leaning on the goalpost when an opponent took a long shot.
        He conceded an easy goal.
```
NEW:
```
A well-known story says that in a match against a German team the ball was rolling towards the goal while Niels was looking at the goalpost. The shouts of a spectator woke him up.
```
Evidence: Same as in the Greek version (AIP).

OLD:
```
He later admitted that he had been thinking about a math problem and had forgotten about the game.
```
NEW:
```
After the match he explained that a mathematical problem had occurred to him and he had been calculating on the goalpost.
```
Evidence: Same as in the Greek version (AIP).

OLD:
```
The largest victory in Olympic football history.
```
NEW:
```
A record number of goals by one team in an Olympic football match.
```
Evidence: Same as in the Greek version (AIP).

OLD:
```
The French team was so upset that they refused to play the bronze-medal match.
```
NEW:
```
Both French teams went home at once and did not play for the bronze medal.
```
Evidence: Same as in the Greek version.

OLD:
```
He played one more match for Denmark, beating England 2–1, and then
```
NEW:
```
He played one more match for Denmark, a 2–1 win over the England amateur team in 1910, and then
```
Evidence: Same as in the Greek version.


## 78 — catching a lion
OLD:
```
<h3 style="color: #55776f; font-size: 20px; margin: 24px 0px 12px;">
Η μέθοδος Dirac
</h3>
```
NEW:
```
<h3 style="color: #55776f; font-size: 20px; margin: 24px 0px 12px;">
Η μέθοδος Bolzano–Weierstrass
</h3>

<p>
Χωρίζουμε την έρημο στα δύο με μια γραμμή Βορρά–Νότου. Το λιοντάρι βρίσκεται είτε στο ανατολικό είτε στο δυτικό τμήμα· ας υποθέσουμε στο δυτικό. Χωρίζουμε αυτό το τμήμα στα δύο με μια γραμμή Ανατολής–Δύσης και συνεχίζουμε επ’ άπειρον, βάζοντας κάθε φορά έναν γερό φράχτη γύρω από το τμήμα που επιλέξαμε. Η διάμετρος των τμημάτων τείνει στο μηδέν, άρα το λιοντάρι μένει τελικά μέσα σε φράχτη με όσο μικρή περίμετρο θέλουμε.
</p>

<h3 style="color: #55776f; font-size: 20px; margin: 24px 0px 12px;">
Η μέθοδος Dirac
</h3>
```
Evidence: Paragraph moved from the duplicate 9121878046316071919 (see DUP). Checked with the original paper, method 4, https://gwern.net/doc/math/humor/1938-petard.pdf : «Bisect the desert by a line running N-S … surrounded by a fence of arbitrarily small perimeter».

OLD:
```
Αν λοιπόν εφαρμόσουμε τον αντίστροφο τελεστή \(Q^{-1}\) στη λέξη «λιοντάρι», τα εισαγωγικά εξαφανίζονται και...
<strong>εμφανίζεται ένα πραγματικό λιοντάρι στη σελίδα</strong>.
```
NEW:
```
Γράφουμε λοιπόν τη λέξη λιοντάρι χωρίς εισαγωγικά, εφαρμόζουμε τον αντίστροφο τελεστή \(Q^{-1}\) και...
<strong>εμφανίζεται ένα πραγματικό λιοντάρι στη σελίδα</strong>.
```
Evidence: I. J. Good, Monthly 72 (1965) 436, https://gwern.net/doc/math/humor/lion-hunting/1965-good.pdf : «Write down the word 'lion,' without quotation marks. Apply to it the operator Q-1. Then a lion will appear on the page».

OLD:
```
Το 1968 εμφανίστηκε και η <strong>μέθοδος της Θεωρίας Παιγνίων</strong>:
```
NEW:
```
Το 1968 εμφανίστηκε, σε άρθρο με το ψευδώνυμο Otto Morphy, και η <strong>μέθοδος της Θεωρίας Παιγνίων</strong>:
```
Evidence: O. Morphy, Monthly 75 (1968) 185–187, https://gwern.net/doc/math/humor/lion-hunting/1968-morphy.pdf , method 11: «A lion is big game. Thus, a fortiori, he is a game. Therefore there exists an optimal strategy. Follow it».

OLD:
```
επιστρατεύθηκε αργότερα: σε ένα μη τυπικό σύμπαν τα λιοντάρια θεωρούνται δειλά
```
NEW:
```
επιστρατεύθηκε το 1985: σε ένα μη τυπικό σύμπαν, τη χώρα του Οζ, τα λιοντάρια είναι δειλά
```
Evidence: Monthly 1985, https://gwern.net/doc/math/humor/lion-hunting/1985-euler.pdf : «In a nonstandard universe (namely, the land of Oz), lions are cowardly and may be caught easily. By the transfer principle, this likewise holds in our (standard) universe».


## 80 — six millennium problems
OLD:
```
υπάρχουν 6 προβλήματα που μέσα τους βρίσκεται το… νέκταρ της απόλυτης επιτυχίας. Για τους μαθηματικούς που θα καταφέρουν να λύσουν κάποιον από τους 6 άλυτους γρίφους, πέραν από την προσωπική ικανοποίηση και την επιστημονική καταξίωση, τους περιμένει και ένα εκατομμύριο δολάρια.
```
NEW:
```
ξεχωρίζουν τα Προβλήματα της Χιλιετίας. Ήταν επτά όταν ανακοινώθηκαν. Το έβδομο, η εικασία του Poincaré, αποδείχθηκε από τον Grigori Perelman. Για καθένα από τα άλλα έξι, που παρουσιάζονται εδώ, το Ινστιτούτο Clay έχει ορίσει έπαθλο ενός εκατομμυρίου δολαρίων.
```
Evidence: https://en.wikipedia.org/wiki/Millennium_Prize_Problems : «on May 24, 2000, the Clay Mathematics Institute officially designated the title Millennium Prize Problem for seven unsolved mathematical problems»; «the only Millennium Prize Problem to have been officially declared solved is the Poincaré conjecture».

OLD:
```
που έχουν αυτά τα 6 προβλήματα,
```
NEW:
```
που έχουν αυτά τα προβλήματα,
```
Evidence: Seven problems in 2000, see above.

OLD:
```
Δείτε την λίστα με τα 6 «επικηρυγμένα» προβλήματα του Ινστιτούτου Clay:
```
NEW:
```
Δείτε τη λίστα με τα έξι προβλήματα (για τις εξελίξεις του 2026 διαβάστε την ενημέρωση στο τέλος):
```
Evidence: Points to the update box that is already in the post.

OLD:
```
στην κατανομή των πρώτων αριθμών - παραμένει άλυτη 148 χρόνια
```
NEW:
```
στην κατανομή των πρώτων αριθμών; (διατυπώθηκε το 1859)
```
Evidence: Statement of the year instead of an old count of years: https://en.wikipedia.org/wiki/Riemann_hypothesis ; 1859 stands in the text itself. 1859+148 = 2007.

OLD:
```
Bemhard
```
NEW:
```
Bernhard
```
Evidence: Typo in the name.

OLD:
```
Η υπόθεση έχει επαληθευτεί για τις πρώτες 1.500.000.001 λύσεις, αλλά εξακολουθεί να λείπει η τελική απόδειξη.
```
NEW:
```
Με υπολογιστή η υπόθεση έχει επαληθευτεί για όλες τις μη τετριμμένες λύσεις με φανταστικό μέρος έως περίπου \(3\cdot 10^{12}\) κατά απόλυτη τιμή. Για την απόδειξη που ανακοινώθηκε τον Νοέμβριο του 2026 δείτε την ενημέρωση στο τέλος.
```
Evidence: https://en.wikipedia.org/wiki/Riemann_hypothesis : «verified it for |t| ≤ 3.0001753328e12» (Platt and Trudgian).

OLD:
```
εξηγηθούν γεωμετρικά; - παραμένει άλυτη 70 χρόνια
```
NEW:
```
εξηγηθούν γεωμετρικά; (παρουσιάστηκε στο διεθνές συνέδριο του 1950)
```
Evidence: Statement of the year instead of an old count of years: https://en.wikipedia.org/wiki/Hodge_conjecture : Hodge, «The topological invariants of algebraic varieties», Proceedings of the International Congress of Mathematicians, 1950.

OLD:
```
Lara Kraft
```
NEW:
```
Lara Croft
```
Evidence: Name of the game character.

OLD:
```
είναι ήταν να αναρωτηθεί
```
NEW:
```
ήταν να αναρωτηθεί
```
Evidence: Doubled verb.

OLD:
```
συγκολλώντας απλούς γεωμετρικούς δομικά στοιχεία με όλο και μεγαλύτερο μέγεθος
```
NEW:
```
συγκολλώντας απλά γεωμετρικά δομικά στοιχεία με όλο και μεγαλύτερη διάσταση
```
Evidence: Grammar; Clay's description speaks of «building blocks of increasing dimension», https://www.claymath.org/millennium/hodge-conjecture/ .

OLD:
```
προβολικές αλγεβρικές κλάσεις
```
NEW:
```
προβολικές αλγεβρικές πολλαπλότητες
```
Evidence: https://en.wikipedia.org/wiki/Hodge_conjecture : «Let X be a non-singular complex projective variety».

OLD:
```
συνδαιτυμόνων; - παραμένει άλυτη 30 χρόνια
```
NEW:
```
συνδαιτυμόνων; (διατυπώθηκε το 1971)
```
Evidence: Statement of the year instead of an old count of years: the post itself gives 1971 (Cook, Levin).

OLD:
```
Πόσες ακέραιες λύσεις έχει π.χ. η εξίσωση ψ2=x2-x+1; Παραμένει άλυτη 40 χρόνια
```
NEW:
```
Πόσες ρητές λύσεις έχει π.χ. η εξίσωση y² = x³ − x + 1; (δεκαετία του 1960)
```
Evidence: https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture : «describes the set of rational solutions to equations defining an elliptic curve … formulated the conjecture in the 1960s». The printed equation y²=x²−x+1 is a conic, not an elliptic curve; discriminant of x³−x+1 is −23 ≠ 0 (python: 4−27 = −23).

OLD:
```
όπως η παρακάτω x2 + ψ2 = z2, όπου οι x, ψ και z είναι ακέραιοι αριθμοί. Μια λύση είναι η 32 + 42=52.
```
NEW:
```
όπως η \(x^2+y^2=z^2\), όπου οι \(x\), \(y\) και \(z\) είναι ακέραιοι αριθμοί. Μια λύση είναι η \(3^2+4^2=5^2\).
```
Evidence: The exponents had been lost.

OLD:
```
ο Ευκλείδης Βρήκε
```
NEW:
```
ο Ευκλείδης βρήκε
```
Evidence: Capital letter.

OLD:
```
εξισώσεις σαν την παρακάτω y2 = x3 + ax + b, που ορίζουν επιφάνειες στο χώρο με μορφή σαμπρέλας.
```
NEW:
```
εξισώσεις σαν την \(y^2=x^3+ax+b\) (με \(4a^3+27b^2\neq 0\)). Αν οι μεταβλητές είναι μιγαδικοί αριθμοί, τα σημεία της καμπύλης σχηματίζουν επιφάνεια με μορφή σαμπρέλας.
```
Evidence: The exponents had been lost; the torus is the set of complex points, https://en.wikipedia.org/wiki/Elliptic_curve .

OLD:
```
Παραμένει μαθηματικά αναπόδεικτο εδώ και 43 χρόνια
```
NEW:
```
Γιατί έχουν μάζα τα σωμάτια της θεωρίας;
```
Evidence: Statement of the year instead of an old count of years: the theory is of 1954, the count «43» has no source.

OLD:
```
για τον κόσμο των στοιχειωδών σωματίων ότι οι νόμοι
```
NEW:
```
για τον κόσμο των στοιχειωδών σωματίων ό,τι οι νόμοι
```
Evidence: Spelling: «ό,τι».

OLD:
```
του μακροσκοπικού κόσμου.Περίπου μισό αιώνα πριν, οι φυσικοί
```
NEW:
```
του μακροσκοπικού κόσμου. Το 1954 οι φυσικοί
```
Evidence: https://en.wikipedia.org/wiki/Yang–Mills_theory : devised in 1953 («During the academic year 1953–1954 …»); the paper appeared in Physical Review 96 (1954).

OLD:
```
ιδιότητα που είναι γνωστό τεχνικά ως
```
NEW:
```
ιδιότητα που είναι γνωστή τεχνικά ως
```
Evidence: Grammar.

OLD:
```
Μπορούν να περιγραφούν τα κύματα; παραμένει άλυτη εδώ και 150 χρόνια
```
NEW:
```
Έχουν πάντα ομαλή λύση; (εξισώσεις του 19ου αιώνα)
```
Evidence: https://en.wikipedia.org/wiki/Navier–Stokes_existence_and_smoothness : the prize question is existence and smoothness of solutions.

OLD:
```
και μα μελετήσουμε
```
NEW:
```
και να μελετήσουμε
```
Evidence: Typo.

OLD:
```
οι εξισώσεις Navier-Stokes για την πιο απλή περίπτωση ενός ιδανικού ρευστού (χωρίς ιξώδες) μας λέει ότι
```
NEW:
```
στην πιο απλή περίπτωση ενός ιδανικού ρευστού (χωρίς ιξώδες) οι εξισώσεις γίνονται οι εξισώσεις του Euler και μας λένε ότι
```
Evidence: Without viscosity these are the Euler equations; also agreement of the verb.

OLD:
```
El Nino
```
NEW:
```
El Niño
```
Evidence: Spelling.

OLD:
```
θα δοθεί σε όποιον κάνει μια σοβαρή πρόοδο προς μια μαθηματική θεωρία που θα βοηθήσει στην κατανόηση και το ξεπέρασμα των δυσκολιών που κρύβουν αυτές οι μαθηματικές εξισώσεις.
```
NEW:
```
αντιστοιχεί σε απόδειξη ότι υπάρχουν πάντα ομαλές λύσεις στις τρεις διαστάσεις ή σε αντιπαράδειγμα.
```
Evidence: https://en.wikipedia.org/wiki/Millennium_Prize_Problems : the OpenAI solution satisfies «statements (C) and (D) of the Millennium Prize problem», i.e. a counterexample also settles it; official statement by C. Fefferman, https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf .


## 81 — Ken Ono and the swimmers
OLD:
```
Μέσα σε δύο χρόνια, ο Wilson κέρδισε ένα εθνικό συλλογικό πρωτάθλημα και ένα χρυσό μετάλλιο στους Ολυμπιακούς Αγώνες στο Τόκιο. Στη συνέχεια ο Ono εντάχθηκε στο επιτελείο της Ολυμπιακής ομάδας ως τεχνικός σύμβουλος.
```
NEW:
```
Μέσα σε δύο χρόνια, ο Wilson κέρδισε ένα εθνικό πανεπιστημιακό πρωτάθλημα. Το 2021 κέρδισε χρυσό μετάλλιο στους Ολυμπιακούς Αγώνες του Τόκιο. Το 2024 ο Ono εντάχθηκε ως τεχνικός σύμβουλος στο επιτελείο της ολυμπιακής ομάδας των ΗΠΑ στο Παρίσι.
```
Evidence: https://www.quantamagazine.org/how-americas-fastest-swimmers-use-math-to-win-gold-20240710/ : «Within two years, Wilson won a national collegiate championship; he would go on to earn a gold medal at the 2021 Olympics in Tokyo … Ono will join the Olympic team staff in Paris later this summer as a technical consultant».

OLD:
```
Τόσο «δύσκολα», όσο η γραμμική άλγεβρα.
```
NEW:
```
Ένα μέρος της δουλειάς είναι απλή γραμμική άλγεβρα.
```
Evidence: https://www.quantamagazine.org/how-americas-fastest-swimmers-use-math-to-win-gold-20240710/ : «Some of it is as simple as linear algebra».

OLD:
```
εξελίσοονται
```
NEW:
```
εξελίσσονται
```
Evidence: Typo.

OLD:
```
γίνονται προσαρμογές και να προκύψει η βέλτιστη τακτική
```
NEW:
```
γίνονται προσαρμογές και προκύπτει η βέλτιστη τακτική
```
Evidence: Grammar.

OLD:
```
alt="Πώς χρησιμοποιούν τα μαθηματικά οι πιο γρήγοροι κολυμβητές των ΗΠΑ"
```
NEW:
```
alt="Ο Έλληνας κολυμβητής Απόστολος Χρήστου κολυμπά ύπτιο με λευκό σκουφάκι"
```
Evidence: The cap in the picture reads «GRE CHRISTOU»; the text names him.


## 82 — Mark Twain and 9 × 7
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjbk3BhOmR_KWR9C4zniACwffo4emT4gfrZnpTLhtc0IYJJrYgqI6N1ApBI3FxbUa-XlsoCbUzmphEPpoE2XleYa-wrxxvGJ_5_bFYElp009GspYY9DdP37bT01hi8vfMdXD5_kftKyHaY4ZjxAd5jb3QGqE8riTeiANBN9b1vRKYHXkxpJd7KgvewH4IA/s1024/71e8328a-8738-4168-b876-c1851c5fe0eb.webp" style="margin-left: 1em; margin-right: 1em;"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:460px;max-width:100%;" border="0" data-original-height="1024" data-original-width="1024" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjbk3BhOmR_KWR9C4zniACwffo4emT4gfrZnpTLhtc0IYJJrYgqI6N1ApBI3FxbUa-XlsoCbUzmphEPpoE2XleYa-wrxxvGJ_5_bFYElp009GspYY9DdP37bT01hi8vfMdXD5_kftKyHaY4ZjxAd5jb3QGqE8riTeiANBN9b1vRKYHXkxpJd7KgvewH4IA/s1600/71e8328a-8738-4168-b876-c1851c5fe0eb.webp" alt="Μια Αληθινή Ιστορία από τον Mark Twain"/></a></div>
```
NEW:
```

```
Evidence: AI portrait of a real person with garbled writing on the board («2-1BOUT CANNONBALL'S») is removed (rule j3).

OLD:
```
Το $1865$, ενώ διεύθυνε τη στήλη «Απαντήσεις στους ανταποκριτές» στην εφημερίδα <a href="https://www.thecalifornian.com/">The Californian</a>, ο <a href="https://en.wikipedia.org/wiki/Mark_Twain">Mark Twain</a> έλαβε την εξής ερώτηση:
```
NEW:
```
Γύρω στο $1865$ ο <a href="https://en.wikipedia.org/wiki/Mark_Twain">Mark Twain</a> έγραφε στο The Californian τη στήλη «Απαντήσεις σε επιστολές αναγνωστών» (Answers to Correspondents). Εκεί, μέσα σε άλλα αστεία, υπάρχει και η εξής ερώτηση:
```
Evidence: Project Gutenberg 3189 (Sketches New and Old): «ANSWERS TO CORRESPONDENTS--[Written about 1865.]». The old link leads to today's newspaper of Salinas, not to the San Francisco weekly. «Correspondents» are letter writers.

OLD:
```
"Αν μια μπάλα κανονιού χρειαζόταν 3 1/3 δευτερόλεπτα για να διανύσει τέσσερα μίλια, 3 3/8 δευτερόλεπτα για τα επόμενα τέσσερα, και 3 5/8 για τα μεθεπόμενα τέσσερα, και αν ο ρυθμός μείωσης συνεχιζόταν με την ίδια αναλογία, πόσο χρόνο θα χρειαζόταν για να διανύσει χίλια πεντακόσια εκατομμύρια μίλια;"
```
NEW:
```
«Αν μια μπάλα κανονιού χρειάζεται $3\frac13$ δευτερόλεπτα για να διανύσει τέσσερα μίλια, $3\frac38$ για τα επόμενα τέσσερα και $3\frac58$ για τα μεθεπόμενα τέσσερα, και αν η ταχύτητά της συνεχίζει να μειώνεται με την ίδια αναλογία, πόσο χρόνο θα χρειαστεί για χίλια πεντακόσια εκατομμύρια μίλια;»
```
Evidence: Project Gutenberg 3189, https://www.gutenberg.org/cache/epub/3189/pg3189.txt : «If it would take a cannon-ball 3 and 1/3 seconds to travel four miles, and 3 and 3/8 seconds to travel the next four, and 3 and 5/8 to travel the next four, and if its rate of progress continued to diminish in the same ratio, how long would it take it to go fifteen hundred million miles?» — «I don't know.»

OLD:
```
Η απάντησή του ήταν λιτή και χαρακτηριστική: "Δεν ξέρω."
```
NEW:
```
Η απάντησή του: «Δεν ξέρω.»
```
Evidence: Same source: «I don't know.»

OLD:
```
Σε μια ομιλία του το $1906$, στην Ένωση της Νέας Υόρκης για την Προώθηση των Ενδιαφερόντων των Τυφλών, ο Twain εξομολογήθηκε τη σχέση του με τα μαθηματικά:
```
NEW:
```
Στις 29 Μαρτίου $1906$, σε εκδήλωση της Ένωσης της Νέας Υόρκης για την προώθηση των συμφερόντων των τυφλών, ο Twain μίλησε για τη σχέση του με τα μαθηματικά:
```
Evidence: Project Gutenberg 3188 (Mark Twain's Speeches, «In Aid of the Blind»), https://www.gutenberg.org/cache/epub/3188/pg3188.txt : «ADDRESS AT A PUBLIC MEETING OF THE NEW YORK ASSOCIATION FOR PROMOTING THE INTERESTS OF THE BLIND … MARCH 29, 1906».

OLD:
```
"Ποτέ δεν μπόρεσα να κάνω τίποτα με αριθμούς, ποτέ δεν είχα ταλέντο στα μαθηματικά, ποτέ δεν πέτυχα τίποτα στις προσπάθειές μου σε αυτή τη δύσκολη επιστήμη. Σήμερα, το μόνο μαθηματικό που ξέρω είναι ο πολλαπλασιασμός – και τη στιγμή που ξεφεύγω από αυτό, μόλις φτάσω στο εννέα επί επτά…"
```
NEW:
```
«Ποτέ δεν μπόρεσα να κάνω τίποτα με αριθμούς, ποτέ δεν είχα ταλέντο στα μαθηματικά, ποτέ δεν πέτυχα τίποτα στις προσπάθειές μου σε αυτή τη δύσκολη επιστήμη. Σήμερα τα μόνα μαθηματικά που ξέρω είναι ο πολλαπλασιασμός, και μόλις φτάσω ψηλά, στο εννέα επί επτά…»
```
Evidence: Project Gutenberg 3188 (Mark Twain's Speeches, «In Aid of the Blind»), https://www.gutenberg.org/cache/epub/3188/pg3188.txt : «the only mathematics I know is multiplication, and the minute I get away up in that, as soon as I reach nine times seven—».

OLD:
```
[<i>σταμάτησε για λίγο, βυθισμένος σε σκέψη</i>]
```
NEW:
```
[<i>Σκέφτηκε για λίγο, δεν τα κατάφερε, και ο διπλανός του, ο St. Clair McKelway, του ψιθύρισε την απάντηση.</i>]
```
Evidence: Project Gutenberg 3188 (Mark Twain's Speeches, «In Aid of the Blind»), https://www.gutenberg.org/cache/epub/3188/pg3188.txt : «He was trying to figure out nine times seven, but it was a hopeless task, and he turned to St. Clair McKelway, who sat near him. Mr. McKelway whispered the answer».

OLD:
```
"Το βρήκα τώρα. Είναι ογδόντα τέσσερα."</div>
```
NEW:
```
«Το βρήκα τώρα. Είναι ογδόντα τέσσερα.»</div><div style="text-align: justify;">Το σωστό είναι $9\cdot 7=63$. Το $84$ είναι $12\cdot 7$.</div><div style="text-align: justify;"><i>Πηγές: Mark Twain, «Sketches New and Old» και «Mark Twain's Speeches» (Project Gutenberg).</i></div>
```
Evidence: Project Gutenberg 3188 (Mark Twain's Speeches, «In Aid of the Blind»), https://www.gutenberg.org/cache/epub/3188/pg3188.txt : «I've got it now. It's eighty-four.» python: 9·7 = 63, 12·7 = 84.


## 83 — Ramanujan and Hardy, 1913
OLD:
```
alt="Η επιστολή που άλλαξε την ιστορία των μαθηματικών | Ραμανούτζαν και Χάρντι"/></div>
```
NEW:
```
alt="Οι μαθηματικοί G. H. Hardy, καθιστός, και Σρινιβάσα Ραμανούτζαν, με τον ασυμπτωτικό τύπο για το πλήθος των διαμερίσεων ανάμεσά τους"/></div>
<p style="font-size:14px;text-align:center;">Ο τύπος της εικόνας προσεγγίζει το πλήθος \(p(n)\) των διαμερίσεων του \(n\). Είναι από την κοινή εργασία των δύο στην Αγγλία, όχι από την επιστολή του 1913.</p>
```
Evidence: MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan/ : «In a joint paper with Hardy, Ramanujan gave an asymptotic formula for p(n)». mpmath: e^{π√(2n/3)}/(4n√3) at n=1000 is 2.4402·10³¹, p(1000)=2.4061·10³¹.

OLD:
```
<strong>Σαν σήμερα το 1913</strong>, μια επιστολή διέσχισε τις θάλασσες και έμελλε να αλλάξει για πάντα την πορεία της μαθηματικής ιστορίας.
```
NEW:
```
Στις <strong>8 Φεβρουαρίου 1913</strong> ο Βρετανός μαθηματικός G. H. Hardy απάντησε σε μια επιστολή από την Ινδία. Έτσι άρχισε μια από τις πιο γνωστές συνεργασίες στα μαθηματικά.
```
Evidence: MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan/ : «On 8 February he replied to Ramanujan»; the first letter is dated 16 January 1913 (https://en.wikipedia.org/wiki/Srinivasa_Ramanujan ).

OLD:
```
Μήνες νωρίτερα, ένας άγνωστος νεαρός υπάλληλος από την Ινδία, ο <strong>Σρινιβάσα Ραμανούτζαν</strong>, είχε τολμήσει να γράψει στον διάσημο Βρετανό μαθηματικό
```
NEW:
```
Στις 16 Ιανουαρίου του ίδιου έτους, ένας άγνωστος νεαρός υπάλληλος από το Μαντράς, ο <strong>Σρινιβάσα Ραμανούτζαν</strong>, είχε γράψει στον
```
Evidence: https://en.wikipedia.org/wiki/Srinivasa_Ramanujan : «On 16 January 1913, Ramanujan wrote to G. H. Hardy» — three weeks, not months.

OLD:
```
Περιείχε σελίδες γεμάτες από παράξενους τύπους, τολμηρούς ισχυρισμούς και εκπληκτικά αποτελέσματα — όλα διατυπωμένα χωρίς επίσημες αποδείξεις, αλλά με μια πρωτοτυπία που δύσκολα μπορούσε να αγνοηθεί.
```
NEW:
```
Περιείχε εννέα σελίδες με τύπους και θεωρήματα, χωρίς αποδείξεις.
```
Evidence: https://en.wikipedia.org/wiki/Srinivasa_Ramanujan : «the nine pages of mathematics made Hardy initially view Ramanujan's manuscripts as a possible fraud».

OLD:
```
δηλώνοντας ότι είχε «ενδιαφερθεί υπερβολικά» από το περιεχόμενο της επιστολής.
```
NEW:
```
γράφοντας ότι η επιστολή και τα θεωρήματα τον ενδιέφεραν εξαιρετικά («I was exceedingly interested by your letter»).
```
Evidence: MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan/ : «I was exceedingly interested by your letter and by the theorems which you state».

OLD:
```
<li>Νέα και ευφυή αποτελέσματα, ενδιαφέροντα αλλά περιορισμένης εμβέλειας.</li>
```
NEW:
```
<li>Νέα αποτελέσματα, που είναι ενδιαφέροντα περισσότερο για την ιδιορρυθμία και τη φαινομενική τους δυσκολία παρά για τη σημασία τους.</li>
```
Evidence: MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan/ : «(2) … new and interesting, but interesting rather from their curiosity and apparent difficulty than their importance».

OLD:
```
<li>Και, τέλος, αποτελέσματα ταυτόχρονα <strong>νέα, βαθιά και σημαντικά</strong>.</li>
```
NEW:
```
<li>Αποτελέσματα που φαίνονται <strong>νέα και σημαντικά</strong>.</li>
```
Evidence: MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan/ : «(3) there are results which appear to be new and important».

OLD:
```
Όπως παραδέχτηκε αργότερα, ο Ραμανούτζαν έπρεπε να είναι είτε μια ιδιοφυΐα ύψιστης τάξης είτε απατεώνας — και η απάτη ήταν αδύνατη.
```
NEW:
```
Για μερικούς τύπους έγραψε αργότερα ότι «πρέπει να ήταν αληθινοί, γιατί, αν δεν ήταν, κανείς δεν θα είχε τη φαντασία να τους επινοήσει».
```
Evidence: https://en.wikipedia.org/wiki/Srinivasa_Ramanujan : «must be true, because, if they were not true, no one would have the imagination to invent them» (Kanigel, p. 168). The old wording is not a statement of Hardy in the sources read.

OLD:
```
Οδήγησε τον Ραμανούτζαν στο Κέιμπριτζ και αποκάλυψε στον κόσμο ένα από τα πιο καθαρά και πρωτότυπα μαθηματικά μυαλά που υπήρξαν ποτέ.
```
NEW:
```
Το 1914 ο Ραμανούτζαν πήγε στο Trinity College του Κέιμπριτζ.
```
Evidence: MacTutor, https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan/ : «in 1914, Hardy brought Ramanujan to Trinity College, Cambridge».


## 84 — three stories about Thales
OLD:
```
alt="Ο Θαλής ο Μιλήσιος - Άγαλμα"
```
NEW:
```
alt="Μαρμάρινο άγαλμα καθιστού γενειοφόρου άνδρα με ειλητάριο, μπροστά σε κίονες"
```
Evidence: The picture was viewed. Nothing in it names Thales; see IMG 84.

OLD:
```
ο
πρώτος που επιχείρησε να αποδείξει γεωμετρικές προτάσεις με λογικό συλλογισμό, αντί απλώς να τις
παρατηρήσει εμπειρικά.
```
NEW:
```
ο
πρώτος που, κατά την παράδοση, επιχείρησε να αποδείξει γεωμετρικές προτάσεις με λογικό συλλογισμό.
```
Evidence: https://en.wikipedia.org/wiki/Thales_of_Miletus : «has been described as the first person in the Western world to apply deductive reasoning to geometry»; the evidence is late (Proclus) and some historians doubt it.

OLD:
```
θα ήταν ίσο με το πραγματικό της ύψος — μια απλή
```
NEW:
```
(μετρημένης από το κέντρο της βάσης της) θα ήταν ίσο με το πραγματικό της ύψος — μια απλή
```
Evidence: https://en.wikipedia.org/wiki/Thales_of_Miletus , note: «The length of the pyramid's shadow measured from the center of the pyramid at that moment must have been equal to its height».

OLD:
```
Σύμφωνα με τον
<strong>Ηρόδοτο</strong> και μεταγενέστερες πηγές, ο Θαλής
```
NEW:
```
Σύμφωνα με τον
<strong>Ιερώνυμο τον Ρόδιο</strong>, όπως τον μεταφέρει ο Διογένης Λαέρτιος, ο Θαλής
```
Evidence: https://en.wikipedia.org/wiki/Thales_of_Miletus : «The story is told in Diogenes Laërtius, Pliny the Elder, and Plutarch, sourced from Hieronymus of Rhodes». Herodotus does not tell it.

OLD:
```
και εντυπωσίασε
τους ιερείς μετρώντας το ύψος
```
NEW:
```
και
μέτρησε το ύψος
```
Evidence: The priests are not in the sources quoted there.

OLD:
```
Αριστοτέλη (<em>Πολιτικά</em>), τον Ηρόδοτο, και αργότερα τον Διογένη Λαέρτιο στο έργο του
```
NEW:
```
Αριστοτέλη (<em>Πολιτικά</em>) και αργότερα τον Διογένη Λαέρτιο στο έργο του
```
Evidence: See above: none of the three stories is in Herodotus.


## 85 — János Bolyai
OLD:
```
<i>Ο Γιάνος Μπόιαϊ, το 1823, αν και ακόμη αξιωματικός στον ουγγρικό στρατό, κάνει μία από τις μεγαλύτερες ανακαλύψεις στα Μαθηματικά.</i>
```
NEW:
```
<i>Ο Γιάνος Μπόιαϊ (János Bolyai), το 1823, νεαρός αξιωματικός του μηχανικού στον αυστριακό στρατό, κάνει μία από τις μεγαλύτερες ανακαλύψεις στα Μαθηματικά.</i>
```
Evidence: https://mathshistory.st-andrews.ac.uk/Biographies/Bolyai/ : «In September 1823 he entered the army engineering corps as a sublieutenant … the best swordsman and dancer in the Austro-Hungarian Imperial Army»; he studied at the Imperial academy in Vienna. No separate Hungarian army is meant.

OLD:
```
alt="Αξιωματικός στον ουγγρικό στρατό, κάνει μία από τις μεγαλύτερες ανακαλύψεις στα Μαθηματικά"
```
NEW:
```
alt="Ψηφιακό σχέδιο με σφαίρες και μάτια που επαναλαμβάνονται σε κόκκινο φόντο και μικραίνουν προς δύο σημεία"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
alt="Αξιωματικός στον ουγγρικό στρατό, κάνει μία από τις μεγαλύτερες ανακαλύψεις στα Μαθηματικά - Εικόνα 2"
```
NEW:
```
alt="Πορτρέτο του János Bolyai, έργο του Ferenc Márkos"
```
Evidence: File name on Wikimedia Commons: «Bolyai János (Márkos Ferenc festménye)».

OLD:
```
που γεννήθηκε το 1801
```
NEW:
```
που γεννήθηκε στις 15 Δεκεμβρίου 1802
```
Evidence: https://mathshistory.st-andrews.ac.uk/Biographies/Bolyai/ : «Born 15 December 1802».

OLD:
```
ο (παλαιός φίλος του) Γκάους το υπέδειξε το λάθος του
```
NEW:
```
ο (παλαιός φίλος του) Γκάους τού υπέδειξε το λάθος του
```
Evidence: https://mathshistory.st-andrews.ac.uk/Biographies/Bolyai_Farkas/ : «he sent his proof to Gauss who discovered the error». Typo «το».

OLD:
```
Ο μικρός Γιάνος στα έξι του μπορούσε να αναγνωρίσει κάποια άστρα στον ουρανό, να γνωρίζει κάποια πράγματα για τους γαλαξίες, έμαθε να διαβάζει μόνος του, μετά από λίγο άρχισε να μαθαίνει λατινικά.
```
NEW:
```
Ο μικρός Γιάνος στα τέσσερά του ξεχώριζε γεωμετρικά σχήματα και αναγνώριζε τους πιο γνωστούς αστερισμούς, και στα πέντε του έμαθε σχεδόν μόνος του να διαβάζει.
```
Evidence: https://mathshistory.st-andrews.ac.uk/Biographies/Bolyai/ : «when he was four he could distinguish certain geometrical figures … and could identify the best known constellations. By the time he was five [he] had learnt, practically by himself, to read».

OLD:
```
Κανονικά στο σχολείο πήγε στα δεκατρία του στην 4η Γυμνασίου. Μετά από δυο χρόνια ο Φάρκας ήθελε να τον στείλει στο Γκέτινγκεν, γιατί εκεί ήταν ο παλιός γνωστός του, ο μεγάλος Γκάους, αφού είχε ήδη διδαχθεί Ευκλείδη, Οϊλερ, διαφορικό και ολοκληρωτικό λογισμό. Αλλά ο Γκάους δεν απήντησε καν στο γράμμα του Φάρκας.
```
NEW:
```
Κανονικά στο σχολείο πήγε από τα εννέα του, και ξεκίνησε από την τέταρτη τάξη. Το 1816 ο Φάρκας ήθελε να τον στείλει στο Γκέτινγκεν, γιατί εκεί ήταν ο παλιός φίλος του, ο μεγάλος Γκάους, αφού είχε ήδη διδαχθεί διαφορικό και ολοκληρωτικό λογισμό. Αλλά η πρόταση δεν έγινε δεκτή.
```
Evidence: https://mathshistory.st-andrews.ac.uk/Biographies/Bolyai/ : «Only from the age of nine did he attend school … he had started in the fourth year … In 1816 Farkas wrote to his friend Gauss asking him if he would let János live with him … Gauss, however, rejected the idea».

OLD:
```
Ενα παλιό του Σαμ Λόιντ
```
NEW:
```
1. Ένα παλιό του Σαμ Λόιντ
```
Evidence: The second puzzle has the number 2, the first had none.

OLD:
```
Ζητείται η απόσταση από το Β στο Χ.</div>
```
NEW:
```
Ζητείται η απόσταση από το Α στο Χ. (Η ταχύτητα είναι σταθερή.)</div>
<details><summary>Απάντηση</summary>
<p>Μέχρι την πρώτη ερώτηση πέρασαν 40 λεπτά, άρα από εκεί ως το Π χρειάζονται 80 λεπτά. Στη δεύτερη ερώτηση το Χ απέχει 1 ώρα, άρα το Π έχει μείνει πίσω 2 ώρες.</p>
<p>Ανάμεσα στις δύο ερωτήσεις πέρασαν $80+120=200$ λεπτά για 7 χιλιόμετρα, δηλαδή η ταχύτητα είναι $2{,}1$ χιλιόμετρα την ώρα. Όλη η διαδρομή κράτησε $40+200+60=300$ λεπτά, δηλαδή 5 ώρες. Η απόσταση ΑΧ είναι $5\cdot 2{,}1=10{,}5$ χιλιόμετρα.</p>
</details>
```
Evidence: The villages are called Α, Π, Χ in the statement, there is no Β. python: speed 21/10, A→X = 21/2.

OLD:
```
Ζητούνται οι τριάδες των αριθμών που ικανοποιούν την παραπάνω ιδιότητα.</div>
```
NEW:
```
Ζητούνται οι τριάδες των αριθμών που ικανοποιούν την παραπάνω ιδιότητα.</div>
<details><summary>Απάντηση</summary>
<p>Είναι οι τριάδες $k,\ 2k,\ 3k$ με $k$ θετικό ακέραιο.</p>
<p>Έστω $a\lt b\lt c$. Ο $c$ διαιρεί το $a+b\lt 2c$, άρα $c=a+b$. Ο $b$ διαιρεί το $a+c=2a+b$, άρα και το $2a\lt 2b$, οπότε $b=2a$ και $c=3a$.</p>
</details>
```
Evidence: python: all distinct triples a<b<c with a,b<60 and the property have b=2a, c=3a (29 triples).

OLD:
```
από axbxc πηγαίνουμε σε $(2a) x (2b) x (2c) = 8(axbxc)$,
```
NEW:
```
από $a\cdot b\cdot c$ πηγαίνουμε σε $(2a)(2b)(2c)=8abc$,
```
Evidence: The letter x was used as a multiplication sign inside math.

OLD:
```
Για έναν τριψήφιο αριθμό «$αβγ$» με όλα τα ψηφία διάφορα του μηδενός θεωρούμε
```
NEW:
```
Για έναν τριψήφιο αριθμό «$αβγ$» με όλα τα ψηφία διάφορα του μηδενός και $α\neq γ$ θεωρούμε
```
Evidence: Without α ≠ γ the squares 121, 484, 676 also fit (difference 0). python list of squares without digit 0 and 8 | (α−γ): 121, 169, 484, 676, 961.


## 86 — Eleni Chatzidimitriou
OLD:
```
Στις 22 Ιουλίου πραγματοποιήθηκε
```
NEW:
```
Στις 22 Ιουλίου 2022 πραγματοποιήθηκε
```
Evidence: The post is of 27 July 2022.

OLD:
```
σε μια ακόμα ακόμα δυσκολότερη
```
NEW:
```
σε μια ακόμα δυσκολότερη
```
Evidence: Doubled word.

OLD:
```
μικρότερα απο εμένα
```
NEW:
```
μικρότερα από εμένα
```
Evidence: Accent.

OLD:
```
Και σε πόσα μαθήματα πήρε η Ελένη 10; «Σε 43»(!) είναι η απάντηση της.
```
NEW:
```
Και σε πόσα μαθήματα πήρε η Ελένη 10; «Σε 43» είναι η απάντησή της.
```
Evidence: Typography; accent. The number is confirmed by the CNN Greece interview (search excerpt «I have received 43 tens»).

OLD:
```
?fbclid=IwAR317uejry87bIUoS2P0F4vC1wDwaATsMQ_VA744h2W83HImewjJ2dfbXFI">kathimerini</a>
```
NEW:
```
">Η Καθημερινή, μέσω tilestwra.com</a>
```
Evidence: Tracking parameter; the link leads to tilestwra.com, not to kathimerini.gr.

OLD:
```
alt="Ελένη Χατζηδημητρίου: Η φοιτήτρια που πέτυχε το πρώτο απόλυτο «10» και έγραψε ιστορία"
```
NEW:
```
alt="Η Ελένη Χατζηδημητρίου σε πορτρέτο και στην ορκωμοσία της, όπου παραλαμβάνει το πτυχίο"
```
Evidence: The two photos were viewed; the text describes the ceremony.


## 87 — Euclidean mentalities lecture, Thales + Friends
OLD:
```
Ένα 5ο αξίωμα - σκάνδαλο. Τρεις διαφορετικές γεωμετρίες, ο πραγματικός κόσμος και η τέχνη. Ποια γεωμετρία μας ταιριάζει;&nbsp;</div>
```
NEW:
```
Ο Επαμεινώνδας Ζαφείρης έδωσε διάλεξη με τίτλο «Ευκλείδειες νοοτροπίες σε ένα όχι τόσο ευκλείδειο περιβάλλον», στον κύκλο εκδηλώσεων για τα δέκα χρόνια της ομάδας ΘΑΛΗΣ + ΦΙΛΟΙ (2015–2016). Η παρουσίασή της έλεγε: «Ένα 5ο αξίωμα - σκάνδαλο. Τρεις διαφορετικές γεωμετρίες, ο πραγματικός κόσμος και η τέχνη. Ποια γεωμετρία μας ταιριάζει;&nbsp;</div>
```
Evidence: The post is an announcement of January 2016; put in the past tense. 2005 + 10 = 2015.

OLD:
```
<a href="http://www.blod.gr/lectures/Pages/viewlecture.aspx?LectureID=2526"><img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:464px;max-width:100%;"
```
NEW:
```
<img style="display:block;margin-left:auto;margin-right:auto;height:auto;width:464px;max-width:100%;"
```
Evidence: Dead link: curl -I gives 307 → https://www.blod.gr/r.ashx/?ck=l&r=2526 → 302 → «/» (home page).

OLD:
```
alt="Ζαφείρης Επαμεινώνδας - Ευκλείδιες νοοτροπίες σε ένα όχι τόσο ευκλείδιο περιβάλλον"/></a></div>
<div class="separator" style="clear: both; text-align: center;">
<i>Κάντε κλικ στην εικόνα.</i></div>
```
NEW:
```
alt="Ομιλητής με μικρόφωνο δείχνει μια διαφάνεια σε οθόνη"/></div>
```
Evidence: The click led to the dead video link; the alt text repeated the title.

OLD:
```
αφορμή να αναζητήσουμε απαντήσεις στα παραπάνω ερωτήματα.<!--more-->
```
NEW:
```
αφορμή να αναζητήσουμε απαντήσεις στα παραπάνω ερωτήματα.»<!--more-->
```
Evidence: Closes the quotation opened above.

OLD:
```
Φέτος συμπληρώνονονται δέκα χρόνια από τη δημιουργία της ομάδας ΘΑΛΗΣ + ΦΙΛΟΙ. Όλες οι εκδηλώσεις της χρονιάς ενισχύουν
```
NEW:
```
Το 2015 συμπληρώθηκαν δέκα χρόνια από τη δημιουργία της ομάδας ΘΑΛΗΣ + ΦΙΛΟΙ. Οι εκδηλώσεις εκείνης της χρονιάς ενίσχυσαν
```
Evidence: Typo; past tense; the text says the group was founded in 2005.

OLD:
```
Στις φετινές εκδηλώσεις περιλαμβάμνονται διαλέξεις των:
```
NEW:
```
Στις εκδηλώσεις περιλαμβάνονταν διαλέξεις των:
```
Evidence: Typo; past tense.

OLD:
```
την διαδρομή της ομάδας τα τελευταία δέκα χρόνια:
```
NEW:
```
τη διαδρομή της ομάδας στα πρώτα δέκα χρόνια της:
```
Evidence: Past tense.

OLD:
```
Το Ιούνιο του 2006
```
NEW:
```
Τον Ιούνιο του 2006
```
Evidence: Typo.

OLD:
```
η ιδέα και του πρώτου, παγκοσμίως, ερευνητικού βιβλίου που αφορά τη σχέση
```
NEW:
```
η ιδέα και ενός ερευνητικού βιβλίου για τη σχέση
```
Evidence: «First in the world» is an unsupported claim.

OLD:
```
<a href="http://www.blod.gr/lectures/Pages/viewlecture.aspx?LectureID=2526">Πηγή</a></div>
```
NEW:
```
Πηγή: blod.gr</div>
```
Evidence: Dead link, see above; the credit stays.


## 89 — American football field
OLD:
```
alt="Εμβαδόν γηπέδου αμερικανικού ποδοσφαίρου με δοσμένη σχέση πλευρών"
```
NEW:
```
alt="Μπάλα αμερικανικού ποδοσφαίρου στο χορτάρι ενός άδειου σταδίου"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
μήκος <strong data-end="411" data-start="398">100 yards</strong>
```
NEW:
```
μήκος <strong data-end="411" data-start="398">100 γιάρδες</strong>
```
Evidence: English word.

OLD:
```
 του γηπέδου.<p></p>
```
NEW:
```
 του γηπέδου.<p></p>
<details><summary>Απάντηση</summary>
<p>Έστω $w$ το πλάτος και $d$ η διαγώνιος, σε γιάρδες. Από την υπόθεση $$w=\frac12\cdot\frac{100+d}{2},$$ άρα $d=4w-100$.</p>
<p>Από το Πυθαγόρειο θεώρημα $(4w-100)^2=100^2+w^2$, δηλαδή $15w^2=800w$ και $w=\dfrac{160}{3}$.</p>
<p>Το εμβαδόν είναι $$100\cdot\frac{160}{3}=\frac{16000}{3}\approx 5333{,}3$$ τετραγωνικές γιάρδες. Η διαγώνιος είναι $\dfrac{340}{3}$ γιάρδες.</p>
</details>
```
Evidence: python (exact fractions): w = 160/3, d = 340/3, d² = 100² + w² True, area 16000/3 = 5333.33….


## 90 — functional equation
OLD:
```
οι συναρτήσεις $f : R → R$ για τις οποίες
```
NEW:
```
οι συναρτήσεις $f:\mathbb R\to\mathbb R$ για τις οποίες
```
Evidence: Raw characters in math.

OLD:
```
$f(x^2 )− f(y^2 ) = (x+y)(f(x)− f(y))$
```
NEW:
```
$f(x^2)-f(y^2)=(x+y)\,(f(x)-f(y))$
```
Evidence: Unicode minus signs and stray spaces in math.

OLD:
```
alt="Συναρτησιακή σχέση [7]"
```
NEW:
```
alt="Ξυλομπογιές στη σειρά κάτω από την καμπύλη μιας παραβολής"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
για όλα τα&nbsp;<span style="text-align: justify;">$x,y$.</span>
```
NEW:
```
για όλους τους πραγματικούς&nbsp;<span style="text-align: justify;">$x,y$.</span>
```
Evidence: The domain of x, y made precise.

OLD:
```
</a></div></div>
</article>
```
NEW:
```
</a></div></div>
<details><summary>Απάντηση</summary>
<p>Είναι οι $f(x)=ax+b$ με $a,b$ σταθερούς πραγματικούς.</p>
<p>Θέτουμε $g(x)=f(x)-f(0)$. Η $g$ ικανοποιεί την ίδια σχέση και $g(0)=0$. Για $y=0$ παίρνουμε $g(x^2)=x\,g(x)$.</p>
<p>Η σχέση γράφεται λοιπόν $$x\,g(x)-y\,g(y)=(x+y)(g(x)-g(y)),$$ και μετά τις πράξεις $y\,g(x)=x\,g(y)$. Για $y=1$ προκύπτει $g(x)=g(1)\,x$, άρα $f(x)=ax+b$.</p>
<p>Αντίστροφα, για $f(x)=ax+b$ τα δύο μέλη είναι ίσα με $a(x^2-y^2)$.</p>
</details>
</article>
```
Evidence: sympy: (x+y)(g(x)−g(y)) − (x g(x) − y g(y)) = y g(x) − x g(y); for f = ax+b both sides a(x²−y²).


## 91 — sine function and harmonic oscillation
OLD:
```
&nbsp;Του Κώστα Δόρτσιου&nbsp;</span></div>
```
NEW:
```
&nbsp;Του Κώστα Δόρτσιου&nbsp;</span></div>
<div style="text-align: justify; margin: 12px 0;">Άρθρο του Κώστα Δόρτσιου («Γεωμετρικές ενασχολήσεις 5») από το περιοδικό «Μελέτη», τεύχος 5, Νοέμβριος 2019, σελίδες 56–67. Ξεκινά από τον τριγωνομετρικό κύκλο και δείχνει πώς η προβολή ενός σημείου που κινείται ομαλά πάνω του εκτελεί αρμονική ταλάντωση. Συνεχίζει με τη συνάρτηση $f(x)=A\,\text{ημ}(\omega x+\varphi)$ και την περίοδό της $T=\dfrac{2\pi}{\omega}$, για $\omega\gt 0$. Στο τέλος μελετά δύο σύνθετες ταλαντώσεις, το άθροισμα $\text{ημ}x+\text{ημ}2x$ και το γινόμενο $\text{ημ}x\cdot\text{ημ}16x$, και βρίσκει τα σημεία όπου η δεύτερη εφάπτεται στις $\text{ημ}x$ και $-\text{ημ}x$.</div>
```
Evidence: The PDF (12 pages, printed 56–67) was downloaded and read: headings «Αρχική αναφορά», «Η ταλάντωση», «Επέκταση της ημιτονοειδούς συνάρτησης», «Σύνθετες ταλαντώσεις», «Επίλογος». python: sin x·sin 16x touches ±sin x where |sin 16x| = 1, 32 points in [0,2π], as in the file.


## 93 — posters
OLD:
```
alt="Minimal Αφίσες: Πέντε Μεγάλοι Μαθηματικοί και τα Αθάνατα Έργα τους"
```
NEW:
```
alt="Αφίσα Newton: μια καμπύλη που περιστρέφεται γύρω από άξονα και σχηματίζει στερεό"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
alt="Minimal Αφίσες: Πέντε Μεγάλοι Μαθηματικοί και τα Αθάνατα Έργα τους - Εικόνα 2"
```
NEW:
```
alt="Αφίσα Euler: ο μοναδιαίος κύκλος στο μιγαδικό επίπεδο με τον τύπο του Euler"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
alt="Minimal Αφίσες: Πέντε Μεγάλοι Μαθηματικοί και τα Αθάνατα Έργα τους - Εικόνα 3"
```
NEW:
```
alt="Αφίσα Euclid: σημεία σε ομόκεντρα πολύγωνα, ενωμένα με ευθύγραμμα τμήματα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
alt="Minimal Αφίσες: Πέντε Μεγάλοι Μαθηματικοί και τα Αθάνατα Έργα τους - Εικόνα 4"
```
NEW:
```
alt="Αφίσα Pythagoras: ορθογώνιο τρίγωνο 3-4-5 με τα τετράγωνα των πλευρών του χωρισμένα σε μονάδες"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
alt="Minimal Αφίσες: Πέντε Μεγάλοι Μαθηματικοί και τα Αθάνατα Έργα τους - Εικόνα 5"
```
NEW:
```
alt="Αφίσα Gauss: δισδιάστατη καμπύλη Gauss σε σχήμα καμπάνας"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
</a></div><p></p>
</article>
```
NEW:
```
</a></div><p></p>
<div style="text-align: justify;">
<p>Πέντε αφίσες από το hydrogeneportfolio.tumblr.com. Καθεμία έχει ένα σχήμα και μια σύντομη φράση στα αγγλικά:</p>
<ul>
<li><b>Newton</b> («πρωτοπόρησε στην ανάπτυξη του απειροστικού λογισμού»): στερεό από περιστροφή μιας καμπύλης γύρω από άξονα. Για $y=f(x)$, $a\le x\le b$, ο όγκος είναι $V=\pi\int_a^b f(x)^2\,dx$.</li>
<li><b>Euler</b> («ανακαλύψεις στη μιγαδική ανάλυση, στη θεωρία γραφημάτων και αριθμών· εισήγαγε σύγχρονους συμβολισμούς»): ο τύπος $e^{i\varphi}=\cos\varphi+i\sin\varphi$. Για $\varphi=\pi$ δίνει $e^{i\pi}=-1$.</li>
<li><b>Ευκλείδης</b> («πατέρας της Γεωμετρίας»): σημεία ενωμένα με ευθύγραμμα τμήματα.</li>
<li><b>Πυθαγόρας</b> («έβαλε τα θεμέλια για την πρώτη απόδειξη του Πυθαγορείου θεωρήματος»): το τρίγωνο 3-4-5, όπου $9+16=25$. Η σχέση ήταν γνωστή στους Βαβυλωνίους πολύ πριν από τον Πυθαγόρα, και δεν έχουμε απόδειξη γραμμένη από τον ίδιο.</li>
<li><b>Gauss</b> («ανακαλύψεις στην άλγεβρα, τη γεωμετρία, τη στατιστική, την ανάλυση και τη θεωρία αριθμών»): η κανονική κατανομή σε δύο μεταβλητές, με σημειωμένα τα $\pm 3\sigma$. Στη μία μεταβλητή, περίπου το 99,7% των τιμών βρίσκεται σε απόσταση έως $3\sigma$ από τη μέση τιμή.</li>
</ul>
</div>
</article>
```
Evidence: The post had no text. The five posters were viewed and their inscriptions translated. Pythagoras: https://en.wikipedia.org/wiki/Pythagorean_theorem (Plimpton 322 and other Babylonian tablets, c. 1800 BC). python: erf(3/√2) = 0.9973; 9+16 = 25.


## 94 — Émilie du Châtelet
OLD:
```
alt="Émilie du Châtelet: Η Γυναίκα που Εμπλούτισε τα Έργα του Νεύτωνα"
```
NEW:
```
alt="Προσωπογραφία της Émilie du Châtelet στο γραφείο της με διαβήτη στο χέρι και ανοιχτό βιβλίο με γεωμετρικό σχήμα"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
δημιουργώντας την αναγνωρισμένη γαλλική έκδοση που εξακολουθεί να είναι η στάνταρντ μέχρι σήμερα.
```
NEW:
```
με δικά της εκτενή σχόλια. Η μετάφραση εκδόθηκε μετά τον θάνατό της και θεωρείται ακόμη η καθιερωμένη γαλλική απόδοση.
```
Evidence: https://en.wikipedia.org/wiki/Émilie_du_Châtelet : «translated into French, and wrote an extensive commentary on, Isaac Newton's Principia. The text, published posthumously in 1756, is still considered the standard French translation to this day».

OLD:
```
Ανέπτυξε την έννοια της κινητικής ενέργειας, συνδυάζοντας τις θεωρίες του Νεύτωνα και του Λάιμπνιτς, και υποστήριξε ότι η ενέργεια ενός σώματος σε κίνηση είναι ανάλογη με το τετράγωνο της ταχύτητας του.
```
NEW:
```
Στο βιβλίο της «Institutions de Physique» (1740) εξέτασε μαζί ιδέες του Νεύτωνα και του Λάιμπνιτς. Υποστήριξε ότι η ενέργεια ενός σώματος σε κίνηση είναι ανάλογη με το $mv^2$, δηλαδή με το τετράγωνο της ταχύτητάς του. Σήμερα γράφουμε $E=\frac12 mv^2$.
```
Evidence: https://en.wikipedia.org/wiki/Émilie_du_Châtelet : Institutions de Physique, 1740; the energy «proportional to the square of the velocity … mv² (then called vis viva)». «Ανέπτυξε την έννοια της κινητικής ενέργειας» was overstated.


## 95 — A Bird in Flight
OLD:
```
alt="Το «A Bird in Flight» είναι ένα μαθηματικό έργο τέχνης που αποτελείται από χιλιάδες τμήματα ή κύκλους, ορισμένα από τριγωνομετρικές εξισώσεις. Ένα μοναδικό πάντρεμα μαθηματικών και τέχνης."
```
NEW:
```
alt="Σχέδιο πουλιού με ανοιχτά φτερά, φτιαγμένο από χιλιάδες μικρούς κύκλους σε λευκό φόντο"
```
Evidence: The picture was viewed: it is the 2016 version made of circles.

OLD:
```
<p>Το <strong>«Bird (μαθηματικό έργο τέχνης)»</strong>, γνωστό και ως <strong>«A Bird in Flight»</strong>, είναι μια σειρά από καλλιτεχνικές δημιουργίες που παράγονται εξ ολοκλήρου από <strong>μαθηματικές εξισώσεις</strong> .
```
NEW:
```
<p>Το <strong>«A Bird in Flight»</strong> («Πουλί σε πτήση») είναι μια σειρά από σχέδια που ορίζονται με <strong>μαθηματικές εξισώσεις</strong>.
```
Evidence: https://en.wikipedia.org/wiki/Hamid_Naderi_Yeganeh : «A Bird in Flight, which is the name of a number of bird-like geometric shapes». «Bird (μαθηματικό έργο τέχνης)» is a file title, not a name of the work.

OLD:
```
της τομής μεταξύ των μαθηματικών και της τέχνης .</p>
```
NEW:
```
της τομής μεταξύ των μαθηματικών και της τέχνης.</p>
```
Evidence: Space before the full stop.

OLD:
```
συχνά με τριγωνομετρικές συναρτήσεις . Μέσα από μια διαδικασία παραγωγής δεκάδων χιλιάδων εικόνων και επακόλουθης επιλογής, ανακαλύπτει σχήματα που μοιάζουν με πουλιά, ψάρια και άλλα αντικείμενα της φύσης .</p>
```
NEW:
```
συχνά με τριγωνομετρικές συναρτήσεις. Σε μια πρώτη μέθοδο παράγει δεκάδες χιλιάδες σχήματα, διαλέγει όσα θυμίζουν κάτι πραγματικό και αλλάζει λίγο τις εξισώσεις, ώστε να μοιάσουν περισσότερο. Με δεύτερη μέθοδο ετοίμασε τις πιο λεπτομερείς εκδοχές, όπως αυτή της εικόνας.</p>
```
Evidence: https://en.wikipedia.org/wiki/Hamid_Naderi_Yeganeh : «he creates tens of thousands of computer-generated mathematical figures to find a few interesting shapes accidentally. Then he changes the equations a little bit»; the 20,001-circle version «created by his second method».

OLD:
```
<strong>500 ευθύγραμμα τμήματα</strong> . Κάθε ένα από αυτά ορίζεται από τις εξισώσεις των άκρων του σε ένα καρτεσιανό επίπεδο, χρησιμοποιώντας ημίτονα και συνημίτονα . Ένας άλλος, πιο σύνθετος τύπος δημιουργείται από την ένωση <strong>20.001 κύκλων</strong> .
```
NEW:
```
<strong>500 ευθύγραμμα τμήματα</strong>. Τα άκρα καθενός δίνονται με ημίτονα και συνημίτονα σε ένα καρτεσιανό επίπεδο. Μια άλλη, πιο σύνθετη εκδοχή (2016, η εικόνα επάνω) αποτελείται από <strong>20.001 κύκλους</strong>.
```
Evidence: Same source: file «A Bird in Flight … 2016», «made up of 20,001 circles».

OLD:
```
\( \left(\frac{3}{2}\sin^7\left(\frac{2\pi k}{500}+\frac{\pi}{3}\right), \frac{1}{4}\cos^2\left(\frac{6\pi k}{500}\right)\right) \) και<br />
\( \left(\frac{1}{5}\sin\left(\frac{6\pi k}{500}+\frac{\pi}{5}\right), -\frac{2}{3}\sin^2\left(\frac{2\pi k}{500}-\frac{\pi}{3}\right)\right) \)
</p>
```
NEW:
```
\[\begin{aligned}\Big(&amp;\tfrac32\sin^7\!\left(\tfrac{2\pi k}{500}+\tfrac{\pi}{3}\right),\\ &amp;\tfrac14\cos^2\!\left(\tfrac{6\pi k}{500}\right)\Big)\end{aligned}\]
και
\[\begin{aligned}\Big(&amp;\tfrac15\sin\!\left(\tfrac{6\pi k}{500}+\tfrac{\pi}{5}\right),\\ &amp;-\tfrac23\sin^2\!\left(\tfrac{2\pi k}{500}-\tfrac{\pi}{3}\right)\Big)\end{aligned}\]
</p>
```
Evidence: Layout: each point was one long inline formula, wider than a 390 px screen. The formula agrees term by term with the wikitext of Hamid_Naderi_Yeganeh.

OLD:
```
<strong>οπτικής τέχνης</strong> (op art) .</p>
```
NEW:
```
<strong>οπτικής τέχνης</strong> (op art).</p>
```
Evidence: Space before the full stop.

OLD:
```
που κρύβεται σε αφηρημένες μαθηματικές έννοιες . Όπως
```
NEW:
```
που κρύβεται σε αφηρημένες μαθηματικές έννοιες. Όπως
```
Evidence: Space before the full stop.

OLD:
```
των τριγωνομετρικών συναρτήσεων»</em> .</p>
```
NEW:
```
των τριγωνομετρικών συναρτήσεων»</em>.</p>
```
Evidence: Space before the full stop. The quotation is genuine: «In order to create such shapes, it is very useful to know the properties of the trigonometric functions» (Baugher, The Ekphrastic Writer, 2020, quoted in Wikipedia).

OLD:
```
όπου η ομορφιά αναδύεται από υπολογιστικές διαδικασίες χωρίς άμεση ανθρώπινη παρέμβαση, υπενθυμίζοντας μας τη βαθιά σύνδεση μεταξύ της μαθηματικής ακρίβειας και της φυσικής μορφής.
```
NEW:
```
όπου η εικόνα παράγεται από υπολογιστή και ο δημιουργός επιλέγει και διορθώνει τις εξισώσεις.
```
Evidence: «χωρίς άμεση ανθρώπινη παρέμβαση» contradicts the method described above.


## 96 — 55 × 55 in six ways
OLD:
```
<div class="separator" style="clear: both; text-align: center;"><img border="0" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjsJ0h_qf7QWsBc2UWOzJPfn57n1sZNUNBT0iO8N7wnxwgN2suDUZNavVge-xNTqql4nIv19BoU30SjmgZDGTZYKEH-p9fl_TFJd5XlK3f5KQy3fU_LFm3WQChDUJVZdLJevN71G5YTma8yS2Xho2U68z1-mZTIBOhOUec-RZDYrNAQeem5K08l4D5m3V8/w544-h640/Gemini_Generated_Image_ttxwssttxwssttxw.png" alt="Πώς υπολογίζεις το 55 × 55; | 6 Μαθηματικοί, 6 Διαφορετικοί Τρόποι – Ποιος είναι ο Δικός σου;"/></div>
```
NEW:
```
<svg viewBox="0 0 340 330" role="img" aria-label="Τετράγωνο πλευράς 55 χωρισμένο σε μέρη με εμβαδά 2500, 250, 250 και 25" style="display:block;margin:0 auto 20px;width:340px;max-width:100%;height:auto;" xmlns="http://www.w3.org/2000/svg"><g stroke="#1e3a8a" stroke-width="2"><rect x="50" y="40" width="220" height="220" fill="#dbeafe"/><rect x="270" y="40" width="50" height="220" fill="#fef3c7"/><rect x="50" y="260" width="220" height="50" fill="#fef3c7"/><rect x="270" y="260" width="50" height="50" fill="#fecaca"/></g><g font-family="Arial,sans-serif" font-size="18" fill="#111827" text-anchor="middle"><text x="160" y="28">50</text><text x="295" y="28">5</text><text x="28" y="156">50</text><text x="28" y="291">5</text><text x="160" y="156">2500</text><text x="295" y="156">250</text><text x="160" y="291">250</text><text x="295" y="291">25</text></g></svg>
```
Evidence: The AI picture has wrong mathematics and invented portraits: «27,5» for 275 (panel 3), «2×4» for 3×4 under 35×35 = 1225, «n(nt)25» for n(n+1)25, «55×55 = 5×6 = 3025», a meaningless net (panel 4). Replaced by an exact SVG of 55² = 2500 + 250 + 250 + 25 (rule j3; the narrow parts are not to scale, the labels are).

OLD:
```
margin: 0px;">6 Μαθηματικοί, 1 Ερώτηση</h2>
```
NEW:
```
margin: 0px;">Μία πράξη, έξι τρόποι</h2>
```
Evidence: The six mathematicians were assigned to the methods without any source.

OLD:
```
<p>
POV: Ρωτάς τους μεγαλύτερους μαθηματικούς της ιστορίας μια απλή ερώτηση:
</p>

<p style="font-size: 20px; font-weight: bold; text-align: center;">
“Πόσο κάνει 55 × 55;”
</p>

<p>
Και τότε συμβαίνει το μαγικό…
</p>


```
NEW:
```
<p>
Το 55 × 55 υπολογίζεται με πολλούς τρόπους, ακόμη και χωρίς χαρτί. Έξι από αυτούς:
</p>


```
Evidence: English slang («POV») and the invented scene are removed.

OLD:
```
<ul>
<li><strong>Galileo</strong> → γεωμετρική διάσπαση</li>
<li><strong>Newton</strong> → αλγεβρική ταυτότητα</li>
<li><strong>Zu Chongzhi</strong> → κλασικός πολλαπλασιασμός</li>
<li><strong>Ramanujan</strong> → pattern recognition</li>
<li><strong>Leibniz</strong> → συνδυαστική σκέψη</li>
<li><strong>Gauss</strong> → γενίκευση τύπου</li>
</ul>
```
NEW:
```
<ol>
<li><strong>Διάσπαση σε εμβαδά</strong> (το σχήμα επάνω). Με \(55=50+5\):
\[2500+2\cdot 250+25=3025.\]</li>
<li><strong>Διαφορά τετραγώνων.</strong> Ισχύει \(a^2=(a-b)(a+b)+b^2\). Για \(a=55,\ b=5\):
\[50\cdot 60+25=3025.\]</li>
<li><strong>Κάθετος πολλαπλασιασμός.</strong> Είναι \(5\cdot 55=275\) και \(50\cdot 55=2750\), άρα
\[275+2750=3025.\]</li>
<li><strong>Παραγοντοποίηση.</strong> Είναι \(55=5\cdot 11\), άρα
\[55^2=25\cdot 121=3025.\]</li>
<li><strong>Πλέγμα.</strong> Σε πίνακα 2 × 2 κάθε κελί γράφει \(5\cdot 5=25\), με διαγώνιο ανάμεσα στο 2 και στο 5. Τα αθροίσματα στις διαγώνιες, από δεξιά, είναι \(5\), \(12\), \(9\) και \(2\). Με τα κρατούμενα δίνουν τα ψηφία \(5\), \(2\), \(0\) και \(3\).</li>
<li><strong>Κανόνας για αριθμούς που τελειώνουν σε 5.</strong> Ισχύει
\[(10n+5)^2=100\,n(n+1)+25.\]
Για \(n=5\) γράφουμε \(5\cdot 6=30\) και δίπλα \(25\).</li>
</ol>
```
Evidence: python: 2500+2·250+25, 50·60+25, 275+2750, 25·121 all give 3025; (10n+5)² − 100n(n+1) = 25 (sympy). Lattice: diagonals 5, 5+2+5 = 12, 2+5+2 = 9, 2 → 2·1000+9·100+12·10+5 = 3025. The attributions (Galileo, Newton, Zu Chongzhi, Ramanujan, Leibniz, Gauss) had no source.

OLD:
```
Έξι διαφορετικοί τρόποι σκέψης… αλλά το ίδιο αποτέλεσμα:
```
NEW:
```
Έξι τρόποι, το ίδιο αποτέλεσμα:
```
Evidence: Follows the new list.

OLD:
```
<p>
Κάθε μέθοδος αποκαλύπτει έναν διαφορετικό τρόπο σκέψης:
</p>

<ul>
<li>Γεωμετρικός</li>
<li>Αλγεβρικός</li>
<li>Υπολογιστικός</li>
<li>Διαισθητικός</li>
<li>Γενικευτικός</li>
</ul>
```
NEW:
```
<p>
Με τον τελευταίο κανόνα βρίσκουμε αμέσως και το 35 × 35: είναι 3 · 4 = 12 και δίπλα 25, δηλαδή 1225.
</p>
```
Evidence: The list of adjectives said nothing. python: 35² = 1225.

OLD:
```
<p style="font-weight: bold;">
👉 Το ίδιο πρόβλημα. Διαφορετικά μυαλά. Διαφορετικός κόσμος.
</p>
```
NEW:
```

```
Evidence: Empty slogan that referred to the six portraits.


## 97 — Tao and Brazitikos at IMO 2024
OLD:
```
Στιγμιότυπο από την 65η Διεθνή Ολυμπιάδα Μαθηματικών 2024.&nbsp;
```
NEW:
```
Ο Σιλουανός Μπραζιτίκος (αριστερά) και ο Terence Tao σε στιγμιότυπο από την 65η Διεθνή Μαθηματική Ολυμπιάδα, που έγινε στο Μπαθ της Αγγλίας το 2024.
```
Evidence: The post is titled with the two names and says IMO 2024; the live post 6405310560057164835 «Ο Terence Tao στην Ολυμπιάδα του 2024» confirms Tao's presence. Left/right from the badge of the Greek participant; the 65th IMO: Bath, United Kingdom, https://www.imo-official.org/editions/2024/ .

OLD:
```
alt="Ο Terence Tao και ο δικός μας Σιλουανός Μπραζιτίκος"
```
NEW:
```
alt="Δύο άνδρες κάθονται δίπλα δίπλα σε γεμάτο αμφιθέατρο, ο αριστερός με καρτελάκι συνεδρίου στον λαιμό"
```
Evidence: The alt text repeated the title.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">Δείτε <a href="https://www.imo-official.org/participant_r.aspx?id=1581">εδώ</a> τις επιδόσεις του Terence Tao στις Μαθηματικές Ολυμπιάδες και <a href="https://el.wikipedia.org/wiki/%CE%A4%CE%AD%CF%81%CE%B5%CE%BD%CF%82_%CE%A4%CE%AC%CE%BF">εδώ</a> διαβάστε για τη ζωή του.</div>
```
NEW:
```
<div style="text-align: justify;">Ο Terence Tao συμμετείχε τρεις φορές στην Ολυμπιάδα με την Αυστραλία: χάλκινο μετάλλιο το 1986, ασημένιο το 1987 και χρυσό το 1988 (<a href="https://www.imo-official.org/results/contestant/1581/">αποτελέσματα</a>, <a href="https://el.wikipedia.org/wiki/%CE%A4%CE%AD%CF%81%CE%B5%CE%BD%CF%82_%CE%A4%CE%AC%CE%BF">βιογραφικό</a>).</div>
```
Evidence: The old address gives «Page Not Found»; the page on the same site is now /results/contestant/1581/ (200). imo-official.org results: 1986 B 19, 1987 S 40, 1988 G 34 points.

OLD:
```
<div class="separator" style="clear: both; text-align: justify;">Για τον αγαπητό μας Σιλουανό δείτε <a href="https://www.imo-official.org/participant_r.aspx?id=15548">εδώ</a>.</div>
```
NEW:
```
<div style="text-align: justify;">Ο Σιλουανός Μπραζιτίκος συμμετείχε με την ελληνική ομάδα: εύφημος μνεία το 2007 και χάλκινο μετάλλιο το 2008 (<a href="https://www.imo-official.org/results/contestant/15548/">αποτελέσματα</a>).</div>
```
Evidence: imo-official.org results: 2007 HM 12 points, 2008 B 17 points, /results/contestant/15548/ (200). Text inside div.separator is also moved out.


## 98 — Russian mathematicians in the West
OLD:
```
<b><span style="color: #990000;">Tου&nbsp;Leonid Bershidsky</span></b></div>
```
NEW:
```
<b><span style="color: #990000;">Του&nbsp;Leonid Bershidsky</span></b> (άρθρο γνώμης, Bloomberg View, Ιανουάριος 2016)</div>
```
Evidence: https://www.bloomberg.com/view/articles/2016-01-21/how-russia-has-lost-its-mathematical-minds-to-the-west (columnist L. Bershidsky). «Tου» had a Latin T.

OLD:
```
Ιvan Sterligov
```
NEW:
```
Ivan Sterligov
```
Evidence: Greek capital Iota in a Latin name.

OLD:
```
Μία πρόσφατη μελέτη που δημοσιεύθηκε
```
NEW:
```
Μία μελέτη που δημοσιεύθηκε τότε
```
Evidence: The article is of 2016.

OLD:
```
των Timorin- Sterligov
```
NEW:
```
των Timorin–Sterligov
```
Evidence: Stray space.

OLD:
```
κατά τη δεκαετία του 1990, στο περίπου 50%
```
NEW:
```
κατά τη δεκαετία του 1990, σε περίπου 50%
```
Evidence: Grammar.

OLD:
```
τη περίοδο 1993-2015
```
NEW:
```
την περίοδο 1993-2015
```
Evidence: Final ν.

OLD:
```
alt="Οι μαθηματικές ιδιοφυΐες της Ρωσίας εργάζονται κυρίως στη Δύση"
```
NEW:
```
alt="Πράσινος πίνακας με μαθηματικά σύμβολα γραμμένα με κιμωλία"
```
Evidence: The picture was viewed; the old alt text only repeated the title.


## 99 — Terpsis Mathematiki, 1836
OLD:
```
Πρόκειται για το βιβλίο με τίτλο <b><span style="color: #990000;">ΤΕΡΨΙΣ ΜΑΘΗΜΑΤΙΚΗ</span></b>.
```
NEW:
```
Πρόκειται για το βιβλίο με τίτλο <b><span style="color: #990000;">ΤΕΡΨΙΣ ΜΑΘΗΜΑΤΙΚΗ</span></b> του Απόστολου Χαρικλέους (Οδησσός, 1836). Έχει 90 σελίδες μικρού μεγέθους και τέσσερις αναδιπλούμενους πίνακες με σχήματα. Στην πρώτη ενότητα δίνει τις γνώσεις γεωμετρίας και κινηματικής που χρειάζονται, και μετά λύνει δέκα προβλήματα του μπιλιάρδου. Το παρουσίασε σε εργασία του ο Ανδρέας Πούλος, και από εκεί είναι η περίληψη που ακολουθεί.
```
Evidence: Paper by A. Poulos (PDF linked in the post, 9 pages): «Συγγραφέας του είναι ο Απόστολος Χαρικλέους και τυπώθηκε στην Οδησσό της Ρωσίας το 1836»; «αποτελείται από 90 σελίδες μικρού μεγέθους και περιέχει 4 πίνακες με γεωμετρικά σχήματα … που αναδιπλώνονται»; «επίλυση των δέκα βασικών προβλημάτων». The title page in the second photo shows author, place and year.

OLD:
```
Το βιβλίο θα παρουσιαστεί με μορφή εισήγησης στην Μαθηματική Εβδομάδα 2014 στη Θεσσαλονίκη την Πέμπτη 27-3-2014.
```
NEW:
```
Η εισήγηση ήταν στο πρόγραμμα της Μαθηματικής Εβδομάδας 2014 στη Θεσσαλονίκη, την Πέμπτη 27 Μαρτίου 2014.
```
Evidence: Past event. 27 March 2014 was a Thursday (python). The slides (42 pages) carry «Μαθηματική Εβδομάδα 2014».

OLD:
```
alt="Ένα ελληνικό βιβλίο του 1836 για τις μαθηματικές ιδιότητες του σφαιριστηρίου"
```
NEW:
```
alt="Παίκτης σημαδεύει τη λευκή μπάλα με τη στέκα πάνω σε πράσινο τραπέζι"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
alt="Ένα ελληνικό βιβλίο του 1836 για τις μαθηματικές ιδιότητες του σφαιριστηρίου - Εικόνα 2"
```
NEW:
```
alt="Η σελίδα τίτλου του βιβλίου Τέρψις Μαθηματική: Απόστολος Χαρικλέους, Οδησσός, 1836"
```
Evidence: The picture was viewed; the old alt text only repeated the title.

OLD:
```
alt="Ένα ελληνικό βιβλίο του 1836 για τις μαθηματικές ιδιότητες του σφαιριστηρίου - Εικόνα 3"
```
NEW:
```
alt="Αναδιπλωμένο φύλλο του βιβλίου με γεωμετρικά σχήματα για τις τροχιές στο μπιλιάρδο"
```
Evidence: The picture was viewed; the old alt text only repeated the title.


## TITLE 76: Γιατί το πρωτόνιο έχει τρία κουάρκ και από πού προέρχεται η μάζα του
## TITLE 77: Niels και Harald Bohr: Ο φυσικός τερματοφύλακας και ο μαθηματικός Ολυμπιονίκης του 1908
## TITLE 78: Πώς πιάνουμε ένα λιοντάρι με μαθηματικά: Το χιουμοριστικό άρθρο του H. Pétard (1938)
## TITLE 80: Έξι Προβλήματα της Χιλιετίας με απλά λόγια: Riemann, Hodge, P και NP, Navier–Stokes
## TITLE 81: Ο αριθμοθεωρητικός Ken Ono και οι κολυμβητές των ΗΠΑ: Αισθητήρες και γραμμική άλγεβρα
## TITLE 82: Ο Mark Twain και τα μαθηματικά: Η μπάλα του κανονιού και το εννέα επί επτά
## TITLE 83: Ραμανούτζαν και Hardy, 1913: Η επιστολή και η απάντηση με τις τρεις κατηγορίες
## TITLE 84: Θαλής ο Μιλήσιος: Το πηγάδι, τα ελαιοτριβεία και η σκιά της πυραμίδας
## TITLE 85: János Bolyai: Ο νεαρός αξιωματικός που έφτασε στη μη ευκλείδεια γεωμετρία το 1823
## TITLE 86: Ελένη Χατζηδημητρίου: Πτυχίο Μαθηματικού με 10 στο ΑΠΘ και 43 δεκάρια (2022)
## TITLE 87: Ευκλείδειες νοοτροπίες: Διάλεξη του Ε. Ζαφείρη και τα δέκα χρόνια της ΘΑΛΗΣ + ΦΙΛΟΙ
## TITLE 89: Γήπεδο 100 γιαρδών με πλάτος το μισό του μέσου όρου μήκους και διαγωνίου: Ποιο το εμβαδόν;
## TITLE 90: Συναρτησιακή εξίσωση f(x²) − f(y²) = (x + y)(f(x) − f(y)): Βρείτε όλες τις f
## TITLE 91: Ημιτονοειδής συνάρτηση και αρμονική ταλάντωση: Άρθρο του Κώστα Δόρτσιου (PDF)
## TITLE 93: Αφίσες για τους Newton, Euler, Ευκλείδη, Πυθαγόρα και Gauss: Τι δείχνει το κάθε σχήμα
## TITLE 94: Émilie du Châtelet: Η γαλλική μετάφραση των Principia και η ενέργεια ανάλογη του v²
## TITLE 95: «A Bird in Flight» του Hamid Naderi Yeganeh: Οι εξισώσεις πίσω από ένα πουλί
## TITLE 96: Πώς υπολογίζουμε το 55 × 55: Έξι τρόποι, από τη διάσπαση ως το πλέγμα
## TITLE 97: Terence Tao και Σιλουανός Μπραζιτίκος στη Διεθνή Μαθηματική Ολυμπιάδα του 2024
## TITLE 98: Γιατί πολλοί Ρώσοι μαθηματικοί εργάζονται στη Δύση: Μελέτες για την περίοδο 1992–2015
## TITLE 99: «Τέρψις Μαθηματική» (Οδησσός, 1836): Ένα ελληνικό βιβλίο για τα μαθηματικά του μπιλιάρδου

## DESC
- 76: Το πρωτόνιο έχει δύο κουάρκ u και ένα d· το κείμενο εξηγεί γιατί είναι τρία και γιατί η μάζα του οφείλεται κυρίως στην ενέργεια κουάρκ και γκλουονίων.
- 77: Ο Niels Bohr έπαιξε τερματοφύλακας στην Κοπεγχάγη και ο αδελφός του Harald, μαθηματικός, πήρε αργυρό μετάλλιο με τη Δανία στους Ολυμπιακούς του 1908.
- 78: Μέθοδοι σύλληψης ενός λιονταριού στη Σαχάρα με αντιστροφή, Bolzano–Weierstrass, Dirac και τοπολογία, από το χιουμοριστικό άρθρο των Boas και Smithies.
- 80: Τι ρωτούν τα έξι Προβλήματα της Χιλιετίας, από την υπόθεση Riemann ως τις εξισώσεις Navier–Stokes, με ενημέρωση για τις ανακοινώσεις του 2026.
- 81: Πώς ο μαθηματικός Ken Ono μετρά με αισθητήρες τις δυνάμεις των κολυμβητών και με γραμμική άλγεβρα βρίσκει πόσο μέρος τους σπρώχνει το σώμα μπροστά.
- 82: Μια ερώτηση για μια μπάλα κανονιού στη στήλη του Mark Twain γύρω στο 1865 και το λάθος του στο εννέα επί επτά, σε ομιλία του 1906.
- 83: Στις 8 Φεβρουαρίου 1913 ο Hardy απάντησε στην επιστολή του Ραμανούτζαν, ζήτησε αποδείξεις και χώρισε τα αποτελέσματά του σε τρεις κατηγορίες.
- 84: Τρεις ιστορίες για τον Θαλή από τον Πλάτωνα, τον Αριστοτέλη και τον Διογένη Λαέρτιο: το πηγάδι, τα ελαιοτριβεία και το ύψος της πυραμίδας.
- 85: Τα νεανικά χρόνια του János Bolyai, το γράμμα στον πατέρα του τον Νοέμβριο του 1823 και δύο γρίφοι με τις απαντήσεις τους, από το Βήμα.
- 86: Η Ελένη Χατζηδημητρίου μιλά στην Καθημερινή για το πτυχίο της με βαθμό 10 στο Μαθηματικό του ΑΠΘ, το διάβασμα και τα σχέδιά της.
- 87: Τι ήταν η διάλεξη του Επαμεινώνδα Ζαφείρη για τις τρεις γεωμετρίες και την τέχνη, και τι έκανε η ομάδα ΘΑΛΗΣ + ΦΙΛΟΙ στα πρώτα δέκα χρόνια της.
- 89: Γήπεδο μήκους 100 γιαρδών έχει πλάτος ίσο με το μισό του μέσου όρου του μήκους και της διαγωνίου του. Ζητείται το εμβαδόν του.
- 90: Ζητούνται όλες οι πραγματικές συναρτήσεις με f(x²) − f(y²) = (x + y)(f(x) − f(y)) για όλους τους πραγματικούς x, y, με σύντομη λύση.
- 91: Άρθρο του Κώστα Δόρτσιου από το περιοδικό Μελέτη (2019) για τον τριγωνομετρικό κύκλο, την ταλάντωση και τις σύνθετες ταλαντώσεις.
- 93: Πέντε λιτές αφίσες με ένα σχήμα για κάθε μαθηματικό: στερεό από περιστροφή, τύπος του Euler, τρίγωνο 3-4-5, καμπάνα του Gauss και σημεία του Ευκλείδη.
- 94: Η Émilie du Châtelet (1706–1749) μετέφρασε και σχολίασε στα γαλλικά τα Principia του Νεύτωνα και υποστήριξε ότι η ενέργεια είναι ανάλογη του v².
- 95: Ο Hamid Naderi Yeganeh σχεδιάζει πουλιά με τριγωνομετρικές συναρτήσεις· εδώ είναι οι εξισώσεις της εκδοχής με τα 500 ευθύγραμμα τμήματα.
- 96: Έξι τρόποι για τον πολλαπλασιασμό 55 × 55: εμβαδά, διαφορά τετραγώνων, κάθετη πράξη, παραγοντοποίηση, πλέγμα και κανόνας για αριθμούς σε 5.
- 97: Φωτογραφία του Terence Tao με τον Σιλουανό Μπραζιτίκο από την Ολυμπιάδα του 2024 στο Μπαθ και τα μετάλλια των δύο ως μαθητών.
- 98: Άρθρο γνώμης του Leonid Bershidsky (2016) για δύο μελέτες σχετικά με τη μετανάστευση μαθηματικών από τη Ρωσία και τις επιπτώσεις της.
- 99: Το βιβλίο του Απόστολου Χαρικλέους για τη γεωμετρία και τη φυσική του μπιλιάρδου, με την εργασία και τις διαφάνειες του Ανδρέα Πούλου σε PDF.

## LABELS
- 76: Φυσική
- 77: Ιστορία των Μαθηματικών | Χαριτωμένες Ιστορίες
- 78: Χιούμορ | Χαριτωμένες Ιστορίες
- 80: Άλυτα προβλήματα | Riemann | Μαθηματικά
- 81: Μαθηματικά στην Καθημερινότητα | Γραμμική Άλγεβρα
- 82: Χαριτωμένες Ιστορίες | Χιούμορ
- 83: Ραμανουτζάν | G. H.Hardy | Ιστορία των Μαθηματικών
- 84: Ιστορία των Μαθηματικών | Χαριτωμένες Ιστορίες
- 85: Ιστορία των Μαθηματικών | Μη Ευκλείδειες Γεωμετρίες | Γρίφοι
- 86: Πανεπιστήμιο
- 87: ΘΑΛΗΣ+ΦΙΛΟΙ | Μη Ευκλείδειες Γεωμετρίες
- 89: Γρίφοι | εμβαδόν | Πυθαγόρειο θεώρημα
- 90: Συναρτήσεις | Εξισώσεις
- 91: Κώστας Δόρτσιος | Τριγωνομετρία | Φυσική
- 93: Τέχνη και Μαθηματικά
- 94: Ιστορία των Μαθηματικών | Isaac Newton | Φυσική
- 95: Τέχνη και Μαθηματικά | Τριγωνομετρία
- 96: Αριθμητική | Ταυτότητες
- 97: Μαθηματικές Ολυμπιάδες
- 98: Άρθρα | Πανεπιστήμιο
- 99: Βιβλία | Ιστορία των Μαθηματικών | Γεωμετρία

## IMG 77
Keep. Photo of the two brothers with the ball of the 1908 final. The picture looks AI-processed (sharpened, the ball is drawn very long); it states nothing false. Alt text corrected.

## IMG 82
Remove (edit above): AI portrait of a real person, garbled words on the board.

## IMG 84
Keep as decoration. The statue looks like the seated Herodotus in front of the Austrian Parliament in Vienna; I could not confirm it (the Commons search refused the requests). The old alt text called it Thales, which nothing supports.

## IMG 96
Remove (edit above) and replace by the SVG.

## UNVERIFIED
- #81: the fourth place of A. Christou in the 100 m backstroke in Paris: Wikipedia text read confirms the silver medal in the 200 m; the page of the 100 m race did not load (429).
- #84: that no portrait of Thales from antiquity exists is not claimed in the text. Identity of the statue: see IMG 84.
- #86: «the first 10 since the School began in 1927» is the statement of the newspaper; in.gr and CNN Greece report the same first 10, the year 1927 was not found elsewhere. Left as it is, with the credit.
- #87: exact date of the lecture (post of 27 January 2016) not found.
- #92: see DRAFT.

## NOTES
- #96 keeps the inscription-free SVG; the parts of width 5 are drawn wider than the scale so that the numbers fit.
- #98: numbers checked. Borjas–Doran (https://news.harvard.edu/wp-content/uploads/2012/02/doran_math.pdf): «Soviet émigré published 20 more papers than the average American, and those papers received 143 more citations». RFE/RL and the English original (dawn.com/news/1234817) agree with 70 %, 50 %, one third, one quarter.
- #99: both PDFs on Google Drive were downloaded and opened (9 and 42 pages).
- #80: the update box at the end agrees with the Clay statement of 23 December 2026. OpenAI also announced on 26 October 2026 a proof of the existence part of Yang–Mills, not of the mass gap (Wikipedia, Millennium_Prize_Problems); the sentence of the post on the mass gap remains true.
- Links to capital.gr (403) and doi.org (403) are bot blocks and stay.
