# ar1 group B: posts 24–47

## DUP ar1#27 3780852167820316671 2961108814172833701
KEEP 2961108814172833701 (live-done, already checked), DELETE ar1#27 (same riddle: USA, China, an island, one side knows everything).

## DUP ar1#30 6988035301885747264 6233878552579514673
KEEP 6233878552579514673 (2026/08/nash.html: definition, prisoner's dilemma with table, Nash, history, applications), DELETE ar1#30 (general introduction, nothing of its own; also 1303748072915863112).

## DUP ar1#31 4513963590284668459 6025205826555868329
KEEP 6025205826555868329 (2026/12/student-guinness.html, longer, with sources), DELETE ar1#31 (same story and formula of Gosset).

## DUP ar1#37 558375683511981351 ar1#38 7277107167626055696
KEEP ar1#37, DELETE ar1#38 (same example 16×10 + 2×100, same numbers).

## 24 — Σκάκι και μαθηματικά: Το θεώρημα του Zermelo και οι 10⁴³ θέσεις του Shannon
OLD:
```
10⁴³ νομικές θέσεις</strong> στη σκακιέρα! Αυτή η αστρονομική πολυπλοκότητα κάνει
```
NEW:
```
10⁴³ δυνατές θέσεις</strong> στη σκακιέρα (1950). Νεότερη εκτίμηση του John Tromp δίνει περίπου 4,8·10⁴⁴ νόμιμες θέσεις. Αυτή η αστρονομική πολυπλοκότητα κάνει
```
Evidence: python: 64!/(32!·8!²·2⁶) = 4.63e42, i.e. «roughly 10^43» of Shannon 1950, a rough count that includes illegal positions (https://mathworld.wolfram.com/Chess.html : «an estimate of positions, rather than … an exact count of legal positions»); «Tromp … estimated the number of legal chess positions … 4.822 (0.028) e44» https://en.wikipedia.org/w/index.php?title=Shannon_number&action=raw

OLD:
```
εφάρμοσε τα μαθηματικά του στο σκάκι.
```
NEW:
```
εφάρμοσε τα μαθηματικά του στο σκάκι, σε εργασία του 1913.
```
Evidence: «Zermelo's original paper … was published in German in 1913» https://en.wikipedia.org/w/index.php?title=Zermelo%27s_theorem_(game_theory)&action=raw

OLD:
```
σε κάθε παιχνίδι τέλειων πληροφοριών ισχύει ένα από τα εξής:
```
NEW:
```
σε κάθε πεπερασμένο παιχνίδι δύο αντιπάλων με τέλεια πληροφόρηση και χωρίς τύχη ισχύει ένα από τα εξής:
```
Evidence: «a theorem about finite two-person games of perfect information in which the players move alternately and in which chance does not affect the decision making process» https://en.wikipedia.org/w/index.php?title=Zermelo%27s_theorem_(game_theory)&action=raw

OLD:
```
γραφικές παραστάσεις</strong> (game trees)
```
NEW:
```
δέντρα παιγνίου</strong> (game trees)
```
Evidence: A game tree is a graph/tree, not a plot («γραφική παράσταση»).

OLD:
```
Δεν είναι τυχαίο ότι σπουδαίοι μαθηματικοί υπήρξαν και καλοί σκακιστές – από τον <strong data-end="2220" data-start="2211">Euler</strong> μέχρι τον <strong data-end="2241" data-start="2231">Lasker</strong>, Παγκόσμιο Πρωταθλητή και μαθηματικό.
```
NEW:
```
Οι δύο κόσμοι έχουν και κοινούς ανθρώπους. Ο <strong>Euler</strong> μελέτησε το 1759 το πρόβλημα του ίππου, δηλαδή τη διαδρομή ενός αλόγου που περνά μία φορά από κάθε τετράγωνο. Ο <strong>Emanuel Lasker</strong>, παγκόσμιος πρωταθλητής από το 1894 ως το 1921, ήταν ερευνητής μαθηματικός, με διδακτορικό το 1902 και γνωστό θεώρημα στην άλγεβρα (Lasker–Noether).
```
Evidence: Euler as a good player could not be traced; «one of the first mathematicians to investigate the knight's tour was Leonhard Euler», «the work of Euler (1759)» https://en.wikipedia.org/w/index.php?title=Knight%27s_tour&action=raw ; Lasker: «holding the title for 27 years, from 1894 to 1921», «awarded a doctorate in mathematics in 1902», Lasker–Noether theorem https://en.wikipedia.org/w/index.php?title=Emanuel_Lasker&action=raw

OLD:
```
🏁 Συμπέρασμα
```
NEW:
```
Συμπέρασμα
```
Evidence: Emoji in a heading.

## 25 — Μοιρασιά 100.000 δολαρίων με ψηφοφορία: Ποιο σχέδιο συμφέρει τον διευθυντή;
OLD:
```
<p>
Μπορούμε λοιπόν να πούμε ότι, σε αυτό το στάδιο, μια ψήφος Supervisors «αξίζει»:
</p>

<p style="text-align: center;">
<strong>$999 / 10 = $99 ανά ψήφο</strong>.
</p>
```
NEW:
```
<p>
Προσοχή σε μια λεπτομέρεια που κρίνει όλο το παιχνίδι: οι υπόλοιποι <strong>999 Field Workers</strong> παίρνουν εδώ <strong>$0</strong>. (Δεχόμαστε ότι όλοι γνωρίζουν από πριν ποιος θα είναι ο ευνοημένος.)
</p>
```
Evidence: Backward induction, python ar1B: with the tie rule stated in the post itself («σε ισοπαλία, να τελειώσουν όσο το δυνατόν πιο γρήγορα») the 999 workers who get $0 in scenario B vote for free in C (1000+999 = 1999 > 1500), and all supervisors and workers get $0 in C, so they vote for free in the first round. solve(tie rule) = Supervisor 999, Manager 10000, Director 100000; solve(at least $1 more) = Director 99899. The published answer (Director $49,950) buys the most expensive votes and is not optimal.

OLD:
```
<p>
Χάρη στα Σενάρια A και B, γνωρίζουμε:
</p>

<ul>
  <li>Ένας Field Worker μπορεί να εξασφαλίσει <strong>$100</strong> → «τιμή» ψήφου: <strong>$100</strong>.</li>
  <li>Ένας Supervisor μπορεί να εξασφαλίσει <strong>$999</strong> συνολικά → «τιμή» ανά ψήφο: <strong>$99</strong>.</li>
</ul>

<p>
Για να αγοράσουν ψήφους φθηνά, οι Senior Managers προτιμούν πρώτα Supervisors
(κάθε ψήφος «κοστίζει» $99) και, αν χρειαστεί, έναν Field Worker (ψήφος $100).
</p>

<p style="text-align: center;">
<strong>Βέλτιστο σχέδιο των Senior Managers:</strong><br />
Δίνουν <strong>$999 στους 50 πρώτους Supervisors</strong> και <strong>$100 σε έναν Field Worker</strong>.
</p>

<p>
Οι 50 Supervisors που πληρώνονται $999 είναι καλύτερα από ό,τι στο Σενάριο B,
οπότε στηρίζουν το σχέδιο. Ο συγκεκριμένος Field Worker παίρνει $100 νωρίτερα
και επίσης το στηρίζει.
</p>

<p>
Ψήφοι υπέρ:
</p>

<ul>
  <li>Senior Managers: 10 × 100 = 1000</li>
  <li>50 Supervisors: 50 × 10 = 500</li>
  <li>1 Field Worker: 1</li>
</ul>

<p style="text-align: center;">
Σύνολο ψήφων υπέρ = <strong>1000 + 500 + 1 = 1501 &gt; 1500</strong>.
</p>

<p>
Άρα το σχέδιο εγκρίνεται και το ποσό που απομένει για τους Senior Managers είναι:
</p>

<p style="text-align: center;">
<strong>$100.000 − 50 × $999 − $100 = $49.950</strong> συνολικά, δηλαδή<br />
<strong>$4.995 για κάθε Senior Manager</strong>.
</p>

<p>
Έτσι, μια ψήφος Senior Manager κοστολογείται, από την οπτική του Director, ως:
</p>

<p style="text-align: center;">
<strong>$4.995 / 100 = $49,95 ανά ψήφο</strong>.
</p>
```
NEW:
```
<p>
Τι θα έπαιρνε ο καθένας αν το σχέδιο απορριπτόταν και πηγαίναμε στο Σενάριο B;
</p>

<ul>
  <li>Κάθε Supervisor θα έπαιρνε <strong>$999</strong>.</li>
  <li>Ένας Field Worker θα έπαιρνε <strong>$100</strong>.</li>
  <li>Οι άλλοι 999 Field Workers θα έπαιρναν <strong>$0</strong>.</li>
</ul>

<p>
Οι 999 Field Workers λοιπόν δεν έχουν τίποτα να κερδίσουν από την απόρριψη. Αν τους δοθούν $0 και τώρα, έχουμε ισοπαλία, και ο κανόνας λέει ότι σε ισοπαλία προτιμούν να τελειώσει η διαδικασία πιο γρήγορα. Ψηφίζουν «ναι» <strong>χωρίς να πάρουν χρήματα</strong>.
</p>

<p>
<strong>Βέλτιστο σχέδιο των Senior Managers:</strong> κρατούν όλο το ποσό, δηλαδή <strong>100.000 / 10 = 10.000 δολάρια</strong> ο καθένας, και δεν δίνουν τίποτα σε κανέναν άλλο.
</p>

<p>
Ψήφοι υπέρ: 1000 (Senior Managers) + 999 (Field Workers) = <strong>1999 &gt; 1500</strong>, άρα το σχέδιο εγκρίνεται.
</p>
```
Evidence: Backward induction, python ar1B: with the tie rule stated in the post itself («σε ισοπαλία, να τελειώσουν όσο το δυνατόν πιο γρήγορα») the 999 workers who get $0 in scenario B vote for free in C (1000+999 = 1999 > 1500), and all supervisors and workers get $0 in C, so they vote for free in the first round. solve(tie rule) = Supervisor 999, Manager 10000, Director 100000; solve(at least $1 more) = Director 99899. The published answer (Director $49,950) buys the most expensive votes and is not optimal.

OLD:
```
<p>
Επιστρέφουμε τώρα στην αρχή. Ο Director γνωρίζει ότι, αν απορριφθεί το δικό του σχέδιο,
το Σενάριο C εξασφαλίζει στους Senior Managers $4.995 ο καθένας,
σε ορισμένους Supervisors $999, σε έναν Field Worker $100 και στον ίδιο <strong>$0</strong>.
</p>

<p>
Άρα, για να περάσει το σχέδιό του, πρέπει να προσφέρει σε κάποιους εργαζομένους
τουλάχιστον όσα θα έπαιρναν από τα επόμενα στάδια.
Θέλει όμως να ξοδέψει όσο το δυνατόν λιγότερα, ώστε να κρατήσει όσο το δυνατόν
μεγαλύτερο μερίδιο.
</p>

<p>
Ο Director έχει 1000 ψήφους. Αν εξασφαλίσει:
</p>

<ul>
  <li>την υποστήριξη όλων των 10 Senior Managers (10 × 100 = 1000 ψήφοι)</li>
  <li>και ενός Field Worker (1 ψήφος)</li>
</ul>

<p>
τότε οι ψήφοι υπέρ του σχεδίου του είναι:
</p>

<p style="text-align: center;">
<strong>1000 (Director) + 1000 (Senior Managers) + 1 (Field Worker) = 2001 ψήφοι</strong>,
</p>

<p>
που είναι ακριβώς πάνω από το όριο των 2000 ψήφων → η πλειοψηφία επιτυγχάνεται.
</p>

<p>
Για να πειστούν:
</p>

<ul>
  <li>κάθε Senior Manager πρέπει να πάρει τουλάχιστον <strong>$4.995</strong>,</li>
  <li>ο συγκεκριμένος Field Worker πρέπει να πάρει τουλάχιστον <strong>$100</strong>.</li>
</ul>

<p style="text-align: center;">
<strong>Τελικό σχέδιο του Director:</strong><br />
– 10 Senior Managers: από <strong>$4.995</strong> ο καθένας<br />
– 1 Field Worker: <strong>$100</strong><br />
– Όλοι οι άλλοι: <strong>$0</strong><br />
– Director: <strong>$49.950</strong>
</p>

<p>
Το σχέδιο αυτό δεν θα καταψηφιστεί και εξασφαλίζει στον Director
τη <strong>μεγαλύτερη δυνατή απόδοση</strong> δεδομένων των κανόνων του παιχνιδιού
και της ορθολογικής συμπεριφοράς όλων των παικτών.
</p>
```
NEW:
```
<p>
Επιστρέφουμε τώρα στην αρχή. Ο Director γνωρίζει τι θα γίνει αν απορριφθεί το δικό του σχέδιο: στο Σενάριο C κάθε Senior Manager παίρνει $10.000, ενώ <strong>όλοι οι Supervisors και όλοι οι Field Workers παίρνουν $0</strong>.
</p>

<p>
Οι ψήφοι των Senior Managers είναι ακριβές, αλλά δεν τις χρειάζεται. Οι Supervisors και οι Field Workers βρίσκονται σε ισοπαλία, μηδέν τώρα ή μηδέν αργότερα, οπότε ψηφίζουν «ναι» για να τελειώνουν:
</p>

<p>
<strong>1000 (Director) + 1000 (Supervisors) + 1000 (Field Workers) = 3000 &gt; 2000</strong>.
</p>

<p>
<strong>Τελικό σχέδιο του Director:</strong> κρατά και τα <strong>$100.000</strong> και όλοι οι άλλοι παίρνουν <strong>$0</strong>. Μεγαλύτερο μερίδιο δεν υπάρχει, άρα το σχέδιο είναι βέλτιστο.
</p>

<p>
<strong>Κι αν η ισοπαλία δεν αρκεί;</strong> Ας πούμε ότι κάποιος ψηφίζει «ναι» μόνο αν πάρει τουλάχιστον 1 δολάριο παραπάνω από όσα θα έπαιρνε αργότερα. Με την ίδια ανάποδη σκέψη, ο Director χρειάζεται 1001 ψήφους: δίνει 1 δολάριο στον καθέναν από τους 100 Supervisors (1000 ψήφοι) και 1 δολάριο σε έναν Field Worker που αλλιώς δεν θα έπαιρνε τίποτα (1 ψήφος). Κρατά <strong>$99.899</strong>.
</p>
```
Evidence: Backward induction, python ar1B: with the tie rule stated in the post itself («σε ισοπαλία, να τελειώσουν όσο το δυνατόν πιο γρήγορα») the 999 workers who get $0 in scenario B vote for free in C (1000+999 = 1999 > 1500), and all supervisors and workers get $0 in C, so they vote for free in the first round. solve(tie rule) = Supervisor 999, Manager 10000, Director 100000; solve(at least $1 more) = Director 99899. The published answer (Director $49,950) buys the most expensive votes and is not optimal.

OLD:
```
<li>Πώς υπολογίζουμε την «<strong>τιμή μιας ψήφου</strong>» σε συστήματα σταθμισμένης ψηφοφορίας.</li>
```
NEW:
```
<li>Γιατί οι πιο φθηνές ψήφοι ανήκουν σε όσους θα έμεναν με άδεια χέρια στο επόμενο στάδιο.</li>
```
Evidence: Backward induction, python ar1B: with the tie rule stated in the post itself («σε ισοπαλία, να τελειώσουν όσο το δυνατόν πιο γρήγορα») the 999 workers who get $0 in scenario B vote for free in C (1000+999 = 1999 > 1500), and all supervisors and workers get $0 in C, so they vote for free in the first round. solve(tie rule) = Supervisor 999, Manager 10000, Director 100000; solve(at least $1 more) = Director 99899. The published answer (Director $49,950) buys the most expensive votes and is not optimal.

OLD:
```
<p>
Thus, at this stage one Supervisor’s vote can be thought of as having a “value” of:
</p>

<p style="text-align: center;">
<strong>$999 / 10 = $99 per vote</strong>.
</p>
```
NEW:
```
<p>
One detail decides the whole game: the other <strong>999 Field Workers</strong> receive <strong>$0</strong> here. (We assume everyone knows in advance who the favoured worker will be.)
</p>
```
Evidence: Backward induction, python ar1B: with the tie rule stated in the post itself («σε ισοπαλία, να τελειώσουν όσο το δυνατόν πιο γρήγορα») the 999 workers who get $0 in scenario B vote for free in C (1000+999 = 1999 > 1500), and all supervisors and workers get $0 in C, so they vote for free in the first round. solve(tie rule) = Supervisor 999, Manager 10000, Director 100000; solve(at least $1 more) = Director 99899. The published answer (Director $49,950) buys the most expensive votes and is not optimal.

OLD:
```
<p>
From Scenarios A and B we know:
</p>

<ul>
  <li>One Field Worker can secure <strong>$100</strong> → “value” of one worker vote: <strong>$100</strong>.</li>
  <li>One Supervisor can secure <strong>$999</strong> in total → “value” per Supervisor vote: <strong>$99</strong>.</li>
</ul>

<p>
To buy support cheaply, the Senior Managers will first pay Supervisors
(cheaper votes at $99 each) and, if needed, one Field Worker ($100).
</p>

<p style="text-align: center;">
<strong>Optimal Senior Manager plan:</strong><br />
Give <strong>$999 to the first 50 Supervisors</strong> and <strong>$100 to one Field Worker</strong>.
</p>

<p>
Those 50 Supervisors get more than in Scenario B, so they support the plan.
The chosen Field Worker receives $100 earlier and also supports it.
</p>

<p>
Votes in favour:
</p>

<ul>
  <li>Senior Managers: 10 × 100 = 1000</li>
  <li>50 Supervisors: 50 × 10 = 500</li>
  <li>1 Field Worker: 1</li>
</ul>

<p style="text-align: center;">
Total “yes” votes = <strong>1000 + 500 + 1 = 1501 &gt; 1500</strong>.
</p>

<p>
So the plan passes, and the remaining money for the Senior Managers is:
</p>

<p style="text-align: center;">
<strong>$100,000 − 50 × $999 − $100 = $49,950</strong> in total, i.e.<br />
<strong>$4,995 for each Senior Manager</strong>.
</p>

<p>
From the Director’s perspective, one Senior Manager vote now effectively costs:
</p>

<p style="text-align: center;">
<strong>$4,995 / 100 = $49.95 per vote</strong>.
</p>
```
NEW:
```
<p>
What would each person get if the plan were rejected and we moved on to Scenario B?
</p>

<ul>
  <li>Each Supervisor would get <strong>$999</strong>.</li>
  <li>One Field Worker would get <strong>$100</strong>.</li>
  <li>The other 999 Field Workers would get <strong>$0</strong>.</li>
</ul>

<p>
So those 999 Field Workers gain nothing from a rejection. If they are offered $0 now, the outcomes are equal, and the rule says that in a tie they prefer to finish earlier. They vote “yes” <strong>without being paid</strong>.
</p>

<p>
<strong>Optimal Senior Manager plan:</strong> keep everything, <strong>100,000 / 10 = 10,000 dollars</strong> each, and give nothing to anyone else.
</p>

<p>
Votes in favour: 1000 (Senior Managers) + 999 (Field Workers) = <strong>1999 &gt; 1500</strong>, so the plan passes.
</p>
```
Evidence: Backward induction, python ar1B: with the tie rule stated in the post itself («σε ισοπαλία, να τελειώσουν όσο το δυνατόν πιο γρήγορα») the 999 workers who get $0 in scenario B vote for free in C (1000+999 = 1999 > 1500), and all supervisors and workers get $0 in C, so they vote for free in the first round. solve(tie rule) = Supervisor 999, Manager 10000, Director 100000; solve(at least $1 more) = Director 99899. The published answer (Director $49,950) buys the most expensive votes and is not optimal.

OLD:
```
<p>
We return to the beginning. The Director knows that if his plan is rejected,
Scenario C guarantees each Senior Manager $4,995, some Supervisors $999,
one Field Worker $100, and the Director himself <strong>$0</strong>.
</p>

<p>
Therefore, to get his plan approved, he must offer at least the same amounts to
those whose votes he buys, while spending as little as possible overall.
</p>

<p>
The Director has 1000 votes. If he can secure:
</p>

<ul>
  <li>the support of all 10 Senior Managers (10 × 100 = 1000 votes), and</li>
  <li>the support of one Field Worker (1 vote),</li>
</ul>

<p>
then the “yes” votes total:
</p>

<p style="text-align: center;">
<strong>1000 (Director) + 1000 (Senior Managers) + 1 (Field Worker) = 2001 votes</strong>,
</p>

<p>
which is just above the threshold of 2000 votes → the plan passes.
</p>

<p>
To convince them:
</p>

<ul>
  <li>each Senior Manager must get at least <strong>$4,995</strong>,</li>
  <li>the chosen Field Worker must get at least <strong>$100</strong>.</li>
</ul>

<p style="text-align: center;">
<strong>Director’s final plan:</strong><br />
– 10 Senior Managers: <strong>$4,995</strong> each<br />
– 1 Field Worker: <strong>$100</strong><br />
– Everyone else: <strong>$0</strong><br />
– Director: <strong>$49,950</strong>
</p>

<p>
This plan cannot be voted out and gives the Director the <strong>maximum possible share</strong>,
given the rules of the game and the rational behaviour of all participants.
</p>
```
NEW:
```
<p>
We return to the beginning. The Director knows what happens if his plan is rejected: in Scenario C each Senior Manager gets $10,000, while <strong>all Supervisors and all Field Workers get $0</strong>.
</p>

<p>
The Senior Managers’ votes are expensive, but he does not need them. Supervisors and Field Workers face a tie, nothing now or nothing later, so they vote “yes” to finish early:
</p>

<p>
<strong>1000 (Director) + 1000 (Supervisors) + 1000 (Field Workers) = 3000 &gt; 2000</strong>.
</p>

<p>
<strong>Director’s final plan:</strong> he keeps the whole <strong>$100,000</strong> and everyone else gets <strong>$0</strong>. No share can be larger, so the plan is optimal.
</p>

<p>
<strong>What if a tie is not enough?</strong> Suppose people vote “yes” only if they get at least 1 dollar more than they would get later. By the same backward reasoning the Director needs 1001 extra votes: he gives 1 dollar to each of the 100 Supervisors (1000 votes) and 1 dollar to one Field Worker who would otherwise get nothing (1 vote). He keeps <strong>$99,899</strong>.
</p>
```
Evidence: Backward induction, python ar1B: with the tie rule stated in the post itself («σε ισοπαλία, να τελειώσουν όσο το δυνατόν πιο γρήγορα») the 999 workers who get $0 in scenario B vote for free in C (1000+999 = 1999 > 1500), and all supervisors and workers get $0 in C, so they vote for free in the first round. solve(tie rule) = Supervisor 999, Manager 10000, Director 100000; solve(at least $1 more) = Director 99899. The published answer (Director $49,950) buys the most expensive votes and is not optimal.

OLD:
```
<li>How to compute the “<strong>value of a vote</strong>” in weighted voting systems.</li>
```
NEW:
```
<li>Why the cheapest votes belong to those who would be left with nothing at the next stage.</li>
```
Evidence: Backward induction, python ar1B: with the tie rule stated in the post itself («σε ισοπαλία, να τελειώσουν όσο το δυνατόν πιο γρήγορα») the 999 workers who get $0 in scenario B vote for free in C (1000+999 = 1999 > 1500), and all supervisors and workers get $0 in C, so they vote for free in the first round. solve(tie rule) = Supervisor 999, Manager 10000, Director 100000; solve(at least $1 more) = Director 99899. The published answer (Director $49,950) buys the most expensive votes and is not optimal.

OLD:
```
$100.000 / 1000 = $100
```
NEW:
```
100.000 / 1000 = 100 δολάρια
```
Evidence: The theme of the blog uses $…$ as inline math delimiters (live page: inlineMath: [['$', '$'], …]), so two dollar signs in one text run are swallowed and the text between them is set as a formula.

OLD:
```
τώρα, αντί για $100 αργότερα.
```
NEW:
```
τώρα, αντί για το ίδιο ποσό αργότερα.
```
Evidence: The theme of the blog uses $…$ as inline math delimiters (live page: inlineMath: [['$', '$'], …]), so two dollar signs in one text run are swallowed and the text between them is set as a formula.

OLD:
```
«$100 τώρα vs $100 μετά»
```
NEW:
```
«100 τώρα ή 100 μετά»
```
Evidence: The theme of the blog uses $…$ as inline math delimiters (live page: inlineMath: [['$', '$'], …]), so two dollar signs in one text run are swallowed and the text between them is set as a formula.

OLD:
```
($100.000 − $100) / 100 = $999
```
NEW:
```
(100.000 − 100) / 100 = 999 δολάρια
```
Evidence: The theme of the blog uses $…$ as inline math delimiters (live page: inlineMath: [['$', '$'], …]), so two dollar signs in one text run are swallowed and the text between them is set as a formula.

OLD:
```
$100,000 / 1000 = $100
```
NEW:
```
100,000 / 1000 = 100 dollars
```
Evidence: The theme of the blog uses $…$ as inline math delimiters (live page: inlineMath: [['$', '$'], …]), so two dollar signs in one text run are swallowed and the text between them is set as a formula.

OLD:
```
instead of $100 later.
```
NEW:
```
instead of the same amount later.
```
Evidence: The theme of the blog uses $…$ as inline math delimiters (live page: inlineMath: [['$', '$'], …]), so two dollar signs in one text run are swallowed and the text between them is set as a formula.

OLD:
```
“$100 now vs $100 later”
```
NEW:
```
“100 now vs 100 later”
```
Evidence: The theme of the blog uses $…$ as inline math delimiters (live page: inlineMath: [['$', '$'], …]), so two dollar signs in one text run are swallowed and the text between them is set as a formula.

OLD:
```
($100,000 − $100) / 100 = $999
```
NEW:
```
(100,000 − 100) / 100 = 999 dollars
```
Evidence: The theme of the blog uses $…$ as inline math delimiters (live page: inlineMath: [['$', '$'], …]), so two dollar signs in one text run are swallowed and the text between them is set as a formula.

## 26 — Το παιχνίδι του δειλού (Chicken Game): Πίνακας αποδόσεων και ισορροπίες Nash
OLD:
```
Το Chicken Game διαθέτει <strong>δύο Ισορροπίες Nash</strong>:
```
NEW:
```
Το Chicken Game διαθέτει <strong>δύο ισορροπίες Nash σε αμιγείς στρατηγικές</strong>:
```
Evidence: python: against an opponent who goes Straight with probability q, Straight pays −10q + (1−q) = 1 − 11q and Swerve pays −q; equal for q = 1/10 (both −1/10).

OLD:
```
Και οι δύο στρατηγικές αποτελούν σταθερές ισορροπίες, επειδή
```
NEW:
```
Και οι δύο συνδυασμοί αποτελούν ισορροπίες, επειδή
```
Evidence: Wording: an equilibrium is a pair of strategies.

OLD:
```
οδηγεί στην καταστροφική σύγκρουση και δεν μπορεί να θεωρηθεί ορθολογική ισορροπία.
```
NEW:
```
οδηγεί στην καταστροφική σύγκρουση και δεν είναι ισορροπία: όποιος αλλάξει μόνος του σε Swerve χάνει 1 αντί για 10.
</p>
<p>
Υπάρχει και μια τρίτη ισορροπία, σε <strong>μικτές στρατηγικές</strong>: με αυτές τις αποδόσεις, κάθε παίκτης επιλέγει Straight με πιθανότητα 1/10 και Swerve με πιθανότητα 9/10.
```
Evidence: python: against an opponent who goes Straight with probability q, Straight pays −10q + (1−q) = 1 − 11q and Swerve pays −q; equal for q = 1/10 (both −1/10).

OLD:
```
The Chicken Game has <strong>two Nash equilibria</strong>:
```
NEW:
```
The Chicken Game has <strong>two pure-strategy Nash equilibria</strong>:
```
Evidence: python: against an opponent who goes Straight with probability q, Straight pays −10q + (1−q) = 1 − 11q and Swerve pays −q; equal for q = 1/10 (both −1/10).

OLD:
```
leads to mutual destruction and is therefore not a rational equilibrium.
```
NEW:
```
leads to mutual destruction and is not an equilibrium: a player who switches alone to Swerve loses 1 instead of 10.
</p>
<p>
There is also a third equilibrium in <strong>mixed strategies</strong>: with these payoffs each player goes Straight with probability 1/10 and swerves with probability 9/10.
```
Evidence: python: against an opponent who goes Straight with probability q, Straight pays −10q + (1−q) = 1 − 11q and Swerve pays −q; equal for q = 1/10 (both −1/10).

## 28 — Λιοντάρια και ένα αρνί στο νησί: Για ποιο πλήθος λιονταριών επιβιώνει το αρνί;
OLD:
```
καλυμμένο με γρασίδι 🌿, αλλά όχι σε άλλα ζώα.
```
NEW:
```
καλυμμένο με γρασίδι 🌿, χωρίς άλλα ζώα.
```
Evidence: Text defect.

OLD:
```
Τι θα κάνουν τα λιοντάρια; Θα το φάνε ή όχι;
```
NEW:
```
Ένα μόνο λιοντάρι μπορεί να το φάει. Μετά το γεύμα όμως βαραίνει, αποκοιμιέται και γίνεται κι αυτό εύκολη λεία για τα υπόλοιπα, σαν να ήταν το ίδιο αρνί. Όλα τα λιοντάρια σκέφτονται λογικά και το ξέρουν. Τι θα κάνουν; Θα φάει κάποιο το αρνί ή όχι;
```
Evidence: python: eaten(n) = not eaten(n−1), eaten(0) = False → n = 1…8: T F T F T F T F. The argument needs the rule that the lion that eats becomes prey itself; the post did not state it.

OLD:
```
Αν ένα λιοντάρι φάει το αρνί, τότε το άλλο θα το φάει μετά 😱.
```
NEW:
```
Αν ένα λιοντάρι φάει το αρνί, αποκοιμιέται και το άλλο λιοντάρι θα φάει αυτό 😱.
```
Evidence: python: eaten(n) = not eaten(n−1), eaten(0) = False → n = 1…8: T F T F T F T F. The argument needs the rule that the lion that eats becomes prey itself; the post did not state it.

OLD:
```
Ένα λιοντάρι τρώει το αρνί, και τα υπόλοιπα δύο φοβούνται να το φάνε μετά.
```
NEW:
```
Ένα λιοντάρι τρώει το αρνί. Μένουν δύο ξύπνια λιοντάρια, όπως στην περίπτωση N=2, και κανένα δεν τολμά να φάει το κοιμισμένο.
```
Evidence: python: eaten(n) = not eaten(n−1), eaten(0) = False → n = 1…8: T F T F T F T F. The argument needs the rule that the lion that eats becomes prey itself; the post did not state it.

OLD:
```
τότε το παιχνίδι μοιάζει με το N=3, και το φαγητό λιοντάρι κινδυνεύει να φαγωθεί.
```
NEW:
```
τότε το παιχνίδι γίνεται ίδιο με το N=3, και το χορτάτο λιοντάρι θα φαγωθεί.
```
Evidence: python: eaten(n) = not eaten(n−1), eaten(0) = False → n = 1…8: T F T F T F T F. The argument needs the rule that the lion that eats becomes prey itself; the post did not state it.

OLD:
```
Αυτό το παζλ είναι ένα ωραίο παράδειγμα της θεωρίας παιγνίων και της αντίστροφης επαγωγής 🔄.
```
NEW:
```
Ο συλλογισμός αυτός, που ξεκινά από την πιο απλή περίπτωση και ανεβαίνει ένα λιοντάρι τη φορά, είναι ένα παράδειγμα οπισθοδρομικής επαγωγής (backward induction) 🔄.
```
Evidence: Names the method correctly.

## 29 — Θεωρία παιγνίων και συνεργασία: Δίλημμα του φυλακισμένου και κυνήγι του ελαφιού
OLD:
```
δίνει ακριβώς αυτό το πλαίσιο
```
NEW:
```
δίνει ένα τέτοιο πλαίσιο
```
Evidence: Softened.

OLD:
```
(μικρότερη ασφάλεια)
```
NEW:
```
(μικρότερη αλλά σίγουρη ανταμοιβή)
```
Evidence: In the stag hunt the hare is the smaller but safe payoff.

OLD:
```
έδειξε ότι σε κάθε παιχνίδι υπάρχουν σημεία ισορροπίας όπου
```
NEW:
```
έδειξε ότι κάθε παιχνίδι με πεπερασμένο πλήθος παικτών και στρατηγικών έχει τουλάχιστον μία ισορροπία, αν επιτρέψουμε και τυχαίες (μικτές) επιλογές. Σε μια ισορροπία
```
Evidence: Nash 1950: existence holds for finite games in mixed strategies (matching pennies has no pure equilibrium). https://mathworld.wolfram.com/NashEquilibrium.html

OLD:
```
κανείς δεν έχει κίνητρο να αλλάξει μόνος του στρατηγική. Ωστόσο
```
NEW:
```
κανείς δεν έχει κίνητρο να αλλάξει μόνος του στρατηγική. Στο Δίλημμα του Φυλακισμένου ισορροπία είναι να προδώσουν και οι δύο. Στο Κυνήγι του Ελαφιού οι βασικές ισορροπίες είναι δύο: και οι δύο ελάφι ή και οι δύο λαγό. Γενικά
```
Evidence: Direct check of the two payoff orders given in the post.

OLD:
```
Συμπέρασμα: Γιατί η Συνεργασία Είναι η Λογική Επιλογή
```
NEW:
```
Συμπέρασμα: Πότε η Συνεργασία Είναι η Λογική Επιλογή
```
Evidence: In the one-shot dilemma betrayal is the dominant strategy, as the post itself says («συμφέρει να προδώσω»); the old heading contradicts it.

OLD:
```
Η συνεργασία δεν είναι μόνο «ηθική» επιλογή· είναι συχνά και η πιο <strong data-end="4021" data-start="3989">λογική μαθηματική στρατηγική</strong>.
```
NEW:
```
Σε μία και μοναδική συνάντηση, το Δίλημμα του Φυλακισμένου δίνει κίνητρο για προδοσία. Όταν όμως οι ίδιοι παίκτες ξανασυναντιούνται, η συνεργασία μπορεί να είναι και η πιο <strong>συμφέρουσα στρατηγική</strong>, γιατί όποιος προδίδει σήμερα χάνει την εμπιστοσύνη αύριο.
```
Evidence: Same contradiction; cooperation can be an equilibrium in the repeated game (python: with payoffs 3 cooperation, 5 betrayal, 1 mutual betrayal, grim trigger holds for δ ≥ (5−3)/(5−1) = 0.5).

OLD:
```
οι εξισώσεις της θεωρίας παιγνίων λένε πως η συνεργασία μπορεί να είναι το πιο κερδοφόρο στοίχημα.
```
NEW:
```
η θεωρία παιγνίων δείχνει ότι η συνεργασία μπορεί να είναι το πιο κερδοφόρο στοίχημα, ειδικά όταν θα ξανασυναντήσεις τον άλλον.
```
Evidence: Softened.

## 32 — Κριτήριο χ²: Τύπος, βήματα και παράδειγμα με 60 ρίψεις ενός ζαριού
OLD:
```
Αν το Χ² είναι μικρό → αποδεχόμαστε το
```
NEW:
```
Αν το Χ² είναι μικρότερο από την κρίσιμη τιμή → δεν απορρίπτουμε το
```
Evidence: Not rejecting H₀ is not proof of H₀; the example of the post also says «δεν απορρίπτουμε».

OLD:
```
Αν το Χ² είναι μεγάλο → απορρίπτουμε το
```
NEW:
```
Αν το Χ² είναι μεγαλύτερο → απορρίπτουμε το
```
Evidence: Comparison is with the critical value.

OLD:
```
→ το ζάρι φαίνεται δίκαιο. ✅
```
NEW:
```
→ από τις 60 ρίψεις δεν προκύπτει ένδειξη ότι το ζάρι είναι «πειραγμένο». Αυτό δεν αποδεικνύει ότι είναι δίκαιο.
```
Evidence: python: Σ(O−10)²/10 for 8, 9, 12, 11, 10, 10 = 1.0; critical value χ²(5; 0.05) = 11.0705.

## 33 — Pair trading στο forex: Πώς λειτουργεί, τι είναι η συνολοκλήρωση και ποιοι οι κίνδυνοι
OLD:
```
Πώς οι έξυπνοι traders μετατρέπουν το χάος της αγοράς σε σταθερά κέρδη
```
NEW:
```
Πώς λειτουργεί η στρατηγική που ποντάρει στη σχέση δύο νομισμάτων και πού μπορεί να αποτύχει
```
Evidence: No strategy gives guaranteed profit. ESMA: «74-89% of retail accounts typically lose money on their investments» in CFDs, which include rolling spot forex (https://www.esma.europa.eu/node/84933, 2018, read through WebSearch).

OLD:
```
τότε κάθε μεγάλη απόκλιση μεταξύ τους είναι ευκαιρία.
```
NEW:
```
τότε μια μεγάλη απόκλιση μεταξύ τους αντιμετωπίζεται ως πιθανή ευκαιρία.
```
Evidence: No strategy gives guaranteed profit. ESMA: «74-89% of retail accounts typically lose money on their investments» in CFDs, which include rolling spot forex (https://www.esma.europa.eu/node/84933, 2018, read through WebSearch).

OLD:
```
το πιθανότερο είναι ότι θα επανέλθει στον ρυθμό του άλλου.
```
NEW:
```
ο trader υποθέτει ότι θα επανέλθει στον ρυθμό του άλλου. Η υπόθεση δεν είναι πάντα σωστή.
```
Evidence: No strategy gives guaranteed profit. ESMA: «74-89% of retail accounts typically lose money on their investments» in CFDs, which include rolling spot forex (https://www.esma.europa.eu/node/84933, 2018, read through WebSearch).

OLD:
```
δύο χρονοσειρές που ξεχωριστά μπορεί να είναι ασταθείς, αλλά η διαφορά τους μένει σταθερή γύρω από μια μέση τιμή.
```
NEW:
```
δύο χρονοσειρές που η καθεμία ξεχωριστά περιπλανιέται χωρίς σταθερό μέσο (δεν είναι στάσιμη), αλλά ένας κατάλληλος γραμμικός συνδυασμός τους είναι στάσιμος, δηλαδή ταλαντώνεται γύρω από μια μέση τιμή. Συνολοκλήρωση δεν σημαίνει απλώς υψηλή συσχέτιση.
```
Evidence: Definition: series integrated of order 1 with a linear combination integrated of order 0, https://en.wikipedia.org/w/index.php?title=Cointegration&action=raw

OLD:
```
Γιατί το χρησιμοποιούν οι έξυπνοι traders
```
NEW:
```
Γιατί το χρησιμοποιούν ορισμένοι traders
```
Evidence: Hype.

OLD:
```
Μειώνει τον κίνδυνο</strong>: επειδή είσαι ταυτόχρονα long και short, είσαι πιο προστατευμένος από τις μεγάλες κινήσεις της αγοράς.
```
NEW:
```
Μειώνει την έκθεση στην κοινή κίνηση</strong>: επειδή είσαι ταυτόχρονα long και short, οι κινήσεις που επηρεάζουν και τα δύο ζεύγη αντισταθμίζονται εν μέρει.
```
Evidence: No strategy gives guaranteed profit. ESMA: «74-89% of retail accounts typically lose money on their investments» in CFDs, which include rolling spot forex (https://www.esma.europa.eu/node/84933, 2018, read through WebSearch).

OLD:
```
Δίνει σταθερά κέρδη</strong> όταν εφαρμόζεται με πειθαρχία και καλή στατιστική ανάλυση.
```
NEW:
```
Ελέγχεται με στατιστική</strong>: η σχέση των δύο ζευγών μπορεί να δοκιμαστεί σε παλιά δεδομένα, χωρίς αυτό να εγγυάται ότι θα ισχύσει και στο μέλλον.
```
Evidence: No strategy gives guaranteed profit. ESMA: «74-89% of retail accounts typically lose money on their investments» in CFDs, which include rolling spot forex (https://www.esma.europa.eu/node/84933, 2018, read through WebSearch).

OLD:
```
📌 Με λίγα λόγια: Το Pair Trading είναι μια απόδειξη ότι η <strong data-end="2082" data-start="2062">μαθηματική σκέψη</strong> μπορεί να μετατρέψει το χάος των αγορών σε στρατηγική με λογική και συνέπεια.
```
NEW:
```
<strong>Πού βρίσκεται ο κίνδυνος:</strong> η σχέση δύο νομισμάτων μπορεί να σπάσει οριστικά, για παράδειγμα μετά από μια αλλαγή νομισματικής πολιτικής. Τότε η απόκλιση μεγαλώνει αντί να κλείσει, και η μόχλευση πολλαπλασιάζει τη ζημιά. Σύμφωνα με την ευρωπαϊκή αρχή ESMA (2018), το 74–89% των λογαριασμών ιδιωτών σε συμβόλαια CFD, στα οποία ανήκουν και πολλά προϊόντα forex, χάνει χρήματα.</p>
<p>Το κείμενο εξηγεί μια μαθηματική ιδέα. Δεν αποτελεί επενδυτική συμβουλή και δεν αντικαθιστά τη γνώμη ειδικού.
```
Evidence: No strategy gives guaranteed profit. ESMA: «74-89% of retail accounts typically lose money on their investments» in CFDs, which include rolling spot forex (https://www.esma.europa.eu/node/84933, 2018, read through WebSearch).

## 34 — Κινητοί μέσοι όροι 30 και 200 ημερών: Τι σημαίνει η τομή τους στο χρηματιστήριο;
OLD:
```
</a></div>Ανάμεσα στους πιο
```
NEW:
```
</a></div><p style="text-align: justify;">Στο διάγραμμα ο ΚΜΟ 30 (πράσινη γραμμή) μένει πάνω από τον ΚΜΟ 200 (μαύρη γραμμή) σε όλο το διάστημα όπου υπάρχουν και οι δύο, οπότε δεν σημειώνεται καμία τομή.</p>Ανάμεσα στους πιο
```
Evidence: Read from the picture: no Golden/Death Cross marker is drawn although the title says «Τομές»; the 200-day line starts only in October 2024.

OLD:
```
του ΚΜΟ 200 μπορεί να αποκαλύψει <strong
```
NEW:
```
του ΚΜΟ 200 θεωρείται στην τεχνική ανάλυση ένδειξη για <strong
```
Evidence: Softened: a moving average uses past prices only.

OLD:
```
Bearish Crossover</strong> (Σταυρός του Θανάτου):</h4>
```
NEW:
```
Bearish Crossover</strong> (Σταυρός του Θανάτου):</h4>
<p style="text-align: justify;">(Οι ονομασίες «Χρυσός Σταυρός» και «Σταυρός του Θανάτου» χρησιμοποιούνται συνήθως για τον ΚΜΟ 50 με τον ΚΜΟ 200. Εδώ εφαρμόζουμε την ίδια ιδέα με τον ΚΜΟ 30.)</p>
```
Evidence: https://my.stockcharts.com/articles/chartwatchers/2009/07/golden-cross.html and https://www.fidelity.com/viewpoints/active-investor/moving-averages (WebSearch excerpts): golden cross = 50-day above 200-day.

OLD:
```
Το 2009, μετά τη χρηματοπιστωτική κρίση, ο <strong data-end="1965" data-start="1947">Χρυσός Σταυρός</strong> στον S&amp;P 500 προηγήθηκε μιας <strong data-end="2018" data-start="1995">ισχυρής bull market</strong>.
```
NEW:
```
Στις 23 Ιουνίου 2009, μετά τη χρηματοπιστωτική κρίση, σχηματίστηκε <strong>Χρυσός Σταυρός</strong> (50/200) στον S&amp;P 500 και ακολούθησε πολυετής άνοδος. Το χαμηλό της κρίσης είχε ήδη περάσει, τον Μάρτιο του 2009.
```
Evidence: «the cross occurred on Tuesday, June 23, with the index closing at 895» (WebSearch excerpt, stockcharts/pensionpulse 2009)

OLD:
```
Το 2020, κατά την πανδημία COVID-19, ο <strong data-end="2084" data-start="2061">Σταυρός του Θανάτου</strong> εμφανίστηκε λίγο πριν την απότομη πτώση των αγορών.
```
NEW:
```
Το 2020, κατά την πανδημία COVID-19, ο <strong>Σταυρός του Θανάτου</strong> ήρθε αργά. Ο S&amp;P 500 έκανε κορυφή στις 19 Φεβρουαρίου και χαμηλό στις 23 Μαρτίου. Ο ΚΜΟ 30 έκοψε τον ΚΜΟ 200 στις 19 Μαρτίου, τέσσερις ημέρες πριν από το χαμηλό, και ο ΚΜΟ 50 στις 30 Μαρτίου, όταν η άνοδος είχε ήδη αρχίσει.
```
Evidence: Computed from daily closes FRED series SP500 (https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500): peak 2020-02-19 3386.15, low 2020-03-23 2237.4; SMA30 below SMA200 on 2020-03-19, SMA50 below SMA200 on 2020-03-30. The old text said the signal came before the fall.

OLD:
```
Φυσικά, δεν είναι αλάνθαστο σήμα, αλλά σε συνδυασμό με όγκο συναλλαγών και άλλα τεχνικά εργαλεία, αποκτά <strong data-end="2258" data-start="2243">μεγάλη αξία</strong>.
```
NEW:
```
Το παράδειγμα δείχνει το βασικό μειονέκτημα: οι κινητοί μέσοι υπολογίζονται από παλιές τιμές, άρα το σήμα έρχεται με καθυστέρηση και συχνά είναι λανθασμένο.
```
Evidence: Same computation.

OLD:
```
Στρατηγική είσοδο/έξοδο</strong> σε θέσεις
```
NEW:
```
Κανόνα εισόδου/εξόδου</strong> που ορίζεται από πριν
```
Evidence: Wording.

OLD:
```
Μείωση κινδύνου</strong> μέσω ξεκάθαρων τεχνικών σημάτων
```
NEW:
```
Πειθαρχία</strong> στις αποφάσεις, χωρίς εγγύηση για το αποτέλεσμα
```
Evidence: No risk reduction can be promised.

OLD:
```
Δείκτες όπως RSI, MACD, κ.ά.</p></li></ul>
```
NEW:
```
Δείκτες όπως RSI, MACD, κ.ά.</p></li></ul>
<p style="text-align: justify;">Το κείμενο έχει εκπαιδευτικό χαρακτήρα. Δεν αποτελεί επενδυτική συμβουλή και δεν αντικαθιστά τη γνώμη ειδικού.</p>
```
Evidence: Rule (d) of the brief.

## 35 — Η μεσότητα του Αριστοτέλη και ο μέσος όρος στα μαθηματικά: Ομοιότητες και διαφορές
OLD:
```
ελαχιστοποιεί τη συνολική απόκλιση από τις τιμές.
```
NEW:
```
οι αποκλίσεις των τιμών από αυτόν έχουν άθροισμα μηδέν, και το άθροισμα των τετραγώνων τους είναι το μικρότερο δυνατό.
```
Evidence: python: for 6, 8, 10 → −2+0+2 = 0; Σ(x−m)² is minimal at the mean, while Σ|x−m| is minimised by the median (e.g. 0, 0, 9: Σ|x−3| = 12 > Σ|x−0| = 9).

## 36 — Μαθηματικά στο Χάρβαρντ: Τι είναι το μάθημα MA5 και τι απαντούν στον Τραμπ;
OLD:
```
Πρόσφατες δηλώσεις του Προέδρου Τραμπ έχουν θέσει υπό αμφισβήτηση
```
NEW:
```
Τον Μάιο του 2025 δηλώσεις του Προέδρου Τραμπ έθεσαν υπό αμφισβήτηση
```
Evidence: Date made explicit; Washington Times 23 May 2025 and AP.

OLD:
```
να απαγορεύσει στο Χάρβαρντ την εγγραφή διεθνών φοιτητών, ισχυριζόμενος
```
NEW:
```
να απαγορεύσει στο Χάρβαρντ την εγγραφή διεθνών φοιτητών (απόφαση που δικαστήριο ανέστειλε την ίδια ημέρα), ισχυριζόμενος
```
Evidence: «The same day, a federal judge blocked the Trump administration from cutting off Harvard's foreign student enrollment» (WebSearch summary of Washington Times, 23 May 2025)

OLD:
```
Αυτές οι δηλώσεις έγιναν
```
NEW:
```
Λίγες ημέρες αργότερα είπε ότι το Χάρβαρντ θα διδάσκει μαθηματικά «όπως δύο και δύο κάνουν τέσσερα». Αυτές οι δηλώσεις έγιναν
```
Evidence: AP Fact Focus, May 2025 (copy https://www.ivycoach.com/press/associated-press/trumps-claims-about-remedial-math-at-harvard-dont-add-up/): «they’re going to teach low grade mathematics like two plus two is four»

OLD:
```
να είναι το νέο μάθημα Math MA5 που εισήγαγε το Χάρβαρντ.
```
NEW:
```
να είναι το μάθημα Math MA5, που το Χάρβαρντ εισήγαγε το φθινόπωρο του 2024.
```
Evidence: AP Fact Focus, May 2025 (copy https://www.ivycoach.com/press/associated-press/trumps-claims-about-remedial-math-at-harvard-dont-add-up/): «Mathematics MA5, which was introduced in the fall of 2024 as a new format for an existing course»

OLD:
```
Σύμφωνα με εξωτερικούς καθηγητές που διεξήγαγαν πλήρη ανασκόπηση του μαθηματικού τμήματος του Χάρβαρντ, "σε
```
NEW:
```
Ο Chris Rasmussen, καθηγητής στο San Diego State University και μέλος της ομάδας εξωτερικών καθηγητών που αξιολόγησε το μαθηματικό τμήμα του Χάρβαρντ, δήλωσε: "σε
```
Evidence: Boston Globe excerpt, 8 June 2025 (https://dianeravitch.net/2025/06/08/is-harvard-teaching-remedial-math-trump-says-it-is/): «Rasmussen — who was part of a team of outside professors that recently conducted a full review of Harvard’s math department — said “in no way is MA5 a remedial math course. It’s a rigorous calculus course.”»

OLD:
```
ειδικά σε μαθήματα του γυμνασίου όπως η άλγεβρα
```
NEW:
```
ειδικά σε μαθήματα των πρώτων τάξεων του λυκείου όπως η άλγεβρα
```
Evidence: Boston Globe excerpt, 8 June 2025 (https://dianeravitch.net/2025/06/08/is-harvard-teaching-remedial-math-trump-says-it-is/): «especially in early high school courses like algebra» (high school = λύκειο)

OLD:
```
Χρησιμοποιεί τεχνικές από την άλγεβρα του γυμνασίου
```
NEW:
```
Χρησιμοποιεί τεχνικές από τη σχολική άλγεβρα
```
Evidence: High-school algebra, see above.

OLD:
```
 - ίδιες εργασίες, ίδιες ώρες γραφείου, ίδιες εξετάσεις
```
NEW:
```
: ίδιες εργασίες, ίδιες ώρες γραφείου, ίδιες εξετάσεις
```
Evidence: The Crimson, 3 Sept 2024: «They’ll have the same psets, they’ll have the same office hours … they’ll take the same exams». Punctuation only.

OLD:
```
Οι εισακτέοι φοιτητές έχουν κατά μέσο όρο βαθμολογία SAT Math 750+</li>
<li class="whitespace-normal break-words" index="1" style="text-align: justify;">Αυτό σημαίνει ότι υπερτερούν έναντι του 95% όλων των υποψηφίων</li><li class="whitespace-normal break-words" index="1" style="text-align: justify;">Βρίσκονται στο κορυφαίο 5% των μαθηματικών επιδόσεων πανεθνικά</li>
<li class="whitespace-normal break-words" index="3" style="text-align: justify;">Οι περισσότεροι έχουν ολοκληρώσει 4 χρόνια μαθηματικών λυκείου</li>
```
NEW:
```
Η διάμεση βαθμολογία των εισακτέων στα μαθηματικά ήταν 790 στα 800 στο SAT και 35 στα 36 στο ACT (στοιχεία που δημοσίευσε το Associated Press τον Μάιο του 2025)</li>
```
Evidence: AP Fact Focus, May 2025 (copy https://www.ivycoach.com/press/associated-press/trumps-claims-about-remedial-math-at-harvard-dont-add-up/): «The median math score for the most recently enrolled undergraduate class at Harvard College was 790 out of 800 on the SATs and 35 out of 36 on the ACTs.» The old figures (750+, 95%, 4 years) could not be traced.

OLD:
```
 - Πιθανότατα το πιο απαιτητικό προπτυχιακό μάθημα μαθηματικών στον κόσμο
```
NEW:
```
 - μάθημα δύο εξαμήνων που έχει τη φήμη του πιο δύσκολου προπτυχιακού μαθήματος μαθηματικών
```
Evidence: «The course has gained a reputation for its difficulty»; WSJ 13 Dec 2026: «It's also known as the hardest math class in the world» https://en.wikipedia.org/w/index.php?title=Math_55&action=raw

OLD:
```
όπως ο Curtis McMullen, κάτοχος του βραβείου Fields Medal - το "Νόμπελ" των μαθηματικών.
```
NEW:
```
όπως ο Curtis McMullen, που τιμήθηκε με το Μετάλλιο Fields το 1998.
```
Evidence: «Cabot professor of mathematics at Harvard University. He was awarded the Fields Medal in 1998» https://en.wikipedia.org/w/index.php?title=Curtis_T._McMullen&action=raw

OLD:
```
"Η αφήγηση... είναι τόσο αποκομμένη από αυτό που συμβαίνει στην τάξη".
```
NEW:
```
"Όταν πρωτοακούστηκε ότι διδάσκουμε μαθηματικά για αναπλήρωση κενών, σκέφτηκα: αυτό είναι νέο για μένα και δεν θα ήξερα καν πώς να το κάνω. … Εμείς ασχολούμαστε με πολύ πιο προχωρημένα μαθηματικά".
```
Evidence: The old quotation could not be traced. Boston Globe excerpt, 8 June 2025 (https://dianeravitch.net/2025/06/08/is-harvard-teaching-remedial-math-trump-says-it-is/): «When this first came out about us teaching remedial math, I was like, ‘Well, this is news to me and I wouldn’t even know how to do it,’ … We focus on much more advanced mathematics.»

OLD:
```
Δεν διδάσκει μαθηματικά επιπέδου γυμνασίου
```
NEW:
```
Δεν προσφέρει στο Harvard College μάθημα βασικής αριθμητικής
```
Evidence: AP Fact Focus, May 2025 (copy https://www.ivycoach.com/press/associated-press/trumps-claims-about-remedial-math-at-harvard-dont-add-up/): «Harvard does not offer a remedial math class covering basic arithmetic»

OLD:
```
Προσφέρει αποκλειστικά μαθήματα πανεπιστημιακού επιπέδου
```
NEW:
```
Θεωρεί το MA5 κανονικό πανεπιστημιακό μάθημα λογισμού, με επιπλέον ώρες στήριξης
```
Evidence: AP Fact Focus, May 2025 (copy https://www.ivycoach.com/press/associated-press/trumps-claims-about-remedial-math-at-harvard-dont-add-up/): «Math MA5 is a college-level calculus class.» The Extension School does offer precalculus, so «αποκλειστικά» is too strong.

OLD:
```
Τα δεδομένα διαψεύδουν κατηγορηματικά τους ισχυρισμούς
```
NEW:
```
Τα διαθέσιμα στοιχεία δεν στηρίζουν τους ισχυρισμούς
```
Evidence: Neutral wording (politics).

OLD:
```
Τα στοιχεία αυτού του άρθρου βασίζονται σε επίσημες πηγές και δηλώσεις εκπροσώπων του Πανεπιστημίου Χάρβαρντ.
```
NEW:
```
Πηγές: Associated Press (έλεγχος γεγονότων, Μάιος 2025), The Boston Globe (Ιούνιος 2025), The Harvard Crimson (3 Σεπτεμβρίου 2024).
```
Evidence: The sources actually read.

OLD:
```
του Πανεπιστημίου Χάρβαρντ, ισχυριζόμενος ότι οι φοιτητές του
```
NEW:
```
του Πανεπιστημίου Χάρβαρντ. Ο Πρόεδρος ισχυρίστηκε ότι οι φοιτητές του
```
Evidence: Dangling participle.

## 37 — Μέσο μέγεθος τάξης: Γιατί ο κοσμήτορας και οι φοιτητές βρίσκουν άλλον μέσο όρο;
OLD:
```
οι εκπαιδευτικές συνεδρίες είναι θορυβώδεις και διάσπαρτες.
```
NEW:
```
τα μαθήματα είναι θορυβώδη και χαοτικά.
```
Evidence: Mistranslation; wording from the deleted duplicate ar1#38.

OLD:
```
και 2 μεγάλες διαλέξεις με 100 φοιτητές η καθεμία.
```
NEW:
```
και 2 μεγάλες διαλέξεις με 100 φοιτητές η καθεμία. Κάθε φοιτητής παρακολουθεί ένα μόνο μάθημα.
```
Evidence: Needed for 360 students = 16·10 + 2·100.

OLD:
```
ο μέσος αριθμός συμφοιτητών είναι 60, πολύ μεγαλύτερος
```
NEW:
```
το μέσο μέγεθος τάξης είναι 60 (δηλαδή 59 συμφοιτητές), πολύ μεγαλύτερο
```
Evidence: python: 21600/360 = 60 is the class size; (160·9 + 200·99)/360 = 59 classmates.

OLD:
```
Οι φοιτητές όμως βιώνουν τον μέσο όρο <strong data-end="2807" data-start="2783">των συμφοιτητών τους</strong>, που είναι μια βαρυσήμαντη μέση τιμή όπου οι μεγαλύτερες τάξεις έχουν μεγαλύτερο βάρος.
```
NEW:
```
Οι φοιτητές όμως βιώνουν το μέγεθος <strong>της δικής τους τάξης</strong>, και αυτό οδηγεί σε έναν σταθμισμένο μέσο, όπου οι μεγάλες τάξεις έχουν μεγαλύτερο βάρος. Από τους 360 φοιτητές οι 200, δηλαδή το 55,6%, βρίσκονται σε διάλεξη των 100 ατόμων.
```
Evidence: «βαρυσήμαντη μέση τιμή» is a mistranslation of weighted mean; 200/360 = 0.5556 (sentence taken over from ar1#38).

OLD:
```
Αυτή η διαφορά στην οπτική οφείλεται σε ένα μαθηματικό φαινόμενο γνωστό ως <strong data-end="3009" data-start="2972">παράδοξο του μέσου όρου των φίλων</strong> (friendship paradox) ή πιο γενικά ως διαφορά ανάμεσα στον μέσο όρο των ομάδων και στον μέσο όρο των ατόμων μέσα σε αυτές.
```
NEW:
```
Το φαινόμενο λέγεται <strong>παράδοξο της επιθεώρησης</strong> (inspection paradox) ή δειγματοληψία με βάρος το μέγεθος: όταν ρωτάμε τυχαίους ανθρώπους, πέφτουμε πιο συχνά σε μέλη μεγάλων ομάδων. Συγγενικό είναι και το παράδοξο της φιλίας (friendship paradox): κατά μέσο όρο οι φίλοι μας έχουν περισσότερους φίλους από εμάς.
```
Evidence: The friendship paradox is a relative, not the name of this effect; the class-size case is the standard example of the inspection paradox, redirect «Inspection paradox» → «Renewal theory#The inspection paradox» (https://en.wikipedia.org/w/index.php?title=Inspection_paradox&action=raw); blog post 59471802674151099 uses the same name.

OLD:
```
ενώ οι φοιτητές βιώνουν τον μέσο όρο συμφοιτητών τους.
```
NEW:
```
ενώ οι φοιτητές βιώνουν τον μέσο όρο ανά άτομο.
```
Evidence: Same.

## 39 — Ζέντια, η επινοημένη χώρα της NSA: Οι χάρτες του Λάμπρου Καλλίμαχου
OLD:
```
θαλάσσια τέρατα στα παράλια του.
```
NEW:
```
θαλάσσια τέρατα στα παράλιά του.
```
Evidence: Accent.

OLD:
```
ενός εκπληκτικού ανθρώπου.
```
NEW:
```
ενός ανθρώπου.
```
Evidence: Hype.

OLD:
```
Λάμπρος Ντ. Καλλιμάχος</strong> (1910-1977)
```
NEW:
```
Λάμπρος Δ. Καλλίμαχος</strong> (1910–1977)
```
Evidence: Greek name Καλλίμαχος; D. = Demetrios (Δ.): «Lambros Demetrios Callimahos» https://en.wikipedia.org/w/index.php?title=Lambros_D._Callimahos&action=raw

OLD:
```
σπούδασε νομικά στο Rutgers και μουσική στη Juilliard. Έπαιξε φλάουτο στο Carnegie Hall πριν
```
NEW:
```
μετανάστευσε στις ΗΠΑ σε ηλικία τεσσάρων ετών και σπούδασε νομικά στο Rutgers και μουσική στη Juilliard. Το 1938 έδωσε ρεσιτάλ φλάουτου στο Carnegie Hall. Το 1941 κατατάχθηκε στον αμερικανικό στρατό, πριν
```
Evidence: «the family emigrated to the United States when he was four» (Wikipedia); «made musical history when he gave an all-flute recital at Carnegie Hall a year later [1938]» https://honor365.org/ltc-lambros-d-callimahos/

OLD:
```
Στη δεκαετία του 1950, ο Καλλιμάχος δημιούργησε
```
NEW:
```
Στη δεκαετία του 1950, ο Καλλίμαχος δημιούργησε
```
Evidence: Name.

OLD:
```
"υποκλαπέντα" ραδιοφωνικά μηνύματα από αυτήν την επινοημένη χώρα.
```
NEW:
```
375 "υποκλαπέντα" ραδιοφωνικά μηνύματα από αυτήν την επινοημένη χώρα.
```
Evidence: «The scenario involves 375 radio messages» https://en.wikipedia.org/w/index.php?title=Zendian_problem&action=raw

OLD:
```
διακοσμητικά στοιχεία όπως ροδόπλοες με ιππόκαμπους
```
NEW:
```
διακοσμητικά στοιχεία, όπως ένα ανεμολόγιο με ιππόκαμπο στο κέντρο
```
Evidence: «ροδόπλοες» is not a Greek word; the picture ar1i/39_00.jpg shows one compass rose with a seahorse in the middle.

OLD:
```
που ο Καλλιμάχος χρησιμοποιούσε
```
NEW:
```
που ο Καλλίμαχος χρησιμοποιούσε
```
Evidence: Name.

OLD:
```
Σήμερα, οι χάρτες της Ζέντια κρέμονται στο Εθνικό Μουσείο Κρυπτολογίας
```
NEW:
```
Ένας μεγάλος χάρτης της Ζέντια κρέμεται στη βιβλιοθήκη του Εθνικού Μουσείου Κρυπτολογίας των ΗΠΑ
```
Evidence: «A large print showing the fictional nation of Zendia hangs on the wall of the library at the National Cryptologic Museum» https://en.wikipedia.org/w/index.php?title=Zendian_problem&action=raw

OLD:
```
κάποιοι από τους καλύτερους κρυπταναλυτές του κόσμου.
```
NEW:
```
κρυπταναλυτές της NSA.
```
Evidence: Unsupported superlative.

## 40 — Το ψηφοδέλτιο του 1938 στην Αυστρία: Μεγάλο «Ναι», μικρό «Όχι» και η θεωρία nudge
OLD:
```
Το <strong data-end="181" data-start="145">δημοψήφισμα στην Αυστρία το 1938</strong>, που αφορούσε την επανένωση με τη Γερμανία υπό τον Adolf Hitler, αποτελεί χαρακτηριστικό παράδειγμα της λεγόμενης <strong data-end="312" data-start="296"><a data-preview="" href="https://www.google.com/search?ved=1t:260882&amp;q=define+Nudge+Theory&amp;bbid=7136655045781905113&amp;bpid=6455768675066111958" target="_blank">Nudge Theory</a></strong>. Στο ψηφοδέλτιο, το «Ναι» παρουσιαζόταν με έναν <strong data-end="379" data-start="361">τεράστιο κύκλο</strong> αριστερά, ενώ το «Όχι» με έναν <strong data-end="435" data-start="411">πολύ μικρότερο κύκλο</strong> δεξιά.
```
NEW:
```
Στις 10 Απριλίου 1938, έναν μήνα μετά την είσοδο του γερμανικού στρατού στην Αυστρία, οι Ναζί οργάνωσαν δημοψήφισμα για την προσάρτησή της στη Γερμανία (Anschluss) και για τη λίστα του Adolf Hitler. Στο ψηφοδέλτιο, το «Ναι» (Ja) είχε έναν <strong>μεγάλο κύκλο</strong> στο κέντρο, ενώ το «Όχι» (Nein) έναν <strong>πολύ μικρότερο κύκλο</strong> στην άκρη δεξιά. Το ψηφοδέλτιο αναφέρεται συχνά ως ακραίο παράδειγμα για το πώς ο σχεδιασμός σπρώχνει προς μια απάντηση, και συνδέεται με τη σημερινή <strong>Nudge Theory</strong>.
```
Evidence: Picture 40_00: the Ja circle is in the middle, not on the left. «A sham referendum on the Anschluss … held in German-occupied Austria on 10 April 1938»; «The ballots featured a large circle for "yes" votes and a small one for "no" votes, as a nudge to direct the vote» https://en.wikipedia.org/w/index.php?title=1938_Austrian_Anschluss_referendum&action=raw

OLD:
```
Η διαφορά στο μέγεθος και στη θέση των επιλογών δεν αφαίρεσε τυπικά την ελευθερία επιλογής, αλλά <strong data-end="568" data-start="543">καθοδήγησε ψυχολογικά</strong> τους ψηφοφόρους προς την «επιθυμητή» απάντηση.
```
NEW:
```
Η ψηφοφορία δεν ήταν ελεύθερη. Περίπου 360.000 άνθρωποι, το 8% του εκλογικού σώματος, αποκλείστηκαν (Εβραίοι, Ρομά, πολιτικοί αντίπαλοι), είχαν προηγηθεί μαζικές συλλήψεις και η μυστικότητα της ψήφου ήταν στην πράξη ανύπαρκτη. Το επίσημο αποτέλεσμα ήταν 99,73% υπέρ. Ο σχεδιασμός του ψηφοδελτίου ήταν λοιπόν μόνο ένα μέρος μιας πολύ βαρύτερης πίεσης.
```
Evidence: «Hitler's forces suppressed all opposition»; «abrogation of the voting rights of around 360,000 people (8% of the eligible voting population)»; «The secrecy of the ballot was in practice non-existent»; «99.73% of voters in favour» https://en.wikipedia.org/w/index.php?title=1938_Austrian_Anschluss_referendum&action=raw . The old text claimed that freedom of choice was formally intact.

OLD:
```
</strong> (Θεωρία του «Σπρωξίματος») υποστηρίζει
```
NEW:
```
</strong> (θεωρία της «ώθησης»), γνωστή από το βιβλίο <em>Nudge</em> των Richard Thaler και Cass Sunstein (2008), υποστηρίζει
```
Evidence: «In 2008, Richard Thaler and Cass Sunstein's book Nudge … brought nudge theory to prominence» https://en.wikipedia.org/w/index.php?title=Nudge_theory&action=raw

OLD:
```
Αν και το παράδειγμα του 1938 είναι <strong data-end="1238" data-start="1204">προπαγανδιστικό και χειριστικό</strong>, η ίδια αρχή
```
NEW:
```
Το παράδειγμα του 1938 είναι <strong>προπαγάνδα υπό καταναγκασμό</strong>, άρα όχι nudge με τη σημερινή έννοια. Η ίδια ιδέα του σχεδιασμού, όμως,
```
Evidence: Consistency with the definition («χωρίς καταναγκασμό») given in the post.

## 41 — Backfire effect: Κάνουν οι αποδείξεις κάποιον πιο σίγουρο για το λάθος του;
OLD:
```
είναι η τάση μας να <b>κρατιόμαστε ακόμη πιο σφιχτά</b> από μια πεποίθηση,
  όταν
```
NEW:
```
είναι η ονομασία για την περίπτωση όπου κάποιος <b>κρατιέται ακόμη πιο σφιχτά</b> από μια πεποίθηση,
  όταν
```
Evidence: Swire-Thompson, DeGutis & Lazer 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7462781/ : «We suggest that backfire effects are not a robust empirical phenomenon»; Wood & Porter 2019: «10,100 participants with 52 different issues … no cases of backfire were detected» https://en.wikipedia.org/w/index.php?title=Confirmation_bias&action=raw

OLD:
```
κάποιος μας παρουσιάζει στοιχεία που τη διαψεύδουν.</p>
```
NEW:
```
του παρουσιάζουν στοιχεία που τη διαψεύδουν.</p>
  <p>Πόσο συχνό είναι; Λιγότερο απ’ όσο πιστεύαμε. Οι Wood και Porter (2019) δοκίμασαν 52 θέματα σε 10.100 ανθρώπους και δεν βρήκαν καμία τέτοια περίπτωση, ενώ ανασκόπηση του 2020 (Swire-Thompson, DeGutis, Lazer) καταλήγει ότι το φαινόμενο δεν είναι σταθερό εμπειρικό εύρημα. Συνήθως μια καλή διόρθωση βοηθά, έστω και λίγο. Αυτό που ζούμε στις συζητήσεις είναι συχνότερα απλή αντίσταση, όχι ενίσχυση της λάθος πεποίθησης.</p>
```
Evidence: Swire-Thompson, DeGutis & Lazer 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7462781/ : «We suggest that backfire effects are not a robust empirical phenomenon»; Wood & Porter 2019: «10,100 participants with 52 different issues … no cases of backfire were detected» https://en.wikipedia.org/w/index.php?title=Confirmation_bias&action=raw

OLD:
```
Το Backfire Effect δεν είναι απλώς ένα ψυχολογικό “κόλπο”.
```
NEW:
```
Το Backfire Effect είναι πιο σπάνιο απ’ όσο λέγεται. Η δυσκολία να αλλάξουμε γνώμη, όμως, είναι πραγματική.
```
Evidence: Swire-Thompson, DeGutis & Lazer 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7462781/ : «We suggest that backfire effects are not a robust empirical phenomenon»; Wood & Porter 2019: «10,100 participants with 52 different issues … no cases of backfire were detected» https://en.wikipedia.org/w/index.php?title=Confirmation_bias&action=raw

OLD:
```
σχετικά με πολιτική παραπληροφόρηση.</p>
```
NEW:
```
σχετικά με πολιτική παραπληροφόρηση. Για τον επανέλεγχο: Wood &amp; Porter, “The Elusive Backfire Effect”, <i>Political Behavior</i> (2019)· Swire-Thompson, DeGutis &amp; Lazer (2020).</p>
```
Evidence: Swire-Thompson, DeGutis & Lazer 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7462781/ : «We suggest that backfire effects are not a robust empirical phenomenon»; Wood & Porter 2019: «10,100 participants with 52 different issues … no cases of backfire were detected» https://en.wikipedia.org/w/index.php?title=Confirmation_bias&action=raw

OLD:
```
is our tendency to hold on <b>even more strongly</b> to a belief
  when we’re presented with evidence that contradicts it.</p>
```
NEW:
```
is the name for cases where someone holds on <b>even more strongly</b> to a belief
  when presented with evidence that contradicts it.</p>
  <p>How common is it? Less than we used to think. Wood and Porter (2019) tested 52 issues on 10,100 people and found no such case, and a 2020 review (Swire-Thompson, DeGutis, Lazer) concludes that it is not a robust empirical phenomenon. A good correction usually helps, even if only a little. What we meet in conversations is more often plain resistance.</p>
```
Evidence: Swire-Thompson, DeGutis & Lazer 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7462781/ : «We suggest that backfire effects are not a robust empirical phenomenon»; Wood & Porter 2019: «10,100 participants with 52 different issues … no cases of backfire were detected» https://en.wikipedia.org/w/index.php?title=Confirmation_bias&action=raw

OLD:
```
The Backfire Effect is not just a psychological trick.
```
NEW:
```
The Backfire Effect is rarer than people say. The difficulty of changing our minds, however, is real.
```
Evidence: Swire-Thompson, DeGutis & Lazer 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7462781/ : «We suggest that backfire effects are not a robust empirical phenomenon»; Wood & Porter 2019: «10,100 participants with 52 different issues … no cases of backfire were detected» https://en.wikipedia.org/w/index.php?title=Confirmation_bias&action=raw

OLD:
```
focused on political misinformation.</p>
```
NEW:
```
focused on political misinformation. For the re-tests see Wood &amp; Porter, “The Elusive Backfire Effect”, <i>Political Behavior</i> (2019), and Swire-Thompson, DeGutis &amp; Lazer (2020).</p>
```
Evidence: Swire-Thompson, DeGutis & Lazer 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7462781/ : «We suggest that backfire effects are not a robust empirical phenomenon»; Wood & Porter 2019: «10,100 participants with 52 different issues … no cases of backfire were detected» https://en.wikipedia.org/w/index.php?title=Confirmation_bias&action=raw

OLD:
```
<div style="text-align: center;">
  <a href="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj8jgNFpprLGbZ0Bq_RPdgaBzND6fvFIGtkllWT-6lmuUl9LhHWItsyNeEQ_y96neloa3qpwaqGiIepkkjNs_hVzTQPzPP7JkRPl5vjPLhudO2iMofxCq-YNxH1H1r9SXWpE6TUzfO-v8jRad6mXuMdbDBnivijmaQkl0Jz5B0NvD7UhQT4qRG07ff3dbeZ/s1024/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" style="margin-left: 1em; margin-right: 1em;">
    <img alt="Backfire Effect illustration" border="0" data-original-height="1024" data-original-width="1024" height="520" src="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj8jgNFpprLGbZ0Bq_RPdgaBzND6fvFIGtkllWT-6lmuUl9LhHWItsyNeEQ_y96neloa3qpwaqGiIepkkjNs_hVzTQPzPP7JkRPl5vjPLhudO2iMofxCq-YNxH1H1r9SXWpE6TUzfO-v8jRad6mXuMdbDBnivijmaQkl0Jz5B0NvD7UhQT4qRG07ff3dbeZ/w640-h640/%CE%A7%CF%89%CF%81%CE%AF%CF%82%20%CF%84%CE%AF%CF%84%CE%BB%CE%BF.png" width="520" />
  </a>
</div>
```
NEW:
```

```
Evidence: IMG: garbled letters in the AI picture («COSNITIVE BAXY», «CONITIVE BALSS», «COFENTVE MAATS»). If the owner wants a picture, a clean one must replace it.

## 42 — Ένα τρίτο υπέρ, ένα τρίτο κατά: Γιατί στην πολιτική κρίνει το μεσαίο τρίτο;
OLD:
```
Υπάρχει μια απλή ιδέα – σχεδόν μαθηματική – που βοηθά
```
NEW:
```
Υπάρχει μια απλή ιδέα που βοηθά
```
Evidence: No study or author for a «1/3–2/3 theory» could be found (WebSearch); it is a rule of thumb, so it must be named so.

OLD:
```
και τους κοινωνικούς διχασμούς.</p>
```
NEW:
```
και τους κοινωνικούς διχασμούς. Δεν είναι επιστημονική θεωρία με αποδείξεις, αλλά ένας πρόχειρος κανόνας. Τα πραγματικά μερίδια αλλάζουν από θέμα σε θέμα.</p>
```
Evidence: No study or author for a «1/3–2/3 theory» could be found (WebSearch); it is a rule of thumb, so it must be named so.

OLD:
```
<b>οι “σίγουροι” δεν αλλάζουν ποτέ γνώμη</b>
```
NEW:
```
<b>οι “σίγουροι” δύσκολα αλλάζουν γνώμη</b>
```
Evidence: Overstated («ποτέ»).

OLD:
```
εμφανίζεται συχνά αυτό το μοτίβο:
```
NEW:
```
μπορούμε να τη χωρίσουμε χονδρικά έτσι:
```
Evidence: No study or author for a «1/3–2/3 theory» could be found (WebSearch); it is a rule of thumb, so it must be named so.

OLD:
```
οι δύο “σίγουροι” πόλοι μοιράζονται περίπου ένα 60–70%.
```
NEW:
```
σύμφωνα με αυτό το σχήμα, οι δύο “σίγουροι” πόλοι μαζί κάνουν περίπου τα 2/3.
```
Evidence: 2 × 1/3 = 66.7%; the range «60–70%» had no source.

OLD:
```
Η νίκη κρίνεται στο <b>υπόλοιπο 30–40%</b> που δεν είναι “κλειδωμένο”.
```
NEW:
```
Η νίκη κρίνεται στο <b>υπόλοιπο 1/3</b> που δεν είναι “κλειδωμένο”.
```
Evidence: Same.

OLD:
```
Αρκεί να μετακινηθεί το 10% του μεσαίου 1/3<br />
      για να αλλάξει το τελικό αποτέλεσμα δραματικά.
```
NEW:
```
Το 10% του μεσαίου 1/3 είναι περίπου το 3,3% όλων των ψηφοφόρων.<br />
      Αν αυτοί αλλάξουν στρατόπεδο, η διαφορά των δύο πλευρών αλλάζει κατά 6,7 μονάδες, αρκετά για να κρίνουν μια οριακή αναμέτρηση.
```
Evidence: python: 10% of one third = 3.33% of all voters; if they choose A instead of abstaining the margin changes by 3.33 points, if they switch from A to B by 6.67.

OLD:
```
Το μοτίβο 1/3–1/3–1/3 εμφανίζεται συχνά σε:
```
NEW:
```
Το σχήμα 1/3–1/3–1/3 χρησιμοποιείται ως χονδρική εικόνα σε:
```
Evidence: No study or author for a «1/3–2/3 theory» could be found (WebSearch); it is a rule of thumb, so it must be named so.

OLD:
```
There is a simple idea — almost mathematical — that helps explain polarization, elections, referendums, and social conflicts.
```
NEW:
```
There is a simple idea that helps explain polarization, elections, referendums, and social conflicts. It is a rough rule of thumb, not a proven theory: the real shares change from issue to issue.
```
Evidence: No study or author for a «1/3–2/3 theory» could be found (WebSearch); it is a rule of thumb, so it must be named so.

OLD:
```
societies often split like this:
```
NEW:
```
we can roughly split society like this:
```
Evidence: No study or author for a «1/3–2/3 theory» could be found (WebSearch); it is a rule of thumb, so it must be named so.

OLD:
```
Moving just 10% of the middle third<br />
      can dramatically flip the final result.
```
NEW:
```
10% of the middle third is about 3.3% of all voters.<br />
      If they switch sides, the gap between the two camps changes by 6.7 points, enough to decide a close contest.
```
Evidence: python: 10% of one third = 3.33% of all voters; if they choose A instead of abstaining the margin changes by 3.33 points, if they switch from A to B by 6.67.

OLD:
```
This 1/3–1/3–1/3 pattern appears in:
```
NEW:
```
This 1/3–1/3–1/3 picture is used as a rough sketch for:
```
Evidence: No study or author for a «1/3–2/3 theory» could be found (WebSearch); it is a rule of thumb, so it must be named so.

## 43 — Ποσοστά, ποσοστιαίες μονάδες και ψήφος: Γιατί η δημοκρατία χρειάζεται μαθηματικά
OLD:
```
Είναι <strong data-end="936" data-start="889">ένδειξη μειωμένης ικανότητας λογικής σκέψης</strong>.<br
```
NEW:
```
Μπορεί να δυσκολέψει και τον <strong>έλεγχο ενός επιχειρήματος</strong>.<br
```
Evidence: Overstated: failing at arithmetic is not proof of reduced logical ability.

OLD:
```
σε όσα του παρουσιάζονται ως αλήθειες.</p>
```
NEW:
```
σε όσα του παρουσιάζονται ως αλήθειες.<br />
Παράδειγμα: από ανεργία 10%, μια μείωση <em>κατά 2%</em> οδηγεί στο 9,8%, ενώ μια μείωση <em>κατά 2 ποσοστιαίες μονάδες</em> οδηγεί στο 8%.</p>
```
Evidence: python: 10·0.98 = 9.8; 10 − 2 = 8. The post announced the trick without explaining it.

## 44 — «Οὐ γὰρ πείσεις, οὐδ᾽ ἢν πείσῃς»: Γιατί τα επιχειρήματα δεν αλλάζουν πολιτική γνώμη;
OLD:
```
</a></div>🏛️ «Οὔ με πείσεις, κἂν μὲ πείσῃς»: Γιατί
```
NEW:
```
</a></div>«Οὐ γὰρ πείσεις, οὐδ᾽ ἢν πείσῃς»: Γιατί
```
Evidence: Aristophanes, Plutus, line 600: «οὐ γὰρ πείσεις, οὐδʼ ἢν πείσῃς.» (Perseus tlg0019.tlg011, https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/master/data/tlg0019/tlg011/tlg0019.tlg011.perseus-grc2.xml ; also el.wikisource «Πλούτος»). The popular form is a later variant, and «Οὔ» has a wrong accent.

OLD:
```
Η περίφημη φράση από τον <em>Πλούτο</em> του Αριστοφάνη —«δεν θα με πείσεις,
ακόμη κι αν με πείσεις»—
```
NEW:
```
Η περίφημη φράση από τον <em>Πλούτο</em> του Αριστοφάνη (στίχος 600) —«δεν θα με πείσεις,
ακόμη κι αν με πείσεις», γνωστή σήμερα και ως «οὐ με πείσεις, κἂν με πείσῃς»—
```
Evidence: Same source, line 600.

OLD:
```
 :chatgpt-content-reference{index="0"}
```
NEW:
```

```
Evidence: AI residue.

OLD:
```
 :chatgpt-content-reference{index="1"}
```
NEW:
```

```
Evidence: AI residue.

OLD:
```
 :chatgpt-content-reference{index="2"}
```
NEW:
```

```
Evidence: AI residue.

OLD:
```
Η έρευνα έχει καταγράψει ισχυρή <strong
```
NEW:
```
Η έρευνα έχει καταγράψει σταθερή <strong
```
Evidence: Ditto et al. 2025, abstract: «Partisans display systematic tendencies to seek out, believe, and remember information that supports their political beliefs» https://api.crossref.org/works/10.1146/annurev-psych-030424-122723

OLD:
```
βρήκε ισχυρή κομματική μεροληψία και στις δύο πλευρές του πολιτικού
φάσματος που εξέτασε.
```
NEW:
```
με πάνω από 18.000 συμμετέχοντες (Ditto κ.ά.) βρήκε κομματική μεροληψία παρόμοιου μεγέθους σε φιλελεύθερους και συντηρητικούς.
```
Evidence: «51 experimental studies, involving over 18,000 participants … Mean overall partisan bias was robust (r = .245) … Liberals (r = .235) and conservatives (r = .255) showed no difference» https://api.crossref.org/works/10.1177/1745691617746796

OLD:
```
Annual Review of Psychology (2025) ·
```
NEW:
```
Annual Review of Psychology (2025) ·
Ditto et al., <em>At Least Bias Is Bipartisan</em>,
Perspectives on Psychological Science (2018) ·
```
Evidence: The source of the 51-study meta-analysis was missing; crossref 10.1177/1745691617746796, online 31 May 2018.

OLD:
```
1️⃣ 
```
NEW:
```
1. 
```
Evidence: Emoji in a heading.

OLD:
```
2️⃣ 
```
NEW:
```
2. 
```
Evidence: Emoji in a heading.

OLD:
```
3️⃣ 
```
NEW:
```
3. 
```
Evidence: Emoji in a heading.

OLD:
```
4️⃣ 
```
NEW:
```
4. 
```
Evidence: Emoji in a heading.

OLD:
```
5️⃣ 
```
NEW:
```
5. 
```
Evidence: Emoji in a heading.

## 45 — Γιατί οι ακραίες πολιτικές φωνές έχουν απήχηση; Φόβος, αλγόριθμοι και ταυτότητα
OLD:
```
Ένας ήρεμος επιστήμονας που εξηγεί τη σύνθετη πραγματικότητα της κλιματικής αλλαγής παίρνει 2.000 προβολές. Ένας πολιτικός που φωνάζει «για όλα φταίνε οι μετανάστες» παίρνει 2 εκατομμύρια.
```
NEW:
```
Ένας ήρεμος επιστήμονας που εξηγεί τη σύνθετη πραγματικότητα της κλιματικής αλλαγής μιλά συχνά σε μικρό κοινό. Ένας πολιτικός που φωνάζει «για όλα φταίνε οι μετανάστες» μπορεί να φτάσει σε πολύ μεγαλύτερο.
```
Evidence: The view counts (2.000 / 2 εκατομμύρια) are invented; no source.

OLD:
```
Ο ανθρώπινος εγκέφαλος δεν εξελίχθηκε για να κατανοεί πολυπαραγοντικά προβλήματα. Εξελίχθηκε για να επιβιώνει. Και η επιβίωση απαιτεί γρήγορες αποφάσεις.
```
NEW:
```
Ο ανθρώπινος εγκέφαλος χρησιμοποιεί συχνά γρήγορους, πρόχειρους κανόνες. Είναι χρήσιμοι όταν χρειάζεται άμεση απόφαση, αλλά μας δυσκολεύουν στα πολυπαραγοντικά προβλήματα.
```
Evidence: Softened to the System 1 / System 2 description, https://en.wikipedia.org/w/index.php?title=Nudge_theory&action=raw : «System 1 is fast, automatic … System 2 processing is slow, reflective»

OLD:
```
Είναι ψυχολογικά αναγκαία για κάποιον που
```
NEW:
```
Μπορεί να λειτουργεί ως ψυχολογική ανακούφιση για κάποιον που
```
Evidence: Overstated.

OLD:
```
Ο θυμός εξαπλώνεται έξι φορές πιο γρήγορα από το ουδέτερο περιεχόμενο στα social media. Αυτό δεν είναι σύμπτωμα. Είναι σχεδιασμός.
```
NEW:
```
Έρευνα σε εκατομμύρια αναρτήσεις του κινεζικού δικτύου Weibo βρήκε ότι ο θυμός μεταδίδεται ευκολότερα από τη χαρά, και μάλιστα ανάμεσα σε ανθρώπους με χαλαρούς δεσμούς.
```
Evidence: No source for «έξι φορές» about anger (the factor six belongs to false vs. true news, Vosoughi 2018). «based on the analysis of millions of tweets in Weibo … anger is more contagious than joy … anger travels easily along weaker ties than joy» https://arxiv.org/abs/1608.03656

OLD:
```
δεν μπορεί παρά να επιβραβεύει την υπερβολή.
```
NEW:
```
τείνει να επιβραβεύει την υπερβολή.
```
Evidence: Overstated.

OLD:
```
η τάση να δεχόμαστε μόνο ό,τι επιβεβαιώνει
```
NEW:
```
η τάση να αναζητούμε και να δεχόμαστε πιο εύκολα ό,τι επιβεβαιώνει
```
Evidence: https://en.wikipedia.org/w/index.php?title=Confirmation_bias&action=raw : tendency to search for, interpret, favor and recall information that confirms prior beliefs (not «only»).

OLD:
```
Οι αλγόριθμοι το μετατρέπουν σε <em>confirmation bubble</em>
```
NEW:
```
Οι αλγόριθμοι μπορούν να το ενισχύσουν και να δημιουργήσουν μια <em>filter bubble</em>
```
Evidence: The established term is «filter bubble» (Eli Pariser); «confirmation bubble» is not a term of psychology.

OLD:
```
χρησιμοποίησαν πανομοιότυπες τεχνικές.
```
NEW:
```
χρησιμοποίησαν παρόμοιες τεχνικές.
```
Evidence: Overstated.

OLD:
```
Η λογοκρισία δεν λειτουργεί. Δεν εξαλείφει τις ακραίες ιδέες — τις ωριμάζει σε περιθωριακούς χώρους, όπου γίνονται πιο σκληρές.
```
NEW:
```
Η λογοκρισία δεν εξαλείφει τις ακραίες ιδέες. Μπορεί να τις σπρώξει σε περιθωριακούς χώρους, όπου γίνονται πιο σκληρές.
```
Evidence: Opinion kept, absolute claim softened; «τις ωριμάζει» is wrong Greek.

OLD:
```
μέσω του Digital Services Act, αλλά
```
NEW:
```
με τον κανονισμό για τις ψηφιακές υπηρεσίες (Digital Services Act), που απαιτεί από τις πολύ μεγάλες πλατφόρμες να αξιολογούν τους κινδύνους των συστημάτων τους, αλλά
```
Evidence: European Commission: «they must identify, analyse, and assess systemic risks that are linked to their services» https://digital-strategy.ec.europa.eu/en/policies/dsa-vlops

## 46 — Μονοεδρικές περιφέρειες στην Ελλάδα: Τι θα άλλαζε στις εκλογές του 2004 και του 2023;
OLD:
```
χωρίς όμως να έχουν εφαρμοστεί ποτέ στην Ελλάδα,
```
NEW:
```
χωρίς να εφαρμόζονται σήμερα στην Ελλάδα,
```
Evidence: «Never» could not be confirmed: Greece voted with majoritarian narrow districts in 1928 («Πλειοψηφικό με στενή περιφέρεια», Δαφνής, el.wikipedia «Ελληνικές βουλευτικές εκλογές 1928»). Present wording is safe.

OLD:
```
ευνοεί συστηματικά το πρώτο κόμμα
και οδηγεί σε <strong>διπολικό πολιτικό σκηνικό</strong>.
```
NEW:
```
ευνοεί συνήθως το πρώτο κόμμα
και τείνει να οδηγεί σε <strong>διπολικό πολιτικό σκηνικό</strong> (νόμος του Duverger).
```
Evidence: Duverger's law is a tendency with exceptions (UK, India, Canada).

OLD:
```
Η Νέα Δημοκρατία κατέλαβε την <strong>πρώτη θέση σχεδόν σε όλες τις εκλογικές περιφέρειες</strong>,
```
NEW:
```
Η Νέα Δημοκρατία κατέλαβε την <strong>πρώτη θέση στις 58 από τις 59 εκλογικές περιφέρειες</strong> (εξαίρεση η Ροδόπη, όπου πρώτος ήρθε ο ΣΥΡΙΖΑ με 33,60%),
```
Evidence: Table of results by constituency, 59 rows, only Rhodope won by Syriza («28.89 … 33.60») https://en.wikipedia.org/w/index.php?title=June_2023_Greek_parliamentary_election&action=raw

OLD:
```
Μια ρεαλιστική υποθετική εκτίμηση θα μπορούσε να είναι:
```
NEW:
```
Ακριβής υπολογισμός δεν γίνεται, γιατί οι 300 περιφέρειες δεν έχουν χαραχθεί. Μια χονδρική, ενδεικτική εκτίμηση του άρθρου είναι:
```
Evidence: The seat ranges have no source or method; they are now labelled as rough estimates.

OLD:
```
θα μπορούσε να ελέγχει <strong>πάνω από το 85–90% της Βουλής</strong>.
```
NEW:
```
θα μπορούσε να ελέγχει <strong>γύρω στο 87–93% της Βουλής</strong>.
```
Evidence: 260/300 = 86.7%, 280/300 = 93.3% (python).

OLD:
```
η αριθμητική μειώνεται,
αλλά η συγκέντρωση ισχύος ενισχύεται.
```
NEW:
```
αλλάζουν οι απόλυτοι αριθμοί, όχι όμως η γενική εικόνα (ενδεικτικά, επίσης χονδρικά):
```
Evidence: 165/200 = 82.5%, 180/200 = 90%: a smaller share than 86.7–93.3% with 300 seats, so «ενισχύεται» contradicts the numbers of the post.

OLD:
```
Κάθε έδρα αντιστοιχεί πλέον στο <strong>0,5% της Βουλής</strong>,
καθιστώντας το σύστημα ακόμη πιο συγκεντρωτικό.
```
NEW:
```
Κάθε έδρα αντιστοιχεί πλέον στο <strong>0,5% της Βουλής</strong> και το πρώτο κόμμα θα είχε περίπου το 82–90% των εδρών.
```
Evidence: 165/200 = 82.5%, 180/200 = 90%.

OLD:
```
Παρά την ύπαρξη πέντε κομμάτων στη Βουλή,
```
NEW:
```
Στη Βουλή μπήκαν τότε τέσσερα κόμματα, γιατί ο ΛΑΟΣ έμεινε κάτω από το όριο του 3%. Παρ’ όλα αυτά,
```
Evidence: ND 165, PASOK 117, KKE 12, Synaspismos 6, Popular Orthodox Rally 0 seats https://en.wikipedia.org/w/index.php?title=2004_Greek_parliamentary_election&action=raw

OLD:
```
Μια ρεαλιστική υποθετική κατανομή:
```
NEW:
```
Μια χονδρική, υποθετική κατανομή:
```
Evidence: As above.

OLD:
```
Κόμματα με <strong>σχεδόν 10% συνολικά</strong>

```
NEW:
```
Κόμματα με <strong>πάνω από 11% συνολικά</strong> (ΚΚΕ, Συνασπισμός, ΛΑΟΣ)

```
Evidence: 5.90 + 3.26 + 2.19 = 11.35.

OLD:
```
Το παράδειγμα του 2004 δείχνει καθαρά ότι
οι μονοεδρικές περιφέρειες
<strong
```
NEW:
```
Το υποθετικό παράδειγμα του 2004 δείχνει ότι
οι μονοεδρικές περιφέρειες
<strong
```
Evidence: A hypothetical example cannot «show clearly».

## 47 — Δεύτερη κάλπη και αποχή: Ελλάδα 2023, Βουλγαρία 2021, Ισπανία 2019 και δημοσκοπήσεις
OLD:
```
<strong>Interview, ALCO, Prorata,
MRB και Veritable Polls</strong>.
```
NEW:
```
<strong>Interview, ALCO, Prorata,
MRB και Veritable Polls</strong>, με έρευνα πεδίου
από 16 Νοεμβρίου έως 5 Δεκεμβρίου 2026.
```
Evidence: https://en.wikipedia.org/w/index.php?title=Opinion_polling_for_the_2027_Greek_parliamentary_election&action=raw and https://sondagio.com/el-gr/dimoskopiseis-ekloges-2027/ : Veritable 16–26 Nov, MRB 20–27 Nov, Prorata 25 Nov–2 Dec, Alco/Alpha 1–5 Dec, Interview/Political 2–5 Dec 2026.

OLD:
```
4,42%
```
NEW:
```
4,30%
```
Evidence: https://en.wikipedia.org/w/index.php?title=Opinion_polling_for_the_2027_Greek_parliamentary_election&action=raw and https://sondagio.com/el-gr/dimoskopiseis-ekloges-2027/ : 4.4, 3.2, 6.3, 3.5, 4.1 → 4.30 (python). The other averages of the table were recomputed from the same five polls and are right.

OLD:
```
4,16%
```
NEW:
```
4,28%
```
Evidence: https://en.wikipedia.org/w/index.php?title=Opinion_polling_for_the_2027_Greek_parliamentary_election&action=raw and https://sondagio.com/el-gr/dimoskopiseis-ekloges-2027/ : 4.9, 3.3, 3.4, 3.5, 6.3 → 4.28 (python).

OLD:
```
<strong>50,6%</strong>
```
NEW:
```
<strong>49,1%</strong>
```
Evidence: Turnout 49.10%, with the editors' note «Please do not change to 50.61%; this figure has been calculated using an incomplete voter roll» (electorate 6,789,605) https://en.wikipedia.org/w/index.php?title=April_2021_Bulgarian_parliamentary_election&action=raw

OLD:
```
<strong>42,2%</strong>
```
NEW:
```
<strong>41,6%</strong>
```
Evidence: Turnout 41.63% (electorate 6,668,540) https://en.wikipedia.org/w/index.php?title=July_2021_Bulgarian_parliamentary_election&action=raw

OLD:
```
από 16,8% σε 21,0%.
```
NEW:
```
από 16,7% σε 20,8%.
```
Evidence: PP 16.7% and 20.8% of the valid votes https://en.wikipedia.org/w/index.php?title=April_2019_Spanish_general_election&action=raw ; https://en.wikipedia.org/w/index.php?title=November_2019_Spanish_general_election&action=raw

OLD:
```
από 10,3% σε 15,2%,
```
NEW:
```
από 10,3% σε 15,1%,
```
Evidence: Vox 10.3% and 15.1%, same pages.

OLD:
```
16,0% σε 6,9%.
```
NEW:
```
15,9% σε 6,8%.
```
Evidence: Cs 15.9% and 6.8%, same pages.

OLD:
```
ποσοστό, από 28,9%
σε 28,3%.
```
NEW:
```
ποσοστό, από 28,7%
σε 28,0%.
```
Evidence: PSOE 28.7% and 28.0%, same pages.

OLD:
```
χωρίς αυτό να σημαίνει
ότι αύξησαν απαραίτητα
τον απόλυτο αριθμό ψήφων.
```
NEW:
```
ενώ έχασαν ψήφους σε
απόλυτους αριθμούς: το ΠΑΣΟΚ
από 676.165 σε 617.487 και
το ΚΚΕ από 426.628 σε 401.224.
```
Evidence: votes3=676165, votes4=426628 https://en.wikipedia.org/w/index.php?title=May_2023_Greek_parliamentary_election&action=raw ; 617487, 401224 https://en.wikipedia.org/w/index.php?title=June_2023_Greek_parliamentary_election&action=raw

OLD:
```
σημαντικά χαμηλότερη συμμετοχή.</p>
```
NEW:
```
σημαντικά χαμηλότερη συμμετοχή:
53,74% από 61,76%.</p>
```
Evidence: turnout = 61.76% (May), 53.74% (June), same pages.

OLD:
```
\[
0{,}40(0{,}04)+
0{,}35(0{,}08)+
0{,}25(0{,}124)
=0{,}075.
\]
```
NEW:
```
\[
\begin{aligned}
0{,}40\cdot 0{,}04 &amp;+ 0{,}35\cdot 0{,}08\\
&amp;+ 0{,}25\cdot 0{,}124 = 0{,}075.
\end{aligned}
\]
```
Evidence: python: 0.075; shares 41.51, 34.81, 23.68 are right. Split over two lines for the phone.

OLD:
```
Νέα Αριστερά</td>
<td style="border: 1px solid rgb(213, 224, 230); padding: 9px; text-align: center;">0,70%</td>
<td style="border: 1px solid rgb(213, 224, 230); padding: 9px; text-align: center;">1</td>

```
NEW:
```
Νέα Αριστερά</td>
<td style="border: 1px solid rgb(213, 224, 230); padding: 9px; text-align: center;">0,55%</td>
<td style="border: 1px solid rgb(213, 224, 230); padding: 9px; text-align: center;">2</td>

```
Evidence: https://en.wikipedia.org/w/index.php?title=Opinion_polling_for_the_2027_Greek_parliamentary_election&action=raw and https://sondagio.com/el-gr/dimoskopiseis-ekloges-2027/ : New Left: Interview 0.7, Veritable 0.4 → 0.55, two measurements (Wikipedia table).

## IMG 41: AI picture with garbled words («COSNITIVE BAXY», «CONITIVE BALSS», «COFENTVE MAATS»). Removed by the edit above. A replacement could show a brain with two arrows and no text.

## IMG 34: The chart is titled «Τομές ΚΜΟ 30 και 200 ημερών», but no crossing appears in it (the 200-day line starts in October 2024 and stays below the 30-day line). Kept, with a sentence that says so. Better: a chart of the S&P 500 for 2019–2020 with the 30/200 crossings of 19 March and 18 June 2020.

## IMG 35: The third picture (guitar neck, «2:1 3:2 4:3») has two crossing sets of strings, which no instrument has. The ratios are right. Decorative, kept.

## IMG 32: The picture writes x² instead of χ². The formula is otherwise right. Kept.

## TITLE 24: Σκάκι και μαθηματικά: Το θεώρημα του Zermelo και οι 10⁴³ θέσεις του Shannon
## TITLE 25: Μοιρασιά 100.000 δολαρίων με ψηφοφορία: Ποιο σχέδιο συμφέρει τον διευθυντή;
## TITLE 26: Το παιχνίδι του δειλού (Chicken Game): Πίνακας αποδόσεων και ισορροπίες Nash
## TITLE 27: Απόβαση σε νησί με αντίπαλο που ξέρει τα πάντα: Γρίφος θεωρίας παιγνίων
## TITLE 28: Λιοντάρια και ένα αρνί στο νησί: Για ποιο πλήθος λιονταριών επιβιώνει το αρνί;
## TITLE 29: Θεωρία παιγνίων και συνεργασία: Δίλημμα του φυλακισμένου και κυνήγι του ελαφιού
## TITLE 30: Τι είναι η θεωρία παιγνίων; Είδη παιχνιδιών και πού εφαρμόζεται
## TITLE 31: Student’s t-test: Πώς το ανακάλυψε ο Gosset στη ζυθοποιία Guinness
## TITLE 32: Κριτήριο χ²: Τύπος, βήματα και παράδειγμα με 60 ρίψεις ενός ζαριού
## TITLE 33: Pair trading στο forex: Πώς λειτουργεί, τι είναι η συνολοκλήρωση και ποιοι οι κίνδυνοι
## TITLE 34: Κινητοί μέσοι όροι 30 και 200 ημερών: Τι σημαίνει η τομή τους στο χρηματιστήριο;
## TITLE 35: Η μεσότητα του Αριστοτέλη και ο μέσος όρος στα μαθηματικά: Ομοιότητες και διαφορές
## TITLE 36: Μαθηματικά στο Χάρβαρντ: Τι είναι το μάθημα MA5 και τι απαντούν στον Τραμπ;
## TITLE 37: Μέσο μέγεθος τάξης: Γιατί ο κοσμήτορας και οι φοιτητές βρίσκουν άλλον μέσο όρο;
## TITLE 38: Μέσοι όροι και μέγεθος τάξης: Γιατί οι φοιτητές βλέπουν γεμάτες αίθουσες;
## TITLE 39: Ζέντια, η επινοημένη χώρα της NSA: Οι χάρτες του Λάμπρου Καλλίμαχου
## TITLE 40: Το ψηφοδέλτιο του 1938 στην Αυστρία: Μεγάλο «Ναι», μικρό «Όχι» και η θεωρία nudge
## TITLE 41: Backfire effect: Κάνουν οι αποδείξεις κάποιον πιο σίγουρο για το λάθος του;
## TITLE 42: Ένα τρίτο υπέρ, ένα τρίτο κατά: Γιατί στην πολιτική κρίνει το μεσαίο τρίτο;
## TITLE 43: Ποσοστά, ποσοστιαίες μονάδες και ψήφος: Γιατί η δημοκρατία χρειάζεται μαθηματικά
## TITLE 44: «Οὐ γὰρ πείσεις, οὐδ᾽ ἢν πείσῃς»: Γιατί τα επιχειρήματα δεν αλλάζουν πολιτική γνώμη;
## TITLE 45: Γιατί οι ακραίες πολιτικές φωνές έχουν απήχηση; Φόβος, αλγόριθμοι και ταυτότητα
## TITLE 46: Μονοεδρικές περιφέρειες στην Ελλάδα: Τι θα άλλαζε στις εκλογές του 2004 και του 2023;
## TITLE 47: Δεύτερη κάλπη και αποχή: Ελλάδα 2023, Βουλγαρία 2021, Ισπανία 2019 και δημοσκοπήσεις

## UNVERIFIED
- 24: Euler as a good chess player (two WebSearch attempts, nothing found) → replaced by his knight’s tour paper.
- 36: the quotation of Brendan Kelly «Η αφήγηση… είναι τόσο αποκομμένη» and the figures SAT 750+ / 95% / 4 years (AP, Crimson, Boston Globe excerpt read; not there) → replaced by traced ones.
- 42: no author or study for a «1/3–2/3 theory» → the text now calls it a rough rule.
- 46: whether Greece ever voted with only single-member districts (1928 had «στενή περιφέρεια»; no source for the exact district size) → «ποτέ» removed.
- 46: the seat ranges for 2004 and 2023 are the author’s guesses without a method → labelled as such.

## NOTES
- 25: the published solution was wrong (Director $49,950). With the tie rule of the post itself the Director keeps everything; with «at least $1 more» he keeps $99,899. Steps 3 and 4 are rewritten in both languages, all links and buttons kept. I could not find the source of the puzzle.
- 25: the theme reads $…$ as math, so sums with two dollar signs in one text run were broken on the page. Such places now say «δολάρια».
- 25, 26, 41, 42: the language buttons work (Chromium, each button pressed). 27, 30, 31, 38 get no edits because they are deleted.
- 36: the picture shows Trump next to the Harvard shield, a photo-like montage. Kept; the owner may prefer a neutral one.
- 43 and 46: the picture shows party logos (ND, SYRIZA, KKE, PASOK) with an angry crowd in 43, although the text names no party. Kept; the owner’s choice.
- 45: opinion article. Only facts and absolute claims were touched.
- 47: written 9 December 2026; newer polls exist (22 December), but the post is dated. In the source list ypes.gr and ipu.org answer 403 to scripts (bot block), the other links open.
- 6233878552579514673 (kept duplicate, outside this batch): «Γιάνσον Χάρσανυι» should be John (János) Harsanyi, «Τζον Χαρσάνι».

## DESC
- 24: Γιατί το σκάκι είναι παιχνίδι τέλειας πληροφόρησης, τι λέει το θεώρημα του Zermelo και ποιοι μαθηματικοί, όπως ο Lasker, ασχολήθηκαν με τη σκακιέρα.
- 25: Γρίφος θεωρίας παιγνίων: ένας διευθυντής μοιράζει 100.000 δολάρια με ψηφοφορία, και η λύση βρίσκεται με οπισθοδρομική επαγωγή, σε ελληνικά και αγγλικά.
- 26: Το παιχνίδι του δειλού με πίνακα αποδόσεων, οι ισορροπίες Nash σε αμιγείς και μικτές στρατηγικές και παραδείγματα από πολιτική και επιχειρήσεις.
- 27: Δύο δυνάμεις θέλουν το ίδιο νησί και η μία γνωρίζει κάθε σχέδιο της άλλης: τι αλλάζει μια αξιόπιστη δημόσια δέσμευση.
- 28: Πεινασμένα και λογικά λιοντάρια βρίσκουν ένα αρνί, αλλά όποιο το φάει γίνεται λεία: η λύση για 1, 2, 3, 4 και γενικά για Ν λιοντάρια.
- 29: Το δίλημμα του φυλακισμένου, το κυνήγι του ελαφιού και η ισορροπία Nash δείχνουν πότε η συνεργασία συμφέρει και πότε όχι.
- 30: Σύντομη εισαγωγή στη θεωρία παιγνίων: von Neumann, Morgenstern, Nash, είδη παιχνιδιών και εφαρμογές.
- 31: Πώς ο William Sealy Gosset της Guinness δημοσίευσε με το ψευδώνυμο Student τη μέθοδο για μικρά δείγματα που έγινε το t-test.
- 32: Τι ελέγχει το κριτήριο χ², ποιος είναι ο τύπος του, τα βήματα του ελέγχου και ένα λυμένο παράδειγμα με 60 ρίψεις ζαριού.
- 33: Η στρατηγική pair trading με απλά λόγια, η έννοια της συνολοκλήρωσης δύο χρονοσειρών και ο κίνδυνος να μην ξανασυγκλίνουν.
- 34: Τι είναι ο Χρυσός Σταυρός και ο Σταυρός του Θανάτου στους κινητούς μέσους όρους, με τα παραδείγματα του 2009 και του 2020 και την καθυστέρησή τους.
- 35: Η αριστοτελική μεσότητα απέναντι στον αριθμητικό, γεωμετρικό και αρμονικό μέσο, και πότε ένας μέσος όρος παραπλανά.
- 36: Τι είναι το μάθημα λογισμού MA5 του Χάρβαρντ, γιατί δημιουργήθηκε και τι έδειξε ο έλεγχος των δηλώσεων του Τραμπ τον Μάιο του 2025.
- 37: Με 16 σεμινάρια των 10 και 2 διαλέξεις των 100 φοιτητών, ο κοσμήτορας βρίσκει μέσο όρο 20 και οι φοιτητές 60: και οι δύο έχουν δίκιο.
- 38: Ο ίδιος αριθμός φοιτητών δίνει άλλο μέσο μέγεθος τάξης για τον πρύτανη και άλλο για τους φοιτητές.
- 39: Ο φλαουτίστας και κρυπτολόγος Λάμπρος Καλλίμαχος επινόησε τη Ζέντια, με χάρτες στην εσπεράντο, για να εκπαιδεύσει κρυπταναλυτές της NSA.
- 40: Το ψηφοδέλτιο του δημοψηφίσματος στην κατεχόμενη Αυστρία το 1938, οι συνθήκες της ψηφοφορίας και η διαφορά από ένα σημερινό nudge.
- 41: Τι είναι το backfire effect, γιατί δυσκολευόμαστε να αλλάξουμε γνώμη και γιατί οι νεότερες έρευνες το βρίσκουν σπάνιο.
- 42: Ένας πρόχειρος κανόνας για την πολιτική: ένα τρίτο υπέρ, ένα κατά και ένα τρίτο που μετακινείται, με το αριθμητικό του αποτέλεσμα.
- 43: Γιατί η κατανόηση ποσοστών, αναλογιών και πιθανοτήτων βοηθά τον πολίτη να ελέγχει όσα ακούει στον δημόσιο λόγο.
- 44: Από τον Πλούτο του Αριστοφάνη ως τη σύγχρονη πολιτική ψυχολογία: γιατί τα γεγονότα δεν αρκούν πάντα για να αλλάξει κάποιος γνώμη.
- 45: Πώς ο φόβος, η απλοποίηση, οι αλγόριθμοι και η πολιτική ταυτότητα δίνουν δύναμη στις ακραίες φωνές και τι μπορεί να κάνει μια κοινωνία.
- 46: Υποθετική ανάλυση για 300 ή 200 μονοεδρικές περιφέρειες με τα ποσοστά των εκλογών του 2023 και του 2004.
- 47: Μέσοι όροι πέντε δημοσκοπήσεων του 2026 και τι έγινε στη συμμετοχή και στις ψήφους σε διαδοχικές εκλογές σε Ελλάδα, Βουλγαρία και Ισπανία.
