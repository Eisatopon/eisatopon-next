# Schema markup (JSON-LD) για τις τράπεζες Ολυμπιάδων — οδηγίες

Για τις συνεδρίες που δουλεύουν τα αποθετήρια:
`national-olympiads-bank`, `astronomy-olympiads-bank`, `physics-olympiads-bank`,
`chemistry-olympiads-bank`, `biology-olympiads-bank`, `informatics-olympiads-bank`.
Απόφαση ιδιοκτήτη (1 Δεκ 2026): κάθε συνεδρία το κάνει στο δικό της αποθετήριο, ώστε να μην υπάρχουν συγκρούσεις.

## Στόχος
Η Google (και η Google Dataset Search) πρέπει να καταλαβαίνει τι είναι κάθε τράπεζα και κάθε σελίδα της:
ποιος διαγωνισμός, ποιο έτος, ποιο επίπεδο και ποιο θέμα. Δεν αλλάζει τίποτα στην εμφάνιση των σελίδων.

## Κανόνες (υποχρεωτικοί)
1. **Μόνο αληθινά δεδομένα.** Κάθε τιμή βγαίνει από τα δεδομένα του αποθετηρίου (αριθμός προβλημάτων, έτη, χώρες,
   διαγωνισμοί), με κώδικα κατά το build/generation, ποτέ γραμμένη με το χέρι, «περίπου» ή «+».
2. **Μόνο ό,τι φαίνεται στη σελίδα.** Οδηγία της Google: δεν βάζουμε στο markup κείμενο, λύσεις ή απαντήσεις που ο επισκέπτης δεν βλέπει.
3. **Πνευματικά δικαιώματα:** τα προβλήματα ανήκουν στους διοργανωτές. Στο `Dataset` γράφουμε σωστά το `license`
   μόνο για ό,τι ανήκει στο eisatopon (κώδικας, μεταφράσεις, ετικέτες). Αν δεν είναι ξεκάθαρο, **παραλείπουμε το `license`**
   και το αναφέρουμε στον ιδιοκτήτη· δεν το μαντεύουμε. Ο διοργανωτής μπαίνει ως `sourceOrganization` / `isBasedOn` με σύνδεσμο.
4. Ένα `<script type="application/ld+json">` ανά σελίδα, με `@graph` αν χρειάζονται πολλοί τύποι. Έγκυρο JSON (χωρίς σχόλια, χωρίς trailing commas).
5. Καμία αναφορά σε τρίτους (Guardian, DMV, IOAA κ.λπ.) μέσα στο markup.
6. Ελληνικά ή αγγλικά ανάλογα με τη γλώσσα της σελίδας (`inLanguage`: `el` ή `en`· αν υπάρχουν και τα δύο, πίνακας).
7. Πριν από την υλοποίηση, έλεγξε στη λίστα της Google ποιοι τύποι δίνουν ακόμα rich results
   (https://developers.google.com/search/docs/appearance/structured-data/search-gallery). Η λίστα αλλάζει·
   ό,τι έχει καταργηθεί δεν το βάζουμε για rich results (μπορεί να μείνει μόνο όπου έχει νόημα ως περιγραφή).

## Τι μπαίνει πού

### Αρχική σελίδα της τράπεζας
`WebSite` + `Dataset` + `BreadcrumbList` (Αρχική eisatopon.gr → Τράπεζα).

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebSite",
      "@id": "<URL>#website",
      "name": "<όνομα τράπεζας, π.χ. Astronomy Olympiads Bank>",
      "url": "<URL>",
      "inLanguage": ["el", "en"],
      "publisher": { "@id": "https://www.eisatopon.gr/#org" }
    },
    {
      "@type": "Organization",
      "@id": "https://www.eisatopon.gr/#org",
      "name": "eisatopon.gr",
      "url": "https://www.eisatopon.gr/"
    },
    {
      "@type": "Dataset",
      "@id": "<URL>#dataset",
      "name": "<όνομα τράπεζας>",
      "description": "<50–5000 χαρακτήρες: τι περιέχει, ποιοι διαγωνισμοί, ποια έτη — από τα δεδομένα>",
      "url": "<URL>",
      "keywords": ["<θέμα>", "olympiad problems", "<διαγωνισμοί…>"],
      "creator": { "@id": "https://www.eisatopon.gr/#org" },
      "temporalCoverage": "<πρώτο έτος>/<τελευταίο έτος>",
      "variableMeasured": ["competition", "year", "problem number", "topic"],
      "isAccessibleForFree": true,
      "inLanguage": ["el", "en"],
      "isBasedOn": ["<URL επίσημου αρχείου διοργανωτή>", "..."],
      "distribution": [
        { "@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": "<μόνο αν υπάρχει δημόσιο αρχείο δεδομένων>" }
      ]
    }
  ]
}
```
- `distribution` μόνο αν υπάρχει πραγματικά δημόσιο αρχείο για λήψη· αλλιώς λείπει.
- Αριθμοί (π.χ. πλήθος προβλημάτων) μπορούν να μπουν στο `description` μόνο αν υπολογίζονται από τα δεδομένα στο build.

### Σελίδα διαγωνισμού / έτους (π.χ. IOAA 2019)
`CollectionPage` (ή `WebPage`) + `BreadcrumbList` (Αρχική → Τράπεζα → Διαγωνισμός → Έτος).
```json
{
  "@type": "CollectionPage",
  "name": "<Διαγωνισμός Έτος — Problems>",
  "url": "<URL>",
  "isPartOf": { "@id": "<URL τράπεζας>#dataset" },
  "about": { "@type": "Event", "name": "<Διαγωνισμός Έτος>", "startDate": "<YYYY ή YYYY-MM-DD αν είναι γνωστό>", "location": "<πόλη, χώρα αν είναι γνωστή>" },
  "inLanguage": "en"
}
```
`Event` μόνο με στοιχεία που υπάρχουν στα δεδομένα· αλλιώς μόνο `name`.

### Σελίδα προβλήματος (αν υπάρχει χωριστή σελίδα ανά πρόβλημα)
`LearningResource` + `BreadcrumbList`.
```json
{
  "@type": "LearningResource",
  "name": "<Διαγωνισμός Έτος — Πρόβλημα N: τίτλος>",
  "url": "<URL>",
  "learningResourceType": "Problem",
  "educationalLevel": "<π.χ. Secondary school / Olympiad>",
  "teaches": "<θέμα από τις ετικέτες, π.χ. Celestial mechanics>",
  "inLanguage": "en",
  "isPartOf": { "@id": "<URL τράπεζας>#dataset" },
  "isBasedOn": "<URL επίσημης πηγής του προβλήματος, αν υπάρχει>"
}
```
Αν η λύση/απάντηση δεν φαίνεται στη σελίδα, δεν μπαίνει στο markup (κανόνας 2).

## Έλεγχος πριν το push
1. Κάθε JSON-LD περνά `JSON.parse` (script που σαρώνει όλα τα παραγόμενα HTML και αποτυγχάνει σε σφάλμα).
2. Δείγμα 3 σελίδων (αρχική, διαγωνισμός, πρόβλημα) στο https://validator.schema.org/ και στο
   Rich Results Test (https://search.google.com/test/rich-results): μηδέν σφάλματα.
3. Οι αριθμοί στο markup ταυτίζονται με όσα δείχνει η σελίδα.
4. Μετά τη δημοσίευση: URL Inspection στο Search Console για 2–3 σελίδες και, αν λείπει, υποβολή του sitemap.

## Αναφορά προς τον ιδιοκτήτη
Μία παράγραφος ανά τράπεζα: τι μπήκε, σε πόσες σελίδες, αποτέλεσμα ελέγχων, και ό,τι έμεινε ανοιχτό (π.χ. άδεια χρήσης).
