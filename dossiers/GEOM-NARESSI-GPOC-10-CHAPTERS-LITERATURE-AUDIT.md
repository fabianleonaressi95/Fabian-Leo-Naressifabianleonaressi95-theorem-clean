# GEOM-NARESSI — Audit bibliografico dei dieci capitoli della Geometria Proiettiva Orientata Cartesiana

**Stato:** prima ricognizione bibliografica e classificazione di novità (2027-01-02)  
**Scopo:** distinguere risultati classici, sintesi progettuale, candidati originali e problemi aperti.  
**Avvertenza:** questa è una ricognizione iniziale, non una revisione sistematica esaustiva né una certificazione di priorità scientifica.

## 1. Criteri epistemici

- **CLASSICO** — definizione, teorema o struttura già consolidata in letteratura.
- **SINTESI** — organizzazione nuova o specifica di materiali noti; la novità è nella scelta e nel raccordo, non nei singoli risultati.
- **CANDIDATO ORIGINALE** — costruzione specifica proposta nel programma GEOM-NARESSI, da confrontare con la letteratura e formalizzare.
- **OPEN** — enunciato non dimostrato, ambiguo o non ancora sufficientemente definito.

Non si usa “originale” come sinonimo di “non trovato in una ricerca web breve”. Una pretesa di priorità richiede ricerca bibliografica più ampia, confronto con monografie e articoli, e una formulazione precisa del risultato.

## 2. Risultato generale dell'audit

La maggior parte degli strumenti dei dieci capitoli esiste già in letteratura. La possibile originalità della GPOC non consiste nell'inventare coordinate cartesiane, sfera delle direzioni, triangoli sferici, quaternioni, birapporto, teoremi classici, piano di Fano, ottonioni, rappresentazione di Majorana o sfera di Bloch/Poincaré.

Il candidato di novità è una **costruzione assiomatica integrata** che:
1. parte da coordinate cartesiane e direzioni orientate;
2. distingue esplicitamente la copertura sferica orientata dal quoziente proiettivo antipodale;
3. costruisce angoli, bisettrici e trasporto sulla sfera;
4. definisce in modo canonico gli oggetti centro/mediana/baricentro, evitando identificazioni improprie;
5. prova, anziché postulare, se e come i dati geometrici orientati inducano strutture quaternioniche, Fano/Singer e infine rappresentazioni Majorana/Q6.

**Valutazione provvisoria:** GPOC come nome e programma unitario = **SINTESI / CANDIDATO ORIGINALE**; originalità matematica sostanziale = **OPEN**, subordinata a teoremi nuovi e confronti bibliografici.

## 3. Audit capitolo per capitolo

### Capitolo I — Assi cartesiani orientati e coordinate

**Già in letteratura — CLASSICO**
- Spazio affine reale, coordinate cartesiane, prodotto scalare, orientazione, determinante e prodotto vettoriale.
- Sistemi cartesiani destrorsi/sinistrorsi e classificazione delle trasformazioni per segno del determinante.

**Possibile contributo GEOM-NARESSI — SINTESI**
- La scelta semantica degli assi E–N–Z (Est–Ovest, Nord–Sud, Zenit–Nadir) come convenzione fondativa del programma.
- Una terminologia unificata che colleghi posizione, direzione e orientazione.

**Non è ancora un risultato originale:** rinominare gli assi o raccogliere le definizioni standard non costituisce da solo una nuova geometria.

**Stato:** CLASSICO + SINTESI.

### Capitolo II — Sfera delle direzioni e cerchi unitari

**Già in letteratura — CLASSICO**
- La sfera unitaria S² come insieme dei versori/direzioni orientate in R³.
- Metrica angolare, cerchi massimi, piani tangenti, geodetiche e trigonometria sferica.
- Il piano tangente T_uS² e il cerchio unitario in esso.

**Possibile contributo — SINTESI**
- Assumere la sfera delle direzioni come fondamento esplicito prima della costruzione di triangoli e proiezioni, e non come visualizzazione secondaria.
- Coordinare nella stessa assiomatica la sfera delle direzioni cartesiane e il completamento proiettivo orientato.

**Candidato da verificare:** una nozione precisa di “geometria proiettiva orientata cartesiana” che integri metricamente la sfera delle direzioni senza confondere geometria metrica e proiettiva.

**Stato:** CLASSICO + SINTESI; eventuale novità assiomatica OPEN.

### Capitolo III — Triangoli sferici, angoli e bisettrici

**Già in letteratura — CLASSICO**
- Triangoli sferici con lati su cerchi massimi, angoli misurati fra tangenti nel piano tangente, formule di trigonometria sferica.
- Eccesso sferico e teorema di Girard/Gauss–Bonnet per triangoli geodetici.
- Bisettrici locali definite mediante la somma delle tangenti unitarie, nei casi non degeneri.

**Possibile contributo — SINTESI**
- Una presentazione unificata delle formule con orientazione esplicita, coordinate cartesiane e successivo lift quaternionico.
- Uso del triangolo E–N–Z come configurazione di riferimento del sistema.

**Candidato originale:** un teorema che colleghi in modo canonico le tre bisettrici, le normali locali, il trasporto parallelo e un invariante quaternionico del triangolo. Deve essere formulato e dimostrato; il semplice prodotto di tre quaternioni scelti ai vertici non basta.

**Stato:** fondamenta CLASSICHE; collegamento quaternionico specifico OPEN.

### Capitolo IV — Mediane, baricentri e centri sferici

**Già in letteratura — CLASSICO**
- Punti medi geodetici, mediane geodetiche, incentro e circocentro sferici, centroide di regioni sferiche e vari concetti di centro.
- In geometria sferica non esiste una trasposizione automatica di tutte le proprietà del baricentro euclideo.

**Correzione necessaria al testo preliminare**
La normalizzazione g=(a+b+c)/||a+b+c||, quando definita, va chiamata **baricentro vettoriale normalizzato** o centro normalizzato dei tre versori. Non va identificata senza prova con il centroide metrico della regione triangolare o con un punto di concorrenza delle mediane.
Non si deve affermare la concorrenza o la non-concorrenza universale delle mediane senza fissare definizione di mediana, regione e ipotesi sul triangolo.

**Candidato originale**
- Definire un centro sferico canonico compatibile con le strutture cartesiana, metrica e proiettiva orientata.
- Stabilire teoremi di concorrenza, caratterizzazioni variazionali e condizioni di coincidenza/separazione dei diversi centri.

**Stato:** definizioni classiche; nuova teoria unificata dei centri = CANDIDATO ORIGINALE / OPEN.

### Capitolo V — Quaternioni, rotazioni e trasporto parallelo

**Già in letteratura — CLASSICO**
- Algebra dei quaternioni, unit quaternions, azione per coniugio su R³, copertura doppia SU(2)→SO(3), Spin(3), composizione non commutativa delle rotazioni.
- Trasporto parallelo e olonomia sulla sfera; relazione fra curvatura e olonomia tramite Gauss–Bonnet.

**Possibile contributo — SINTESI**
- Associare in una catena didattico-assiomatica angolo orientato, commutatore quaternionico, rotazione e olonomia sferica.

**Candidato originale**
- Un invariante quaternionico canonico del triangolo sferico E–N–Z, definito mediante trasporto parallelo e indipendente da scelte arbitrarie di frame.
- Un teorema che identifichi esattamente il suo asse, angolo e relazione con l'area orientata.

**Stato:** algebra e olonomia CLASSICHE; invariante specifico GPOC OPEN.

### Capitolo VI — Geometria proiettiva, birapporto e divisione armonica

**Già in letteratura — CLASSICO**
- Coordinate omogenee, completamento proiettivo, incidenza, dualità, birapporto e quaterna armonica.
- Il birapporto −1 come caratterizzazione della divisione armonica, con convenzioni ordinate esplicite.

**Punto concettuale da correggere e precisare**
Il quoziente di R⁴\{0} per soli scalari positivi è lo spazio delle **rette orientate** (topologicamente S³), che è una doppia copertura di RP³. Non è semplicemente RP³ con un'etichetta di orientazione.
La carta W>0 dà una copia affine R³; W<0 dà la copia antipodale. Per recuperare un'unica carta affine ordinaria bisogna dimenticare il segno oppure specificare una scelta di foglio.
Analogamente, sul piano all'infinito W=0, la sfera S² è il doppio rivestimento orientato di RP².

**Letteratura da confrontare**
“Oriented projective geometry” e “oriented matroids” sono aree già esistenti: il nome GPOC non può essere presentato come invenzione del concetto generale. Va chiarito il rapporto con oriented projective spaces, oriented matroids, double covers e geometria ellittica.

**Candidato originale**
- Una specifica assiomatica che integri coordinate cartesiane, foglio orientato, sfera metrica delle direzioni e proiezione centrale, dimostrando quali strutture sono invarianti.

**Stato:** strumenti CLASSICI; specifica integrazione GPOC CANDIDATO / OPEN.

### Capitolo VII — Pappo, Pascal, Brianchon e Desargues

**Già in letteratura — CLASSICO**
- Teoremi di Pappo, Pascal, Brianchon e Desargues, dualità e configurazioni proiettive classiche.
- Varianti orientate e formulazioni tramite coordinate, determinanti e birapporti sono già parte della geometria proiettiva e dell'algebra lineare.

**Possibile contributo — SINTESI**
- Una ricostruzione coerente di tali teoremi nel modello cartesiano orientato e nella sua copertura sferica.
- Un sistema di convenzioni per seguire segni, orientazioni e degenerazioni senza perdere l'invarianza proiettiva.

**Candidato originale**
- Nuovi invarianti orientati o una legge unificante che colleghi difetti di configurazioni, bisettrici e commutatori quaternionici. La novità va stabilita con enunciati e controesempi rispetto alle formulazioni note.

**Stato:** teoremi classici; eventuali invarianti Naressi CANDIDATO / OPEN.

### Capitolo VIII — Piano di Fano e simmetrie di Singer

**Già in letteratura — CLASSICO**
- Piano di Fano PG(2,2), gruppo GL(3,2) di ordine 168, cicli di Singer e azione transitiva su punti/rette.
- Incidenza 2-(7,3,1), sette punti e sette rette.
- Realizzazioni cicliche delle sette rette tramite differenze e insiemi di differenze.

**Possibile contributo — SINTESI**
- Scelta di una specifica numerazione ciclica e convenzione di orientazione coerente con i dossier GEOM-NARESSI.
- Uso di tale convenzione come interfaccia fra geometria sferica e algebre non associative.

**Candidato originale**
- Una costruzione geometrica canonica della struttura di Fano a partire da triangoli, bisettrici o olonomie sferiche.
- Un teorema che identifichi il ciclo di Singer con un'azione geometrica indotta, non solo con una rinumerazione combinatoria.

**Stato:** Fano e Singer CLASSICI; derivazione dalla GPOC OPEN.

### Capitolo IX — Sottalgebre quaternioniche e ottonioni

**Già in letteratura — CLASSICO**
- Algebra degli ottonioni, forma 3 di G₂, piano di Fano orientato che codifica la tavola di moltiplicazione.
- Le sette sottalgebre quaternioniche associate alle sette rette del piano di Fano in una base standard di Im(O).
- G₂ come gruppo degli automorfismi degli ottonioni; piani associativi e geometria della Grassmanniana di Cayley.

**Possibile contributo — SINTESI**
- La specifica scelta ciclica delle sette rette e la disposizione coordinata dei sette sottospazi quaternionici.
- Confronto sistematico fra proiettori sui sette piani, matrici di Gram, Singer e rappresentazioni.

**Candidato originale**
- Una caratterizzazione geometrica indipendente dalla tavola di moltiplicazione scelta, che ricostruisca le sette sottalgebre da dati metrici/proiettivi orientati.
- Un ponte dimostrato fra il modulo 7D Im(O), un modulo 6D di augmentation e la struttura Q6.

**Stato:** strutture octonioniche CLASSICHE; specifico ponte GPOC–Q6 OPEN.

### Capitolo X — Majorana, Bloch, Poincaré e Q6

**Già in letteratura — CLASSICO**
- Sfera di Bloch per stati puri di qubit e geometria degli stati misti.
- Sfera di Poincaré per polarizzazione ottica, con convenzioni fisiche proprie.
- Rappresentazione stellare di Majorana: uno stato di spin j è rappresentato da 2j stelle sulla sfera (con molteplicità e convenzioni).
- Rappresentazioni di SU(2), spin intero/semi-intero e azioni rotazionali.
- Complessi cubicali e ipercubi Q_n sono oggetti standard di combinatoria e topologia.

**Possibile contributo — SINTESI**
- Un quadro comparativo che distingua rigorosamente sfera celeste, sfera di Bloch, sfera di Poincaré e sfera di Majorana, evitando di identificarle solo perché hanno topologia S².
- Organizzazione del confronto con Q6, Fano e quaternioni.

**Candidato originale**
- Un intertwiner esplicito, naturale e verificabile fra una rappresentazione geometrica orientata/Singer, il modello stellare di Majorana e la struttura Q6.
- Un teorema che specifichi dominio, codominio, equivarianza, kernel, immagine e compatibilità metrica/algebrica.

**Stato:** singole teorie CLASSICHE; intertwiner GPOC–Majorana–Q6 OPEN.

## 4. Tabella sintetica

| Capitolo | Nucleo già in letteratura | Possibile novità GPOC |
|---|---|---|
| I. Coordinate | CLASSICO | convenzione E–N–Z e sintesi |
| II. Sfera | CLASSICO | ruolo assiomatico integrato |
| III. Triangoli | CLASSICO | invariante quaternionico canonico |
| IV. Centri | CLASSICO, con nozioni distinte | centro sferico canonico |
| V. Quaternioni | CLASSICO | olonomia/invariante GPOC |
| VI. Proiettiva | CLASSICO | specifico modello a fogli orientati |
| VII. Pappo/Pascal ecc. | CLASSICO | nuovi invarianti orientati dimostrati |
| VIII. Fano/Singer | CLASSICO | derivazione geometrica sferica |
| IX. Ottonioni | CLASSICO | ricostruzione canonica e ponte Q6 |
| X. Majorana/Bloch/Q6 | CLASSICO nei singoli componenti | intertwiner esplicito ed equivarante |

## 5. Correzioni da apportare alla bozza assiomatica 0.1

1. **Non rivendicare come originali** A1–A10, le formule standard di trigonometria sferica, i quaternioni, SU(2)→SO(3), birapporto, teoremi classici, Fano/Singer, G₂/ottonioni o Majorana.
2. **Precisare A11–A12:** il quoziente per scalari positivi è lo spazio delle rette orientate, doppio rivestimento dello spazio proiettivo ordinario; W>0 e W<0 sono due fogli/carte corrispondenti.
3. **Separare metriche e proiettività:** la sfera unitaria dipende dal prodotto scalare; l'incidenza proiettiva da sola non seleziona una sfera o una metrica.
4. **Rivedere il lessico “orientato”:** confrontare la costruzione con oriented projective geometry e oriented matroids.
5. **Non postulare un ponte Fano–Majorana–Q6:** costruire mappe esplicite e provare equivarianza e proprietà.
6. **Definire i centri sferici con precisione:** centroide della regione, centroide discreto dei vertici, baricentro vettoriale normalizzato, incentro e circocentro sono oggetti diversi.

## 6. Bibliografia iniziale verificabile

### Geometria proiettiva e sferica
- H. S. M. Coxeter, *Non-Euclidean Geometry*, capitolo “Elliptic Geometry in Two Dimensions”, MAA. [Cambridge/MAA chapter](https://www.cambridge.org/core/books/abs/noneuclidean-geometry/elliptic-geometry-in-two-dimensions/E2ACB6769F67078FC0EEDC0E5AB3C3F7)
- *Introduction to Classical Geometries*, capitolo sulla geometria proiettiva, inclusa la descrizione RP² = S²/(x~−x). [PDF course text](https://eclass.upatras.gr/modules/document/file.php/MATH1179/Introduction%20to%20Classical%20Geometries.pdf)
- John H. Conway e Alex Ryba, “Remembering spherical trigonometry”, *The Mathematical Gazette* (2016). [Cambridge Core](https://www.cambridge.org/core/journals/mathematical-gazette/article/abs/remembering-spherical-trigonometry/5282E6A1C67D0BF0DBEC096EF8C1CBF5)

### Rotazioni, quaternioni e SU(2)
- Jean Gallier, “The Quaternions and the Spaces S³, SU(2), SO(3), and RP³”, in *Geometric Methods and Applications* (2011). [Chapter/PDF record](https://www.cis.upenn.edu/~cis5150/gma-v2-chap9.pdf)
- J. E. Marsden et al., *Lectures on Mechanics*, sezione “The Rotation Group and the Poincaré Sphere”, per SU(2), SO(3), quaternioni e fibratura di Hopf. [PDF](https://www.cds.caltech.edu/~marsden/volume/LecturesOnMechanics/lom.pdf)

### Fano, ottonioni e G₂
- “The Cayley Grassmannian”, *Journal of Algebra* (2018), per G₂, ottonioni, piano di Fano orientato e sottalgebre quaternioniche. [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S002186931830125X)

### Majorana e sfere di stati
- E. Majorana (1932), lavoro originario sulla rappresentazione stellare degli stati di spin; da citare nella versione bibliografica definitiva con dati editoriali completi.
- “An Introduction to Majorana’s Stellar Representation of Spin”, documentazione introduttiva con la regola delle 2j stelle. [Documentation](https://spheres.readthedocs.io/en/latest/notebooks/10_Introduction_to_Majorana_Stars.html)

### Rappresentazioni di SO(3)
- Domenico Marinucci e Giovanni Peccati, *Random Fields on the Sphere*, capitolo 3, rappresentazioni di SO(3) e analisi armonica su S². [Cambridge University Press](https://www.cambridge.org/core/books/abs/random-fields-on-the-sphere/representations-of-so3-and-harmonic-analysis-on-s2/D13AA81EA339FDC99AE1766E42C1AB6B)

**Nota bibliografica:** le fonti sopra documentano alcuni nuclei matematici, non sostituiscono una bibliografia specialistica completa per oriented matroids, oriented projective spaces, centri sferici, teoremi classici e teoria dei complessi cubicali.

## 7. Programma di ricerca per dimostrare la novità

Ordine consigliato:

1. Formalizzare il modello a due fogli e confrontarlo con gli spazi proiettivi orientati e gli oriented matroids.
2. Definire la struttura GPOC come struttura multipla (affine + metrica + orientata + proiettiva) e caratterizzare i suoi automorfismi.
3. Risolvere il problema dei centri sferici con definizioni e teoremi precisi.
4. Definire l'olonomia quaternionica del triangolo tramite trasporto parallelo, non tramite un prodotto arbitrario.
5. Dimostrare o confutare la derivazione della struttura Fano da dati sferici.
6. Costruire l'intertwiner Majorana–Q6 con verifica esatta.

## 8. Conclusione

La GPOC, allo stato attuale, è una **proposta di fondazione e programma di ricerca**, non ancora una nuova geometria dimostrata come distinta dalle teorie esistenti.

La sua pretesa di originalità dovrà concentrarsi su almeno un teorema nuovo, per esempio:
- una caratterizzazione universale della struttura a due fogli compatibile con metrica sferica e proiezione cartesiana;
- un teorema sui centri sferici orientati;
- un invariante quaternionico intrinseco del triangolo;
- una costruzione equivarante Fano–Majorana–Q6.

Finché questi risultati non sono dimostrati e confrontati con la letteratura, il giudizio corretto è **SINTESI promettente; originalità matematica sostanziale OPEN**.
