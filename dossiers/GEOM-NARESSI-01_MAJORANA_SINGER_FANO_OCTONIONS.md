# GEOM-NARESSI-01 — Majorana–Singer–Fano, sette sottalgebre quaternioniche e 3-forma ottonionica

**Repository:** fabianleonaressi95/BBGN-Research  
**Branch:** research/geom-naressi-fano-octonion-majorana-2027-01-02  
**Date:** 2027-01-02  
**Scope:** complemento geometrico a GEOM-BB-13C–13E, GEOM-BB-13G e D29.  
**Status:** risultati combinatori e algebrici finiti accompagnati da certificato esatto; identificazione delle costellazioni di Majorana con le sette sottalgebre e ponte completo verso Q6 ancora OPEN.

## 1. Scopo e dipendenze

Questo dossier non duplica la rappresentazione Fano–Q6 già costruita in GEOM-BB-13C, né l'ostruzione Spin(6) di GEOM-BB-13D o il gruppo binario di GEOM-BB-13E. Aggiunge un livello diverso: la realizzazione delle sette rette di Fano come sette sottalgebre quaternioniche dell'algebra degli ottonioni e la verifica esatta della 3-forma orientata associata.

Dipendenze e riferimenti interni:

- dossiers/GEOM-BB-13C_FANO_Q6_MAJORANA_INTERTWINER.md: modulo di augmentazione reale di dimensione 6 e sua isometria alle sei direzioni Majorana Q6.
- dossiers/GEOM-BB-13D_SPIN_LIFT_OBSTRUCTION.md: il rappresentante Fano a sei dimensioni non ammette un sollevamento omomorfo a Spin(6).
- dossiers/GEOM-BB-13E_BINARY_FANO_SPINORS.md: estensione binaria e spinori chirali.
- dossiers/GEOM-BB-13G_ORIENTED_PROJECTIVE_CELESTIAL_POINCARE_FROLOV_BRIDGE.md: distinzione fra sfera celeste e sfera di Poincaré.
- dossiers/D29_BASE7_SPIRAL_SINGER_Q6.md: identificazione di F_8, elemento primitivo e azione di Singer su Q6.

La nuova costruzione deve restare distinta dalla rappresentazione a sei dimensioni: una agisce su Im(O) ≅ R^7 e conserva una 3-forma; l'altra è il modulo di augmentazione di R^7.

## 2. Etichettatura ciclica coerente del piano di Fano

Sia
\[
\mathbb F_8=\mathbb F_2[\alpha]/(\alpha^3+\alpha+1).
\]
L'elemento \(\alpha\) è primitivo. Usiamo la base \((1,\alpha,\alpha^2)\) e numeriamo i sette punti non nulli con
\[
p_k=\alpha^k,\qquad k\in\mathbb Z/7\mathbb Z.
\]
La moltiplicazione per \(\alpha\) è la trasformazione lineare
\[
A(a,b,c)=(c,a+c,b),
\qquad
A=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},
\]
ed ha ordine 7. In questa etichettatura la retta iniziale è
\[
D=\{0,1,3\},
\]
poiché \(1+\alpha+\alpha^3=0\). Le sette rette sono
\[
L_i=\{i,i+1,i+3\}\pmod 7.
\]
Il ciclo di Singer è \(\tau(k)=k+1\).

Questa scelta di etichettatura è essenziale: l'indice ciclico \(k\) è l'esponente di \(\alpha\), non il normale intero binario usato come etichetta. La matrice A coincide con quella già usata nel dossier D29.

## 3. Le sette sottalgebre quaternioniche

Sia \(\mathbb O\) l'algebra reale degli ottonioni, con base
\[
1,e_0,\ldots,e_6
\]
e orientazione Fano scelta in modo che
\[
e_i e_{i+1}=e_{i+3},\qquad i\pmod 7,
\]
con gli indici ciclici e le regole anticommutative. Definiamo
\[
\mathbb H_i=\operatorname{span}_{\mathbb R}
\{1,e_i,e_{i+1},e_{i+3}\}.
\]
Per la struttura standard degli ottonioni, ciascuna \(\mathbb H_i\) è una sottalgebra associativa isomorfa a \(\mathbb H\).

Ogni punto Fano appartiene a tre rette. Due rette distinte hanno esattamente un punto in comune. Pertanto:
\[
\dim_{\mathbb R}(\mathbb H_i\cap\mathbb H_j)=2
\quad(i\ne j),
\]
e, se \(L_i\cap L_j=\{r\}\),
\[
\mathbb H_i\cap\mathbb H_j
=\operatorname{span}_{\mathbb R}\{1,e_r\}.
\]
Sulle parti immaginarie l'intersezione è la retta \(\mathbb R e_r\).

## 4. Proiettori, momenti e isotropia al secondo ordine

Poniamo \(V=\operatorname{Im}\mathbb O\simeq\mathbb R^7\). Per ogni retta \(L_i\), sia
\[
W_i=\operatorname{span}_{\mathbb R}\{e_k:k\in L_i\}
\]
e sia \(\Pi_i:V\to V\) il proiettore ortogonale su \(W_i\).

Poiché ogni punto appartiene a esattamente tre rette,
\[
\boxed{\sum_{i=0}^6\Pi_i=3I_7.}
\]
È un'identità esatta di operatori diagonali nella base Fano. La configurazione è quindi isotropa al secondo momento rispetto a questa famiglia di proiettori.

Definiamo inoltre
\[
C_{ij}=\operatorname{tr}(\Pi_i\Pi_j).
\]
Le rette hanno cardinalità 3 e le intersezioni a coppie hanno cardinalità 1; dunque
\[
\boxed{C=2I_7+J_7.}
\]
La stessa matrice è \(BB^T\), dove B è la matrice d'incidenza rette-punti. Ne segue
\[
\operatorname{spec}(C)=\{9,2,2,2,2,2,2\},
\qquad \det C=576.
\]
Questi invarianti metrici e d'incidenza non conservano, da soli, i segni della moltiplicazione ottonionica.

## 5. La 3-forma orientata e il prodotto vettoriale

Sia \(e^0,\ldots,e^6\) la base duale. Nella convenzione ciclica adottata, definiamo
\[
\boxed{
\varphi=\sum_{i=0}^6
e^i\wedge e^{i+1}\wedge e^{i+3},
}
\]
con indici modulo 7. Questa è la 3-forma positiva di tipo \(G_2\) associata alla scelta orientata.

Il prodotto vettoriale su V è definito da
\[
\langle u\times v,w\rangle=\varphi(u,v,w),
\]
e la moltiplicazione degli ottonioni da
\[
uv=-\langle u,v\rangle+u\times v
\qquad (u,v\in V).
\]
La proprietà di norma del prodotto vettoriale è
\[
\boxed{
|u\times v|^2=|u|^2|v|^2-\langle u,v\rangle^2.
}
\]
Il certificato controlla questa identità per polarizzazione, usando soltanto matrici intere: per i generatori \(C_i(v)=e_i\times v\),
\[
C_i^TC_j+C_j^TC_i
=2\delta_{ij}I-E_{ij}-E_{ji}.
\]
Questa identità certifica la struttura di prodotto vettoriale euclideo della 3-forma nella convenzione scelta.

## 6. Singer, stabilizzatore senza segni e sollevamenti con segni

La permutazione di Singer \(\tau(k)=k+1\) conserva ogni tripla orientata della somma ciclica, quindi
\[
\tau^*\varphi=\varphi.
\]
La sua azione sulle sette sottalgebre è
\[
\mathbb H_i\longmapsto\mathbb H_{i+1}.
\]
Questa è una simmetria esatta di ordine 7 della struttura ottonionica orientata.

Occorre distinguere l'azione sulle etichette dall'azione sui generatori immaginari. Per \(g\in GL(3,2)\), sia \(\sigma_g\) la permutazione indotta sui sette elementi non nulli di F_8. In generale la permutazione senza segni \(e_k\mapsto e_{\sigma_g(k)}\) non conserva \(\varphi\). Il sollevamento monomiale ha la forma
\[
e_k\longmapsto s_k e_{\sigma_g(k)},
\qquad s_k\in\{\pm1\}.
\]
La condizione esatta è
\[
s_i s_{i+1}s_{i+3}\,
\varphi(e_{\sigma_g(i)},e_{\sigma_g(i+1)},e_{\sigma_g(i+3)})=1
\quad\text{per ogni }i.
\]

L'enumerazione completa certifica:

- \(|GL(3,2)|=168\);
- per ciascuna delle 168 permutazioni Fano esistono esattamente 8 assegnazioni di segni che preservano \(\varphi\);
- il nucleo dei sollevamenti con permutazione identica ha 8 elementi ed è isomorfo a \((C_2)^3\);
- il gruppo delle trasformazioni monomiali firmate che preservano \(\varphi\) ha ordine \(8\cdot168=1344\);
- le permutazioni che preservano \(\varphi\) senza alcuna correzione di segno sono esattamente 21, cioè il sottogruppo \(7{:}3\) che contiene il ciclo di Singer.

Il certificato enumera le matrici di \(GL(3,2)\), i segni e le sette condizioni di prodotto. Non presume una presentazione astratta o una scissione dell'estensione
\[
1\longrightarrow (C_2)^3
\longrightarrow \widetilde G_{\rm mon}
\longrightarrow GL(3,2)
\longrightarrow 1.
\]
La struttura del gruppo come prodotto semidiretto, se necessaria, richiede una verifica separata.

Questo risultato è compatibile con la distinzione studiata da Rausch de Traubenberg–Slupinski fra lo stabilizzatore senza segni del fattore orientato e l'azione completa con i fattori di composizione. La precisa identificazione di ogni convenzione di segno va confrontata con le definizioni del loro articolo, non soltanto con l'ordine dei gruppi.

## 7. Majorana: due rappresentazioni diverse, non una sola identificazione

La rappresentazione regolare di \(C_7\) sui sette punti ha carattere con tutti i sette caratteri lineari una volta ciascuno. La rappresentazione irriducibile di spin \(j=3\), ristretta alla rotazione \(R_z(2\pi/7)\), ha pesi \(m=-3,\ldots,3\) e autovalori
\[
\omega^{-m},\qquad \omega=e^{2\pi i/7}.
\]
Pertanto è equivalente alla rappresentazione regolare di \(C_7\). Un intertwiner esplicito è la trasformata di Fourier
\[
T(e_k)=\frac1{\sqrt7}\sum_{m=-3}^{3}\omega^{-mk}|3,m\rangle,
\qquad
T P=R_z(2\pi/7)T.
\]
Il certificato verifica l'identità sugli esponenti modulo 7, senza approssimazioni numeriche.

Questa equivalenza riguarda la rappresentazione lineare di dimensione 7. Non significa che uno stato di spin 3 abbia sette stelle di Majorana: ne ha \(2j=6\).

Uno stato di spin \(7/2\) ha invece sette stelle. Un ettagono regolare sull'equatore è una costellazione invariata come insieme sotto la rotazione di \(2\pi/7\). Tuttavia la rappresentazione di spin semi-intero soddisfa \(R_z(2\pi)=-I\), quindi la rotazione genera un'azione proiettiva di \(C_7\) sullo stato/raggio, o una rappresentazione del gruppo di copertura ciclico di ordine 14. Non è lo stesso intertwiner lineare del caso spin 3.

**OPEN:** non è stata costruita una mappa equivarante che identifichi le sette stelle con le sette sottalgebre quaternioniche. Sono oggetti di natura diversa (punti della sfera contro sottospazi quaternionici di \(\mathbb O\)); occorrono dati aggiuntivi e un criterio geometrico non arbitrario.

## 8. Rapporto esatto e limite rispetto a Q6

GEOM-BB-13C costruisce già il modulo reale di augmentazione
\[
A_P=\{x\in\mathbb R^7:\sum_{p\in P}x_p=0\}
\]
di dimensione 6 e lo identifica isometricamente con le sei direzioni Majorana di Q6. Il presente dossier aggiunge la 3-forma su \(\operatorname{Im}\mathbb O\simeq\mathbb R^7\) e i suoi sollevamenti monomiali firmati.

Non segue automaticamente che il gruppo firmato di ordine 1344 agisca sul modulo \(A_P\): i cambi di segno sulle coordinate non preservano in generale la retta costante \(\mathbb R(1,\ldots,1)\), quindi non inducono necessariamente l'azione sul suo ortogonale. L'azione senza segni di \(GL(3,2)\) preserva invece la decomposizione \(\mathbb R^7=\mathbb R\mathbf1\oplus A_P\), ed è proprio quella già trattata in GEOM-BB-13C.

Inoltre l'ostruzione di GEOM-BB-13D riguarda il sollevamento della specifica rappresentazione \(GL(3,2)\to SO(6)\) a Spin(6). Non è contraddetta dalla presenza di un gruppo di trasformazioni monomiali in \(G_2\) su \(\mathbb R^7\): sono rappresentazioni, dimensioni e problemi di sollevamento differenti.

**OPEN:** costruire una mappa naturale, compatibile con le azioni e con le strutture di Clifford, fra la 3-forma ottonionica in dimensione 7 e il modulo Q6 di dimensione 6. Nessun operatore su tutti i 64 vertici Q6 è definito qui.

## 9. Claim ledger

| Claim | Status |
|---|---|
| Le sette rette \(L_i=\{i,i+1,i+3\}\) sono il piano di Fano nella numerazione tramite potenze di \(\alpha\) | **EXACT_CERTIFICATE** |
| Le sette \(\mathbb H_i\) sono sottalgebre quaternioniche standard degli ottonioni | **PROVED** (struttura standard; orientazione esplicitata) |
| Intersezioni a coppie \(\mathbb H_i\cap\mathbb H_j=\operatorname{span}\{1,e_r\}\) | **PROVED** |
| \(\sum_i\Pi_i=3I_7\) e \(C=2I_7+J_7\) | **EXACT_CERTIFICATE** |
| La 3-forma ciclica definisce il prodotto vettoriale euclideo | **EXACT_CERTIFICATE** (identità finite esatte) |
| Singer \(C_7\) conserva la 3-forma senza correzioni di segno | **EXACT_CERTIFICATE** |
| Ogni \(g\in GL(3,2)\) ammette esattamente 8 sollevamenti monomiali firmati che preservano \(\varphi\) | **EXACT_CERTIFICATE** |
| Il gruppo monomiale firmato ha ordine 1344 e nucleo \((C_2)^3\) | **EXACT_CERTIFICATE** |
| Lo stabilizzatore senza segni ha ordine 21 | **EXACT_CERTIFICATE** |
| Il modulo di punti di Fano a dimensione 6 è quello di GEOM-BB-13C | **PROVED** (riferimento interno) |
| Identificazione delle sette sottalgebre con sette stelle di Majorana | **OPEN** |
| Sollevamento Spin(6) della rappresentazione di GEOM-BB-13C | **FALSIFICATO** da GEOM-BB-13D |
| Intertwiner completo ottonioni–Q6 e operatore su 64 stati | **OPEN** |

## 10. Riproducibilità

Eseguire:
    python certificates/geom_naressi_01_fano_octonion_majorana.py
e:
    python -m unittest tests.test_geom_naressi_01_fano_octonion -v

Il certificato usa esclusivamente la standard library Python e aritmetica intera esatta. Non richiede NumPy, SciPy, GAP o Lean.

Il certificato verifica il modello finito definito in questo dossier; non certifica l'intera letteratura, un'identificazione fisica, né l'intertwiner ancora aperto verso Q6.

## 11. Bibliografia essenziale

1. J. C. Baez, “The Octonions,” *Bulletin of the American Mathematical Society* 39 (2002), 145–205. DOI: [10.1090/S0273-0979-01-00934-X](https://doi.org/10.1090/S0273-0979-01-00934-X). Versione online: [The Octonions](https://math.ucr.edu/home/baez/octonions/).
2. M. Rausch de Traubenberg and M. J. Slupinski, “Commutation relations of \(\mathfrak g_2\) and the incidence geometry of the Fano plane,” arXiv:2207.13946 (2022), [https://arxiv.org/abs/2207.13946](https://arxiv.org/abs/2207.13946).
3. E. Majorana, “Atomi orientati in campo magnetico variabile,” *Il Nuovo Cimento* 9 (1932), 43–50.
4. Repository: GEOM-BB-13C, GEOM-BB-13D, GEOM-BB-13E, GEOM-BB-13G, D29, citati sopra.

## 12. Prossimi problemi

1. Confrontare, con le convenzioni e i fattori di composizione espliciti di arXiv:2207.13946, il gruppo di stabilizzatori senza segni di ordine 21 e il gruppo monomiale firmato di ordine 1344.
2. Determinare se l'estensione monomiale con nucleo \((C_2)^3\) su \(GL(3,2)\) scinde e identificare il gruppo astratto senza affidarsi soltanto all'ordine.
3. Costruire la mappa geometrica (se esiste) fra la costellazione equatoriale di spin \(7/2\), le sette rette Fano e i sette sottospazi \(\mathbb H_i\).
4. Studiare se la 3-forma \(\varphi\) e il modulo di augmentazione \(A_P\) determinino un oggetto naturale di dimensione 6 compatibile con GEOM-BB-13C.
5. Solo dopo questi test, formulare un operatore Q6 che rispetti le azioni e le strutture già certificate.

---
**Change log — 2027-01-02:** prima versione. Aggiunge il certificato esatto per proiettori Fano, 3-forma ottonionica, Singer e sollevamenti monomiali firmati. Nessun merge richiesto o eseguito.
