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

## 9. Struttura-madre GPOC: formulazione corretta e limiti del teorema di riduzione

Questa sezione integra la proposta di una struttura-madre gerarchica. La parola “unificata” non significa che tutte le geometrie siano la stessa geometria o che condividano senza modifiche gli assiomi di Hilbert. Significa che vengono organizzate come strutture collegate da carte, restrizioni, rivestimenti, quozienti e cambi di algebra, con i dati aggiuntivi dichiarati esplicitamente.

### 9.1 Notazione: evitare l'ambiguità di T²

Il quoziente
\[
\mathcal P^+ (V)=(V\setminus\{0\})/\mathbb R_{>0}
\]
è lo spazio delle semirette orientate. Se \(V=\mathbb R^3\), la normalizzazione per una norma euclidea dà \(\mathcal P^+(\mathbb R^3)\cong S^2\). Il quoziente ulteriore per l'antipodia è
\[
\mathbb{RP}^2=S^2/(u\sim -u).
\]
In questo dossier si può mantenere il nome di progetto \(\mathbb T^2_{\rm ori}\) per il piano proiettivo orientato, ma va sempre dichiarato: il simbolo standard \(T^2\) indica normalmente il toro \(S^1\times S^1\), non la sfera. La notazione non deve generare confusione topologica.

### 9.2 Struttura-madre come struttura multipla

Una struttura GPOC euclidea bidimensionale non è soltanto una terna \((\mathcal P,\mathcal L,\in)\). Una presentazione adeguata è
\[
\mathfrak G_{\rm GPOC}=
(V,\mathbb R_{>0},\mathcal P^+,\mathcal L^+,\in,\omega,H,g_H,\mathcal U_+),
\]
dove:
- \(V=\mathbb R^3\);
- \(\mathcal P^+=(V\setminus\{0\})/\mathbb R_{>0}\);
- \(\mathcal L^+=((V^*)\setminus\{0\})/\mathbb R_{>0}\), con una retta rappresentata da un covettore orientato \([\ell]_+\);
- \([v]_+\in[\ell]_+\) se e solo se \(\ell(v)=0\);
- \(\omega([v_0]_+,[v_1]_+,[v_2]_+)=\operatorname{sgn}\det(v_0,v_1,v_2)\), ben definita perché i riscalamenti ammessi sono positivi;
- \(H=\ker(w)\), dove \(w\in V^*\setminus\{0\}\) fissa l'orizzonte;
- \(g_H\) è un prodotto scalare positivo definito su \(H\), dato aggiuntivo non determinato dall'incidenza;
- \(\mathcal U_+=\{[v]_+:w(v)>0\}\) è la carta affine positiva.

La funzione \(\omega\) è una funzione di orientazione (chirotope di rango 3 nel caso real-realizzabile). Non è, da sola, la relazione ternaria di interposizione di Hilbert. La relazione di betweenness è definita sulla carta affine tramite parametro:
\[
A*B*C\iff B=(1-t)A+tC\quad\text{per un }t\in(0,1).
\]
La funzione \(\omega\) registra l'orientazione e l'allineamento; il parametro affine registra quale punto è fra gli altri due.

**Avvertenza di incidenza:** in \(S^2\), i punti antipodali \([v]_+\) e \([-v]_+\) sono distinti come punti orientati, ma appartengono a ogni grande cerchio che passa per \(v\). Quindi non esiste una retta unica per una coppia antipodale. L'assioma di unicità della retta per due punti vale nella carta \(w(v)>0\), non sull'intero doppio rivestimento. Due rette proiettive distinte si incontrano invece in una coppia di punti antipodali.

### 9.3 Teorema di riduzione affine — versione corretta

**Teorema.** Sia \(V=\mathbb R^3\), sia \(w(X,Y,W)=W\), e sia \(H=\ker w\). Si fissi su \(H\) il prodotto scalare
\[
g_H((x,y,0),(x',y',0))=xx'+yy'.
\]
Allora la carta positiva
\[
\mathcal U_+=\{[X,Y,W]_+:W>0\}
\]
è canonicamente identificata con \(\mathbb R^2\) tramite
\[
\pi([X,Y,W]_+)=(X/W,Y/W),\qquad
\pi^{-1}(x,y)=[x,y,1]_+.
\]
Sotto questa identificazione:
1. l'incidenza ristretta a \(\mathcal U_+\) è l'incidenza affine standard;
2. la funzione di orientazione determinante induce l'orientazione affine standard;
3. la relazione di betweenness definita dal parametro affine è quella standard di \(\mathbb R^2\);
4. la distanza indotta da \(g_H\) sui rappresentanti canonici è la distanza euclidea;
5. le rette parallele sono quelle aventi lo stesso punto improprio (equivalentemente, la stessa direzione non orientata).

**Dimostrazione.** La biiettività di \(\pi\) segue dalla normalizzazione positiva \(W=1\). Un covettore \((a,b,c)\) dà sulla carta l'equazione \(ax+by+c=0\). Per due punti distinti della carta, i rappresentanti normalizzati \((x_1,y_1,1)\), \((x_2,y_2,1)\) non sono antiparalleli; il loro prodotto vettoriale è non nullo e definisce l'unica retta affine non orientata che li contiene. I due segni del covettore rappresentano i due orientamenti della medesima retta geometrica: se \(\mathcal L^+\) mantiene entrambi, l'unicità vale per la retta sottostante non orientata, oppure per la retta orientata dopo aver fissato una convenzione di orientazione a partire dall'ordine dei due punti.

Il determinante dei tre rappresentanti canonici coincide, a segno convenzionale, con il doppio dell'area orientata del triangolo affine. La betweenness è definita dal parametro \(t\in(0,1)\); gli assiomi di ordine lineare e Pasch seguono dalle proprietà dell'ordine reale e dalla linearità delle equazioni delle rette. Per \(P=(x_P,y_P)\) e \(Q=(x_Q,y_Q)\), la differenza dei rappresentanti canonici appartiene a \(H\), e
\[
g_H(\tilde Q-\tilde P,\tilde Q-\tilde P)
=(x_Q-x_P)^2+(y_Q-y_P)^2.
\]
La completezza e la proprietà archimedea sono quelle di \(\mathbb R\) sulla retta affine. Infine, una retta affine \(ax+by+c=0\) ha direzione \((-b,a)\); per un punto esterno passa una e una sola retta affine con tale direzione. Questo prova la versione euclidea dei cinque gruppi, interpretando gli assiomi di incidenza per le rette geometriche non orientate e usando \(g_H\) come dato metrico indipendente. \(\square\)

**Precisazione sul Gruppo III.** Non è la sola azione di \(SL(3,\mathbb R)\) a fornire il gruppo euclideo. La struttura euclidea è la coppia costituita dalla carta affine e dal prodotto scalare \(g_H\). Il suo gruppo di isometrie è \(E(2)=O(2)\ltimes\mathbb R^2\). Una particolare realizzazione matriciale in \(SL(3,\mathbb R)\) può richiedere restrizioni o scelte di rappresentanti; non si deve identificare senza verifica l'intero stabilizzatore proiettivo con \(E(2)\).

### 9.4 Cosa cambia sulla sfera metrica

Sulla stessa varietà \(S^2\), si può introdurre la metrica rotonda
\[
g_{S^2}=R^2 g_{\rm round},\qquad
d_{S^2}(p,q)=R\arccos(p\cdot q).
\]
Le rette geodetiche sono grandi cerchi e i segmenti geodetici minori sono archi di grande cerchio. Questa è una struttura metrica diversa dalla metrica affine sulla carta \(W=1\). La forma semidefinita \(\operatorname{diag}(1,1,0)\) applicata alle differenze dei rappresentanti \(W=1\) produce la metrica euclidea affine; la forma positiva \(\operatorname{diag}(1,1,1)\) sui rappresentanti unitari produce la metrica rotonda solo dopo aver imposto la normalizzazione unitaria e aver usato la distanza angolare, non applicando la stessa formula di differenza affine.

**Assiomi di Hilbert che non sopravvivono globalmente sulla sfera:**
- **Incidenza I:** l'unicità della retta per due punti distinti fallisce per una coppia antipodale; due antipodi appartengono a infiniti grandi cerchi.
- **Ordine II:** un grande cerchio è chiuso, non una retta linearmente ordinata come \(\mathbb R\); non esiste una betweenness globale che trasformi ogni grande cerchio in una retta di Hilbert. Si può definire ordine su archi scelti e in carte/emisferi.
- **Parallele IV:** due grandi cerchi distinti si incontrano in una coppia antipodale; non esistono parallele geodetiche distinte.
- **Congruenza III:** la congruenza va riformulata per segmenti sferici. Le lunghezze geodetiche sono limitate da \(\pi R\), quindi non si conserva la forma illimitata dell'assioma euclideo di trasporto di segmenti arbitrariamente lunghi.
- **Continuità V:** la sfera è metricamente completa, ma ciò non ripristina gli assiomi globali di ordine lineare. La completezza sferica va enunciata nel linguaggio metrico/geodetico, non confusa con la completezza di una retta ordinata di Hilbert.

Dunque il passaggio euclideo→sferico non è un mero cambio di matrice su una carta invariata: è un cambio della struttura metrica e del sistema geodetico, e richiede una nuova assiomatica locale/globale.

### 9.5 Il passaggio da R a C, H e O: cosa è lecito affermare

Il “cambio di algebra” non è un'unica operazione uniforme.

- **R:** lo spazio proiettivo reale \(\mathbb{RP}^2\), con il suo doppio rivestimento orientato \(S^2\), e la carta affine \(\mathbb R^2\).
- **C:** il piano proiettivo complesso \(\mathbb{CP}^2\), definito da rette complesse in \(\mathbb C^3\). La sua geometria Hermitiana e le sue carte affini sono strutture aggiuntive; non è semplicemente la “complessificazione” della sfera reale.
- **H:** il piano proiettivo quaternionico \(\mathbb{HP}^2\) è definito tramite sottospazi quaternionici unidimensionali di \(\mathbb H^3\). L'associatività di \(\mathbb H\) permette la consueta costruzione di coordinate e incidenza. Il teorema di Pappo non vale in generale in questo piano non commutativo.
- **O:** non si può definire \(\mathbb{OP}^2\) sostituendo ingenuamente \(\mathbb H\) con \(\mathbb O\) nella stessa algebra lineare: gli ottonioni non sono associativi. Il piano di Cayley/ottanioni richiede una costruzione specifica, ad esempio mediante la struttura eccezionale di Jordan delle matrici hermitiane \(3\times3\) su \(\mathbb O\); è un piano proiettivo non-desarguesiano di Moufang.
- **Q6:** nel programma già adottato, \(Q_6=(\mathbb Z_2)^6\) è il reticolo/insieme dei vertici dell'ipercubo a sei dimensioni, con la relativa struttura cubicale. Non va identificato senza una mappa e una dimostrazione con una quadrica algebrica \(Q^6\subset\mathbb{CP}^7\). La notazione \(Q^6\) per una quadrica proiettiva di dimensione sei e \(Q_6\) per l'ipercubo sono oggetti diversi. Un eventuale legame con spinori, varietà isotrope o trialità è un ulteriore teorema da costruire, non una conseguenza automatica del cambio di algebra.

### 9.6 Enunciato di specializzazione corretto

Il risultato dimostrabile in questa fase è il **Teorema di Specializzazione Affine** della §9.3: la carta \(W>0\), dotata del prodotto scalare scelto su \(\ker W\), è isometrica e affine a \(\mathbb R^2\), e quindi soddisfa i cinque gruppi di Hilbert nella loro interpretazione standard.

Non è ancora dimostrato il più forte **Teorema di Generazione Universale**, secondo cui un'unica struttura-madre genererebbe automaticamente, cambiando \(\mathbb A\), tutti i piani \(\mathbb{CP}^2\), \(\mathbb{HP}^2\), \(\mathbb{OP}^2\), le sfere di Majorana e \(Q_6\). Questo enunciato resta **OPEN** e deve essere scomposto in mappe specifiche con domini, codomini, invarianti e proprietà di equivarianza.

### 9.7 Stato epistemico

- **PROVED (standard):** \(\mathcal U_+\cong\mathbb R^2\) tramite \((X/W,Y/W)\).
- **PROVED (standard):** con il prodotto scalare fissato su \(\ker W\), la carta è il piano euclideo e soddisfa gli assiomi di Hilbert.
- **PROVED (standard):** \(S^2\) con metrica rotonda è una geometria sferica completa, senza parallele geodetiche globali.
- **CORRECTION:** la funzione determinante \(\omega\) non è da sola una relazione di betweenness.
- **CORRECTION:** il doppio rivestimento orientato ha coppie antipodali di punti, per le quali l'unicità della retta fallisce.
- **OPEN:** un unico teorema di generazione che colleghi in modo canonico R/C/H/O, Majorana e l'ipercubo \(Q_6\).

### 9.8 Antipodalità, diametri e fasci di cerchi massimi — principio PAE

Questa sottosezione formalizza il fatto geometrico che ogni punto di una circonferenza possiede un unico punto antipodale rispetto al centro e che, sulla sfera rotonda, ogni cerchio massimo passante per un punto passa anche per il suo antipodo. È importante distinguere il fatto metrico dall'incidenza.

Sia \(V=\mathbb R^3\) munito di un prodotto scalare positivo definito \(g\), e sia
\[
S_g^2(R)=\{x\in V:g(x,x)=R^2\}.
\]
Per ogni \(P\in S_g^2(R)\), si definisce il suo antipodo
\[
A(P)=-P.
\]
Allora:
1. \(A(A(P))=P\) e \(A(P)\ne P\);
2. \(d_g(P,A(P))=\pi R\), quindi \(A(P)\) è l'unico punto della sfera alla massima distanza geodetica da \(P\);
3. ogni cerchio massimo contenente \(P\) contiene anche \(A(P)\).

**Dimostrazione.** La mappa antipodale è un'involuzione senza punti fissi sulla sfera. Inoltre
\[
\frac{g(P,-P)}{R^2}=-1,
\qquad
d_g(P,-P)=R\arccos(-1)=\pi R.
\]
Per ogni cerchio massimo \(C_n=\{X\in S_g^2(R):g(n,X)=0\}\), se \(P\in C_n\), allora \(g(n,-P)=-g(n,P)=0\), dunque anche \(-P\in C_n\). \(\square\)

**Fascio dei cerchi massimi per una coppia antipodale.** Fissato \(P\), i cerchi massimi che contengono \(P\) e \(-P\) sono parametrizzati dalle normali unitarie \(n\in S_g^2(1)\cap P^\perp\). Se si considerano cerchi orientati, \(n\) e \(-n\) rappresentano le due orientazioni opposte e il parametro è una circonferenza \(S^1\). Se si dimentica l'orientazione del cerchio, si identifica \(n\sim -n\) e il fascio è parametrizzato da \(\mathbb{RP}^1\). Ne segue che la coppia antipodale non determina un cerchio massimo unico: determina un asse e un fascio di cerchi massimi.

**Principio di Antipodalità Equidistante (PAE) — status.** Il PAE è il nome assegnato in questo dossier al lemma metrico appena dimostrato. Non va aggiunto come assioma indipendente alla struttura generale \(\mathcal G_{\rm GPOC}\): nel ramo sferico segue dalla specializzazione a una forma positiva globale e dalla metrica rotonda. In una circonferenza di raggio \(R\), la formulazione corrispondente è che a ogni punto \(P\) corrisponde l'unico antipodo \(A(P)\) a distanza d'arco \(\pi R\); non significa che ogni coppia di punti della circonferenza sia antipodale.

**Conseguenza per G1.2–G1.3.**
- G1.2 deve escludere \(Q=\pm P\) per l'unicità del cerchio massimo: per \(Q=-P\) vi è un intero fascio di cerchi massimi incidenti.
- Per due cerchi massimi distinti, le normali \(n,m\) non parallele determinano, dopo aver fissato l'orientazione e il prodotto scalare ambientali, l'asse rappresentato da \(n\times_g m\); l'intersezione sferica è la coppia antipodale \(\{P,-P\}\). L'ordine delle rette orientate e l'orientazione ambientale possono selezionare un rappresentante secondo una convenzione esplicita; l'incidenza non seleziona da sola uno dei due.
- L'antipodalità non è una nuova relazione di incidenza: è un'involuzione metrica/topologica compatibile con l'incidenza dei cerchi massimi.

**Stato epistemico:** PROVED (standard, nel modello rotondo); SINTESI (inserimento come principio nominato nella GPOC); non è un assioma universale indipendente.

### 9.9 Relatività dell'orizzonte e parallelismo affine

Questa sottosezione precisa il ruolo dell'infinito. Il parallelismo non è una proprietà definita dalla sola incidenza proiettiva: diventa una relazione affine quando si sceglie una retta da dichiarare “retta all'infinito”. Una volta scelta tale retta, il parallelismo è dimostrabile nel modello e non è una congettura.

**Definizione (completamento proiettivo affine).** Sia (V=\mathbb R^3), sia (w\in V^*\setminus\{0\}), e si ponga (H=\ker w). Nel piano proiettivo ordinario
\[
\mathbb P(V)=(V\setminus\{0\})/\mathbb R^*,
\]
la retta
\[
\ell_\infty=\mathbb P(H)
\]
è scelta come retta all'infinito. Il suo complementare
\[
\mathcal A_w=\mathbb P(V)\setminus\ell_\infty
\]
è un piano affine. La carta (w(v)\ne0) ammette il rappresentante unico normalizzato (w(v)=1), e quindi identifica (mathcal A_w) con (H) (dopo aver fissato un'origine affine, equivalentemente una sezione (w(v)=1)).

**Definizione (parallelismo relativo all'orizzonte).** Siano (r,s\) due rette affini distinte di (mathcal A_w), e siano \(\bar r,\bar s\) le loro chiusure proiettive. Si definisce
\[
r\parallel_w s
\quad\Longleftrightarrow\quad
\bar r\cap\bar s\in\ell_\infty.
\]
Nel piano proiettivo reale, due rette proiettive distinte hanno un unico punto d'intersezione. Pertanto, per ogni punto affine (P\notin r), esiste una e una sola retta affine per (P) parallela a (r): è la retta che passa per (P) e per il punto improprio (\bar r\cap\ell_\infty). Questo è il teorema affine delle parallele, conseguenza della struttura di piano proiettivo reale più la scelta di (\ell_\infty).

**Formulazione nella copertura orientata.** Nel modello
\[
\mathbb P^+(V)=(V\setminus\{0\})/\mathbb R_{>0}\cong S^2,
\]
la retta all'infinito ordinaria si solleva alla circonferenza
\[
\ell_\infty^+=\{[h]_+:h\in H\setminus\{0\}\}\cong S^1.
\]
Ogni punto improprio non orientato di \(\ell_\infty\cong\mathbb{RP}^1\) ha due sollevamenti antipodali su \(\ell_\infty^+\). La chiusura orientata di una retta affine incontra l'orizzonte orientato in una coppia antipodale; dunque, nel rivestimento (S^2), il parallelismo va formulato tramite l'uguaglianza della coppia \(\{u,-u\}\), non scegliendo arbitrariamente uno dei due punti. Il quoziente antipodale restituisce il singolo punto improprio usuale.

**Principio di Relatività dell'Orizzonte (PRO) — formulazione precisa.** Se si sostituisce (w) con un altro covettore non nullo (w'), in generale cambia la retta dichiarata all'infinito e quindi cambia la relazione affine (\parallel_w). La struttura proiettiva (mathbb P(V)) e la sua incidenza restano invariate; cambia la sua decomposizione in orizzonte e carta affine. Più precisamente, ogni scelta di retta proiettiva come orizzonte produce una struttura affine sul complementare. Non si afferma che la metrica euclidea sia preservata: per ottenere la geometria euclidea occorre inoltre scegliere un prodotto scalare positivo su (H). La metrica non è determinata dalla sola scelta dell'orizzonte.

**Distinzione rispetto alle geometrie non euclidee.**
- Il piano affine ottenuto dal piano proiettivo reale scegliendo una retta all'infinito soddisfa l'unicità della parallela nel senso affine.
- Il modello iperbolico di Klein usa una regione propria di un piano proiettivo e una metrica/struttura di incidenza geodetica specifica: le sue “parallele” iperboliche non si ottengono semplicemente cambiando la retta all'infinito di un piano affine reale standard.
- Sulla sfera rotonda, le geodetiche sono cerchi massimi e due cerchi massimi distinti si incontrano in due punti antipodali: non esistono parallele geodetiche distinte.

**Chiarimento epistemico: “all'infinito è indimostrabile”.** La frase è impropria. Nel completamento proiettivo, i punti all'infinito sono punti definiti formalmente dalla retta \(\ell_\infty\), e le loro proprietà d'incidenza si dimostrano come quelle degli altri punti. Ciò che non segue dai soli assiomi d'incidenza e ordine di Hilbert è l'unicità della parallela: essa è una proprietà affine/euclidea aggiunta (equivalente, nei sistemi assiomatici usuali, alla forma euclidea del postulato delle parallele). Una volta fissato il modello proiettivo-affine sopra, l'unicità segue dal teorema d'incidenza proiettiva.

**Stato epistemico.**
- **PROVED (standard):** dato un piano proiettivo reale e una retta \(\ell_\infty\), il complementare è un piano affine e vale l'unicità della parallela.
- **PROVED (standard):** nella copertura orientata (S^2\), un punto improprio non orientato si solleva a una coppia antipodale; il parallelismo deve identificare tale coppia.
- **SINTESI:** il nome “Principio di Relatività dell'Orizzonte” per l'osservazione che il parallelismo affine dipende dalla scelta di \(\ell_\infty\).
- **OPEN:** una classificazione, interna al programma GPOC, delle strutture metriche ammissibili per orizzonti diversi e delle trasformazioni che le collegano.


### 9.10 Trasformazioni proiettive fra orizzonti e criterio di conservazione metrica

Questa sezione rende esplicito il cambio di orizzonte della §9.9 mediante matrici. Si distinguono: (i) l'azione proiettiva, (ii) la trasformazione affine indotta quando l'orizzonte è preservato, (iii) la trasformazione fra carte affini con orizzonti diversi, e (iv) la conservazione della metrica.

#### 9.10.1 Azione proiettiva e trasporto dell'orizzonte

Sia (V=H\oplus\mathbb R e), con (w(h+te)=t), così che (H=\ker w\) è l'orizzonte iniziale. Sia (A\in GL(V)). La trasformazione proiettiva associata è
\[
[A]:\mathbb P(V)\longrightarrow\mathbb P(V),\qquad [v]\longmapsto[Av].
\]
L'immagine dell'orizzonte iniziale è
\[
H'=A(H),\qquad w'=w\circ A^{-1},\qquad H'=\ker w'.
\]
Quindi (A) induce una corrispondenza proiettiva fra la carta affine complementare a (H) e quella complementare a (H'). L'incidenza è preservata: punti collineari restano collineari e rette incidenti restano incidenti. Non è invece garantito che sia preservata la relazione di parallelismo definita dalle due scelte di orizzonte.

La matrice (A) è definita a meno di un fattore scalare non nullo nella trasformazione proiettiva. Tale fattore non cambia ([A]), (H') né la mappa sulle coordinate omogenee.

#### 9.10.2 Formula in coordinate: trasformazione fra carte

Rispetto alla decomposizione (V=H\oplus\mathbb R e\), scriviamo
\[
A=\begin{pmatrix}B&b\\ c^T&d\end{pmatrix},
\]
con (B\in M_{2}(\mathbb R)), (b,c\in\mathbb R^2), (d\in\mathbb R). Un punto della carta iniziale ha rappresentante ((x,1)), con (x\in\mathbb R^2). Dove (c^Tx+d\ne0), la carta finale associata a (H'=A(H)) dà
\[
f_A(x)=\frac{Bx+b}{c^Tx+d}.
\]
Questa è una trasformazione proiettiva fra carte affini. Il denominatore individua il luogo che viene mandato all'orizzonte finale; la formula è definita soltanto fuori da quel luogo.

Il caso (c=0) è precisamente il caso in cui (A) preserva l'orizzonte iniziale (H) (e dunque la carta affine, come insieme). La formula si riduce a
\[
f_A(x)=\frac{B}{d}x+\frac bd,
\]
una trasformazione affine, con (d\ne0) e (B\) invertibile. In questo caso il punto improprio di ogni retta è preservato, quindi è preservata la classe di parallelismo.

Se (c\ne0), l'orizzonte cambia e la trasformazione è genuinamente proiettiva, non affine nella carta iniziale. In generale una famiglia di rette parallele nella prima carta viene mandata in una famiglia di rette concorrenti nel punto che è immagine del loro punto improprio rispetto alla nuova carta. Non si tratta di una perdita d'incidenza: cambia la classificazione affine delle direzioni.

#### 9.10.3 Trasporto di una metrica e condizione di isometria

Siano (G) e (G') le matrici simmetriche positive definite dei prodotti scalari scelti rispettivamente sui due piani vettoriali delle direzioni (H) e (H'), dopo aver fissato basi. Per una mappa (f_A), la metrica euclidea della carta iniziale si trasporta alla carta finale tramite il tensore
\[
g_{\mathrm{tr}}(y)
=(D f_A^{-1}|_y)^T G\,(D f_A^{-1}|_y).
\]
Questa è una metrica ben definita sul dominio in cui la trasformazione è regolare. In generale dipende dal punto (y): una trasformazione proiettiva che cambia l'orizzonte non trasporta la metrica euclidea in una metrica euclidea costante.

Equivalentemente, (f_A) è un'isometria fra le due metriche euclidee costanti se e solo se
\[
(D f_A(x))^T G' D f_A(x)=G
\]
per ogni (x) nel dominio. Per (c=0), (D f_A=B/d) è costante e la condizione diventa
\[
\left(\frac Bd\right)^T G'\left(\frac Bd\right)=G.
\]
Questa è la condizione esatta di compatibilità metrica nel caso affine: preservare l'orizzonte non basta; la parte lineare deve anche essere ortogonale rispetto alle metriche scelte (a meno del fattore già incorporato in (B/d)).

Per (c\ne0), il Jacobiano è
\[
D f_A(x)=
\frac{B(c^Tx+d)-(Bx+b)c^T}{(c^Tx+d)^2}.
\]
La condizione isometrica deve essere verificata punto per punto. In particolare, non si può concludere che una trasformazione proiettiva che cambia orizzonte sia un'isometria euclidea solo perché conserva l'incidenza. Una trasformazione proiettiva globale del piano euclideo che sia un'isometria deve preservare la retta all'infinito; dunque, nel caso euclideo globale, deve essere affine. Questa è la distinzione strutturale fra equivalenza proiettiva ed equivalenza metrica.

#### 9.10.4 Esempio esatto di cambio d'orizzonte

Consideriamo
\[
A_\lambda=
\begin{pmatrix}
1&0&0\\
0&1&0\\
\lambda&0&1
\end{pmatrix},
\qquad \lambda\ne0.
\]
Il vecchio orizzonte è (W=0); il nuovo è l'immagine del vecchio orizzonte, che in coordinate di arrivo è
\[
W'-\lambda X'=0.
\]
La trasformazione sulla carta iniziale (W=1) è
\[
(x,y)\longmapsto
\left(\frac{x}{1+\lambda x},\frac{y}{1+\lambda x}\right),
\qquad 1+\lambda x\ne0.
\]
La vecchia retta impropria è mandata nella nuova retta impropria. Le rette orizzontali (y=k), parallele fra loro nella carta iniziale, diventano
\[
y'=k(1-\lambda x')
\]
nella carta finale: per valori distinti di (k), queste rette passano tutte per il punto \((1/\lambda,0)\), che è il punto affine che rappresenta il vecchio punto improprio della direzione orizzontale nella nuova carta. Quindi una classe di parallele della vecchia carta diventa una classe di rette concorrenti nella nuova carta. La trasformazione è regolare fuori da (1+\lambda x=0), ma non è un'isometria euclidea globale.

Questo esempio mostra in modo concreto il contenuto del Principio di Relatività dell'Orizzonte: l'incidenza proiettiva è invariata, mentre la nozione affine di direzione dipende dall'orizzonte scelto.

#### 9.10.5 Teorema di compatibilità proiettivo-affine-metrica

**Teorema.** Sia (A\in GL(3,\mathbb R)) e sia ([A]) la trasformazione proiettiva indotta. Fissati due orizzonti (H,H') con (A(H)=H'), la mappa indotta fra i complementari:
1. preserva sempre l'incidenza;
2. preserva il parallelismo affine se e solo se preserva la retta all'infinito della carta considerata, ossia è affine in quelle coordinate;
3. preserva le metriche euclidee costanti (G,G') se e solo se è affine e la sua parte lineare (L) soddisfa (L^T G'L=G).

**Dimostrazione.** Il punto 1 segue dalla definizione di trasformazione proiettiva lineare: (A) manda sottospazi vettoriali in sottospazi della stessa dimensione e preserva l'inclusione. Per il punto 2, le direzioni affini sono precisamente i punti della retta all'infinito; preservare le classi di parallele equivale a preservare tale retta. Nelle coordinate a blocchi questo equivale a (c=0), e la formula diventa affine. Per il punto 3, un'isometria euclidea globale manda rette geodetiche (rette) in rette e preserva la distanza; le trasformazioni proiettive che sono isometrie euclidee globali sono affini, e la condizione differenziale costante è esattamente (L^TG'L=G). Viceversa, una mappa affine con tale condizione lineare preserva le distanze. \(\square\)

**Nota sulle ipotesi.** Il punto 2 riguarda la preservazione della struttura affine completa, non la coincidenza accidentale di una singola coppia di rette parallele. Il punto 3 riguarda un'isometria globale fra intere carte euclidee, non una possibile isometria locale su un dominio proprio con metriche non costanti.

#### 9.10.6 Stati epistemici e conseguenza per GPOC

- **PROVED (standard):** una matrice invertibile induce una trasformazione proiettiva che preserva l'incidenza.
- **PROVED (standard):** la trasformazione fra carte è (f_A(x)=(Bx+b)/(c^Tx+d)).
- **PROVED (standard):** preservazione dell'orizzonte equivale a trasformazione affine; la preservazione metrica richiede inoltre (L^TG'L=G).
- **PROVED (esempio esatto):** la matrice (A_\lambda) cambia l'orizzonte e trasforma la classe (y=k) in una famiglia concorrente nella nuova carta.
- **SINTESI:** la separazione esplicita dei tre livelli — proiettivo, affine, metrico — come criterio operativo della GPOC.
- **OPEN:** classificare le orbite delle metriche (G) sotto il gruppo delle trasformazioni proiettive ammissibili, includendo eventuali strutture sferiche e orientate compatibili.
