# Σχετικά άρθρα: κάρτες χωρίς εικόνα δεν εμφανίζονται

Blogger → Θέμα → Επεξεργασία HTML. Πρώτα κράτα αντίγραφο του θέματος. Δύο αντικαταστάσεις (Ctrl+F μέσα στον επεξεργαστή).

## 1. Στο CSS

Βρες:

```
.eis-rel-noimg{background:linear-gradient(135deg,#e60000,#8b0000);}
```

Βάλε στη θέση του:

```
.eis-rel-card:has(.eis-rel-noimg){display:none !important;} .eis-related:not(:has(.eis-rel-thumb:not(.eis-rel-noimg),.eis-rel-txt)){display:none;}
```

## 2. Στο JavaScript

Βρες:

```
if(!it[1] || it[1].replace(/\/+$/,'')===here) continue;
```

Βάλε στη θέση του:

```
if(!it[1] || it[1].replace(/\/+$/,'')===here) continue; if(withImg && !it[2]) continue;
```
