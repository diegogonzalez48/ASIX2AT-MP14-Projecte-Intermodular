# RA2. Dissenya projectes relacionats amb les competències expressades en el títol, desenvolupant-ne explícitament les fases que el componen

> **On s'aplica:** capítol 2 de la [memòria](../02-PLANTILLES-PROJECTE/01-memoria-tecnica.md) i plantilla de [pressupost i finançament](../02-PLANTILLES-PROJECTE/02-pressupost-i-financament.md).

Un cop sabem quina necessitat resol el projecte (RA1), cal **dissenyar-lo**: reunir informació, comprovar que és viable, dividir-lo en fases, fixar-ne els objectius i l'abast, calcular-ne els recursos i el cost, decidir com es finança, documentar-lo i definir com se'n garantirà la qualitat. Aquest RA correspon al que la gestió de projectes anomena **planificació del projecte** i al que la norma UNE 157001 anomena **memòria i pressupost** d'un projecte tècnic.

---

## 2.1 Recopila informació relativa als aspectes que seran tractats en el projecte

### Tipus d'informació que cal reunir

| Àmbit | Què cal saber | Fonts |
| :--- | :--- | :--- |
| **Organització** | Usuaris, departaments, horaris, processos crítics | Entrevistes, organigrama |
| **Situació tècnica actual** | Inventari de maquinari i programari, versions, topologia, adreçament, serveis, contractes de suport | Inventari, eines de descobriment de xarxa, documentació existent |
| **Requeriments** | Funcionals, no funcionals i restriccions (RA1) | Entrevistes, plec de condicions si n'hi ha |
| **Tecnologia** | Alternatives, compatibilitats, cicle de vida i suport de cada producte | Documentació oficial dels fabricants, RFC, guies de bones pràctiques |
| **Normativa** | Lleis i normes aplicables | Butlletins oficials, guies de les autoritats |
| **Mercat** | Preus, proveïdors, terminis de lliurament | Catàlegs, pressupostos de proveïdors |

### Qualitat de les fonts

Les decisions tècniques s'han de basar en **fonts primàries i verificables**: documentació oficial del fabricant, estàndards (IETF, IEEE, ISO), guies d'organismes de referència (CIS, NIST, CCN-CERT, INCIBE). Els fòrums i les publicacions de tercers poden ajudar a trobar una solució, però no substitueixen la font oficial. Cada font es cita en el format acordat (APA 7) i, en el cas de productes, se n'anota la **versió** i la **data de consulta**: el cicle de vida del programari canvia ràpidament.

### Inventari de la situació inicial

Un inventari útil inclou, per a cada element: identificador, tipus, model o versió, ubicació, funció, propietari, estat de suport (data de fi de suport) i dependències. Sense inventari no es pot dimensionar ni planificar una migració.

---

## 2.2 Realitza l'estudi de viabilitat tècnica del projecte

### Què és la viabilitat

Un projecte és viable si **es pot fer** amb els recursos, el temps i les restriccions disponibles. L'estudi de viabilitat es fa **abans** de comprometre's i pot concloure que el projecte no es fa, que es fa amb un abast reduït o que es fa d'una altra manera.

| Dimensió | Pregunta |
| :--- | :--- |
| **Tècnica** | Existeix la tecnologia? És compatible amb el que ja hi ha? Tenim els coneixements? |
| **Econòmica** | El benefici supera el cost? Hi ha pressupost? (es desenvolupa a 2.6 i 2.7) |
| **Operativa** | Els usuaris i el personal la podran fer servir i mantenir? |
| **Legal** | Compleix la normativa? Hi ha llicències adequades? |
| **Temporal** | Es pot acabar abans de la data límit? |

### Comparativa d'alternatives

La manera habitual de justificar una decisió tècnica és una **matriu de decisió ponderada**:

1. Es defineixen els **criteris** a partir dels requeriments (cost, rendiment, seguretat, suport, facilitat d'administració, llicència…).
2. S'assigna un **pes** a cada criteri segons la seva importància (la suma dels pesos és 100 %).
3. Es puntua cada alternativa en cada criteri (p. ex. de 0 a 10).
4. Es multiplica cada puntuació pel pes i se sumen els resultats.

| Criteri | Pes | Alternativa A | Alternativa B | Alternativa C |
| :--- | :---: | :---: | :---: | :---: |
| Cost total a 3 anys | 30 % | 8 | 5 | 9 |
| Seguretat i actualitzacions | 25 % | 9 | 9 | 6 |
| Facilitat d'administració | 20 % | 7 | 9 | 5 |
| Suport i comunitat | 15 % | 8 | 9 | 6 |
| Escalabilitat | 10 % | 7 | 8 | 6 |
| **Total ponderat** | 100 % | **7,95** | **7,70** | **6,70** |

!!! warning "Fer servir bé la matriu"
    Els pesos s'han de fixar **abans** de puntuar, a partir dels requeriments, i s'han de justificar. Si es canvien per fer guanyar l'alternativa preferida, la matriu deixa de ser una justificació.

### Cicle de vida i suport

Una alternativa no és viable si el producte arribarà a la **fi de suport** durant la vida útil prevista de la solució: deixarà de rebre actualitzacions de seguretat. Cal comprovar el calendari de suport de cada sistema operatiu, aplicació i firmware.

---

## 2.3 Identifica les fases del projecte i el seu contingut

### Cicle de vida d'un projecte

Segons els marcs de gestió de projectes (ISO 21500, PMBOK), tot projecte passa per cinc grups de processos:

| Fase | Contingut | Lliurament típic |
| :--- | :--- | :--- |
| **Inici** | Necessitat, objectius generals, viabilitat, aprovació | Acta de constitució o avantprojecte |
| **Planificació** | Abast, tasques, calendari, costos, riscos, qualitat | Pla del projecte (memòria) |
| **Execució** | Fer el treball: instal·lar, configurar, migrar, formar | Sistema implantat |
| **Seguiment i control** | Mesurar l'avanç, gestionar canvis i incidències | Informes d'estat, registres |
| **Tancament** | Acceptació, documentació final, lliçons apreses | Acta de lliurament, informe final |

### Fases típiques d'un projecte d'infraestructura

1. **Anàlisi** de la situació i dels requeriments.
2. **Disseny** de la solució (arquitectura, adreçament, seguretat).
3. **Preparació**: compra, recepció i preparació de l'entorn.
4. **Implantació** en un entorn de proves (pilot).
5. **Proves** funcionals, de rendiment i de seguretat.
6. **Posada en producció** (migració, tall de servei planificat).
7. **Formació** dels usuaris i del personal tècnic.
8. **Lliurament** i tancament, amb la documentació final.
9. **Suport posterior** o període de garantia.

---

## 2.4 Estableix els objectius que es pretenen aconseguir identificant-ne l'abast

### Objectius SMART

Un objectiu ben formulat és **SMART**:

| Lletra | Significat | Pregunta |
| :---: | :--- | :--- |
| **S** | Específic (*Specific*) | Què exactament? |
| **M** | Mesurable (*Measurable*) | Com sabrem que s'ha assolit? |
| **A** | Assolible (*Achievable*) | És realista amb els recursos? |
| **R** | Rellevant (*Relevant*) | Respon a una necessitat? |
| **T** | Temporal (*Time-bound*) | Per a quan? |

Exemple: «Reduir el temps de recuperació d'un servidor caigut de 2 dies a menys de 4 hores abans del final del projecte, comprovat amb una restauració completa en un entorn de proves.»

Els objectius es divideixen en un **objectiu general** (el propòsit del projecte) i **objectius específics** (els resultats concrets que el fan possible). Cada objectiu específic ha de tenir un **indicador** que es farà servir al seguiment (RA4) i a les conclusions de la memòria.

### Abast

L'**abast** defineix **què inclou i què no inclou** el projecte. Una declaració d'abast conté:

- **Inclou:** lliuraments, serveis, ubicacions, nombre d'usuaris i d'equips.
- **No inclou (exclusions):** el que el client podria suposar que hi és i no hi és (p. ex. «no inclou la migració del correu històric anterior al 2020»).
- **Supòsits:** condicions que es donen per bones (p. ex. «el client facilita accés a la sala tècnica»).
- **Restriccions:** pressupost, dates, normativa.

### Estructura de descomposició del treball (EDT)

L'**EDT** (en anglès, *WBS*) descompon el projecte en parts cada vegada més petites fins arribar a **paquets de treball** que es poden estimar, assignar i controlar. Es representa com un arbre o una llista numerada:

```text
1 Projecte de renovació de la infraestructura
  1.1 Gestió del projecte
  1.2 Xarxa
      1.2.1 Disseny de VLAN i adreçament
      1.2.2 Configuració de commutadors
  1.3 Servidors
      1.3.1 Instal·lació de l'hipervisor
      1.3.2 Migració de màquines virtuals
  1.4 Seguretat
  1.5 Formació i documentació
```

!!! tip "Regla del 100 %"
    L'EDT ha d'incloure el 100 % del treball del projecte, també la gestió, les proves, la formació i la documentació. Les tasques que no surten a l'EDT no s'estimen ni es paguen.

---

## 2.5 Preveu els recursos materials i personals necessaris per realitzar el projecte

### Recursos materials

| Tipus | Exemples | Com es dimensiona |
| :--- | :--- | :--- |
| **Maquinari** | Servidors, emmagatzematge, commutadors, tallafocs, SAI, racks | A partir dels requeriments: usuaris, càrrega, creixement previst, redundància |
| **Programari i llicències** | Sistemes operatius, hipervisors, còpies de seguretat, antivirus | Model de llicència: per nucli, per usuari, per dispositiu, subscripció |
| **Serveis externs** | Connectivitat, núvol, suport del fabricant | Capacitat contractada i SLA |
| **Eines i material** | Eines de cablejat, certificador, consumibles | Segons les tasques del pla |

### Dimensionament

Dimensionar és calcular **quanta capacitat cal**. Es parteix de la demanda actual, s'hi afegeix el **creixement previst** durant la vida útil (habitualment 3–5 anys) i un **marge** per a pics i redundància. Per exemple, per a un hipervisor cal sumar la memòria i els nuclis de totes les màquines virtuals, afegir la memòria del mateix hipervisor i preveure que, si un node falla, els altres puguin assumir-ne la càrrega (capacitat N+1).

### Recursos humans

- **Perfils** necessaris: cap de projecte, tècnic de sistemes, tècnic de xarxes, especialista de seguretat, formador.
- **Dedicació** de cada perfil, en hores, per a cada paquet de treball de l'EDT.
- **Competències** i certificacions requerides.
- **Recursos del client:** persones que han de participar (validació, proves d'usuari, accés a instal·lacions).

---

## 2.6 Realitza el pressupost econòmic corresponent

### Tipus de costos

| Tipus | Definició | Exemples |
| :--- | :--- | :--- |
| **Directes** | Atribuïbles directament al projecte | Maquinari, llicències, hores de tècnics |
| **Indirectes** | Generals de l'empresa, repartits entre projectes | Lloguer de l'oficina, administració, assegurances |
| **Fixos** | No varien amb el volum | Salaris de l'estructura, lloguers |
| **Variables** | Varien amb el volum | Llicències per usuari, desplaçaments |
| **D'inversió (CAPEX)** | Compra d'actius que duren anys | Servidors, equips de xarxa |
| **Operatius (OPEX)** | Despeses recurrents | Subscripcions, manteniment, electricitat, núvol |

### Estructura del pressupost

Segons la UNE 157001, el pressupost s'organitza en **partides** i **unitats d'obra**, amb amidaments i preus unitaris. En un projecte TIC es fa servir aquesta estructura:

1. **Maquinari** (quantitat × preu unitari).
2. **Programari i llicències**.
3. **Mà d'obra** (hores × tarifa per perfil).
4. **Altres** (desplaçaments, formació, gestió de residus).
5. **Despeses generals** i **benefici industrial** (percentatges sobre el total d'execució, si s'escau).
6. **Base imposable**, **IVA** (21 %) i **total**.

També cal separar la **inversió inicial** dels **costos recurrents anuals** i calcular el **cost total de propietat (TCO)** a 3 o 5 anys: inversió + manteniment + energia + llicències + personal. Dues solucions amb la mateixa inversió poden tenir costos totals molt diferents.

### Amortització

Els equips es deprecien amb el temps. L'**amortització lineal** reparteix el cost d'un actiu en parts iguals al llarg de la seva vida útil:

```text
Amortització anual = (Cost d'adquisició − Valor residual) / Vida útil en anys
```

Un servidor de 6.000 € amb una vida útil de 5 anys i sense valor residual s'amortitza a 1.200 € l'any.

!!! tip "Preus amb font"
    Cada preu del pressupost ha de tenir una font verificable (botiga, tarifa del fabricant, pressupost d'un proveïdor) i una data. Un pressupost sense fonts no es pot defensar.

---

## 2.7 Identifica les necessitats de finançament per posar en marxa el projecte

### Fonts de finançament

| Font | Tipus | Característiques |
| :--- | :--- | :--- |
| **Recursos propis** | Pròpia | Estalvis o beneficis reinvertits; no generen deute |
| **Ampliació de capital** | Pròpia | Entrada de socis; reparteix la propietat |
| **Préstec bancari** | Aliena | Es retorna amb interessos en un termini fix |
| **Pòlissa de crèdit** | Aliena | Disponible quan cal; per a necessitats puntuals de tresoreria |
| **Lísing** | Aliena | Lloguer amb opció de compra al final |
| **Rènting** | Aliena | Lloguer amb manteniment inclòs, sense opció de compra; habitual en equips informàtics |
| **Subvencions i préstecs públics** | Pública | Vegeu 1.8 |
| **Micromecenatge** (*crowdfunding*) | Diversa | Aportacions de moltes persones; poc habitual en infraestructura |

### Indicadors de rendibilitat

| Indicador | Què mesura | Criteri |
| :--- | :--- | :--- |
| **Retorn de la inversió (ROI)** | (Benefici − Inversió) / Inversió | Com més alt, millor |
| **Període de retorn (*payback*)** | Temps que es triga a recuperar la inversió | Com més curt, millor |
| **Valor actual net (VAN)** | Suma dels fluxos de caixa futurs actualitzats menys la inversió | El projecte és rendible si VAN > 0 |
| **Taxa interna de rendibilitat (TIR)** | Tipus d'interès que fa el VAN igual a zero | Rendible si TIR > cost del finançament |

En projectes d'infraestructura, el «benefici» sovint és un **cost evitat**: hores d'aturada que no es produeixen, incidents que no es pateixen, llicències que es deixen de pagar. Cal estimar-lo amb dades (p. ex. cost d'una hora d'aturada = persones afectades × cost horari + vendes perdudes).

### Punt d'equilibri

Si el projecte es planteja com un servei que es vendrà a diversos clients, el **punt d'equilibri** indica quantes unitats (clients, contractes) cal vendre per cobrir els costos fixos:

```text
Unitats d'equilibri = Costos fixos / (Preu unitari − Cost variable unitari)
```

---

## 2.8 Defineix i elabora la documentació necessària pel seu disseny

### Documents d'un projecte tècnic (UNE 157001)

| Document | Contingut |
| :--- | :--- |
| **Índex general** | Estructura de tot el projecte |
| **Memòria** | Antecedents, objecte, abast, requeriments, alternatives, solució adoptada i justificació |
| **Annexos** | Càlculs, dimensionaments, configuracions, documentació de fabricants |
| **Plànols** (diagrames) | Topologies física i lògica, esquemes de rack, flux de dades |
| **Plec de condicions** | Condicions tècniques, administratives i econòmiques que ha de complir l'execució |
| **Estat d'amidaments** | Quantitats de cada element |
| **Pressupost** | Valoració econòmica per partides |
| **Estudis amb entitat pròpia** | Estudi de seguretat i salut, de gestió de residus, de protecció de dades… |

### Documentació de disseny en projectes de sistemes

- **Diagrama de xarxa físic:** equips, connexions, ports, ubicacions.
- **Diagrama de xarxa lògic:** VLAN, subxarxes, encaminament, zones de seguretat.
- **Pla d'adreçament:** subxarxes, passarel·les, rangs DHCP, adreces fixes.
- **Arquitectura de serveis:** quin servei s'executa on i de què depèn.
- **Matriu de fluxos:** quines comunicacions es permeten entre zones (base del tallafocs).
- **Convencions:** noms d'equips, usuaris, grups i recursos.

Els diagrames fan servir **símbols estàndard**, una **llegenda**, un **títol**, una **versió** i una **data**, i no hi ha d'aparèixer cap credencial ni cap informació que no calgui fora de l'empresa.

---

## 2.9 Identifica els aspectes que cal controlar per garantir la qualitat del projecte

### Qualitat

La **qualitat** és el grau en què el resultat compleix els requeriments. La norma **ISO 9001** basa la gestió de la qualitat en el **cicle PDCA** de millora contínua:

| Fase | Acció |
| :--- | :--- |
| **Planificar** (*Plan*) | Definir objectius, requeriments i criteris d'acceptació |
| **Fer** (*Do*) | Executar el que s'ha planificat |
| **Verificar** (*Check*) | Mesurar i comparar amb el que s'esperava |
| **Actuar** (*Act*) | Corregir les desviacions i millorar |

### Aspectes que cal controlar en un projecte de sistemes

| Aspecte | Com es controla |
| :--- | :--- |
| **Compliment dels requeriments** | Pla de proves amb un cas de prova per a cada requeriment |
| **Configuració** | Comparació amb una línia de base o guia de referència (p. ex. CIS Benchmarks) |
| **Seguretat** | Anàlisi de vulnerabilitats, revisió de permisos, proves de restauració |
| **Rendiment** | Proves de càrrega i mesura de temps de resposta |
| **Documentació** | Revisió per una altra persona: completa, actualitzada, sense errors |
| **Terminis i costos** | Comparació del pla amb el real (RA4) |
| **Satisfacció del client** | Proves d'acceptació i enquestes (RA4) |

### Verificació i validació

- **Verificació:** comprova que el sistema es correspon amb el disseny («s'ha construït bé?»).
- **Validació:** comprova que el sistema resol la necessitat del client («s'ha construït el que calia?»).

Totes dues són necessàries. Un sistema perfectament configurat segons un disseny equivocat passa la verificació però no la validació.

---

## Glossari

| Terme | Definició |
| :--- | :--- |
| **Abast** | Conjunt del treball i dels lliuraments que inclou el projecte |
| **CAPEX / OPEX** | Despesa d'inversió / despesa operativa recurrent |
| **EDT (WBS)** | Estructura de descomposició del treball |
| **Matriu de decisió ponderada** | Taula que compara alternatives amb criteris i pesos |
| **PDCA** | Cicle de millora contínua: planificar, fer, verificar, actuar |
| **Rènting** | Lloguer d'equips amb manteniment inclòs i sense opció de compra |
| **SMART** | Objectiu específic, mesurable, assolible, rellevant i temporal |
| **TCO** | Cost total de propietat durant la vida útil |
| **VAN / TIR** | Valor actual net / taxa interna de rendibilitat |

## Autoavaluació

1. Escriu dos objectius específics SMART per a un projecte de còpies de seguretat d'una pime.
2. Fes una EDT de tres nivells per a la instal·lació d'una xarxa Wi-Fi a una escola. Comprova que compleix la regla del 100 %.
3. Construeix una matriu de decisió ponderada per triar entre tres hipervisors. Justifica els pesos abans de puntuar.
4. Un servidor costa 4.500 €, té una vida útil de 4 anys i un valor residual de 500 €. Quina és l'amortització anual?
5. Explica la diferència entre lísing i rènting. Quin recomanaries per als ordinadors d'una oficina i per què?
6. Posa un exemple d'un sistema que passa la verificació però no la validació.

## Relació amb el projecte

| Criteri | On es treballa |
| :--- | :--- |
| 2.1 | Memòria 2.1 |
| 2.2 | Memòria 2.2 · 2.7 (sostenibilitat) |
| 2.3 – 2.4 | Memòria 2.3 |
| 2.5 – 2.6 | Memòria 2.4 · Pressupost, apartats 1–2 |
| 2.7 | Memòria 2.5 · Pressupost, apartats 3–5 |
| 2.8 – 2.9 | Memòria 2.6 |
