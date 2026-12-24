# 📚 Teoria del Mòdul (Resultats d'Aprenentatge i Criteris Oficials)

Aquesta secció és la **teoria general** del mòdul 0379 · Projecte intermodular d'administració de sistemes informàtics en xarxa. Explica què és i com es gestiona un projecte tècnic, independentment del maquinari, del programari o de l'empresa concreta del vostre projecte.

## Com està organitzada

El currículum del mòdul no fixa continguts: diu que **«els determina el centre educatiu»**. Els únics textos oficials són els **4 resultats d'aprenentatge (RA)** i els seus **criteris d'avaluació (CA)**. Per això:

- Hi ha **una pàgina per RA**, amb l'enunciat literal del RA com a títol.
- Cada pàgina té **un apartat per criteri d'avaluació**, amb el text oficial del criteri com a títol i la mateixa numeració (1.1, 1.2…). Els criteris afegits pel centre porten un asterisc (3.9\*, 3.10\* i 4.8\*).
- Dins de cada apartat s'hi explica la teoria que cal per complir el criteri: conceptes, mètodes, normativa, exemples i errors habituals.
- Cada pàgina té un **aprofundiment** amb casos calculats i acaba amb un **glossari**, una **autoavaluació amb respostes** i la relació amb les **plantilles** del projecte.

!!! note "Errates del text oficial"
    S'han corregit dues errates evidents del currículum publicat: al criteri 1.1, «les empreses **del** sector» (el text oficial diu «dels sector»), i al criteri 1.7, «prevenció de **riscos**» (el text oficial diu «prevenció de discos»).

## L'antic RA5: execució d'una part del projecte

El currículum anterior (MP14, DOGC núm. 6426 del 26/7/2013, 99 h) tenia un cinquè RA que el currículum actual de 0379 (198 h) ja no té:

> **5. Executa una part del projecte, aplicant els processos i tècniques pròpies de l'administració de sistemes informàtics en xarxa.**

Els RA del currículum no es poden ampliar, però sí que es poden afegir criteris d'avaluació (marcats amb asterisc). Com que executar i documentar una part del projecte al laboratori és essencial en un cicle tècnic, el centre l'incorpora així:

| Antic criteri (2013) | Criteri afegit (*) | On es treballa |
| :--- | :--- | :--- |
| 5.1 Implanta el sistema informàtic, els serveis i les aplicacions necessàries | **3.9\*** Executa una part del pla d'intervenció… | [RA3](ra3-planificacio-execucio.md#39-executa-una-part-del-pla-dintervencio-implantant-el-sistema-informatic-els-serveis-i-les-aplicacions-necessaries-i-administrant-i-configurant-la-xarxa-segons-la-planificacio-realitzada) · Memòria 3.6 · Annex A |
| 5.2 Administra i configura la xarxa, en funció de la planificació realitzada en el projecte | **3.9\*** | Ídem |
| 5.3 Configura el sistema informàtic segons els criteris de seguretat, fiabilitat i rendiment necessaris i estableix mecanismes de monitoratge | **4.8\*** Configura el sistema implantat… | [RA4](ra4-seguiment-control.md#48-configura-el-sistema-implantat-segons-criteris-de-seguretat-fiabilitat-i-rendiment-nestableix-mecanismes-de-monitoratge-i-en-verifica-el-funcionament) · Memòria 4.7 |
| 5.4 Verifica el funcionament del sistema implantat o l'aplicació desenvolupada | **4.8\*** | Ídem |
| 5.5 Elabora la documentació de l'administrador | **3.10\*** Elabora la documentació per a la implantació i configuració… | [RA3](ra3-planificacio-execucio.md#310-elabora-la-documentacio-per-a-la-implantacio-i-configuracio-del-sistema-la-documentacio-de-ladministrador-i-la-guia-dusuari) · Annex B |
| 5.6 Elabora la guia d'usuari | **3.10\*** | Annex C |
| 5.7 Elabora la documentació per a la implantació i configuració del sistema o l'aplicació | **3.10\*** | Annex A |

A la qualificació, aquests criteris s'avaluen amb l'instrument **EV** (evidències tècniques del laboratori i annexos), que compta al RA3 i al RA4. Vegeu [Avaluació i qualificació](../03-AVALUACIO-I-RUBRIQUES/qualificacio.md).

## Les quatre pàgines

| RA | Enunciat oficial | Pàgina | Plantilles relacionades |
| :---: | :--- | :--- | :--- |
| **RA1** | Identifica necessitats del sector productiu, relacionant-les amb projectes tipus que puguin satisfer-les. | [Teoria del RA1](ra1-necessitats-sector.md) | Avantprojecte, estudi de mercat, memòria cap. 1 |
| **RA2** | Dissenya projectes relacionats amb les competències expressades en el títol, desenvolupant-ne explícitament les fases que el componen. | [Teoria del RA2](ra2-disseny-projecte.md) | Pressupost i finançament, memòria cap. 2 |
| **RA3** | Planifica l'execució del projecte, determinant-ne el pla d'intervenció i la documentació associada. | [Teoria del RA3](ra3-planificacio-execucio.md) (inclou 3.9\* i 3.10\*) | Pla d'execució, Gantt i PRL, memòria cap. 3, annexos A–C |
| **RA4** | Defineix els procediments per al seguiment i control en l'execució del projecte, justificant la selecció de variables i instruments emprats. | [Teoria del RA4](ra4-seguiment-control.md) (inclou 4.8\*) | Pla de qualitat i SLA, memòria cap. 4 |

## Teoria i pràctica

- La **teoria** (aquesta secció) és la referència per entendre què es demana i per preparar la defensa: el tribunal pot preguntar per qualsevol concepte d'aquestes pàgines.
- Les **plantilles** són on s'aplica: cada apartat de teoria indica quina plantilla o quin apartat de la memòria el posa en pràctica.
- Els exemples fan servir una empresa genèrica i adreces i noms reservats per a documentació (`example.com`, `192.0.2.0/24`), de manera que serveixen per a qualsevol projecte.

## Marcs de referència que es fan servir

| Marc | Per a què serveix al mòdul |
| :--- | :--- |
| **UNE 157001** (criteris generals per a l'elaboració formal dels documents que constitueixen un projecte tècnic) | Estructura de la memòria, plec de condicions, pressupost i annexos |
| **ISO 21500 i 21502** i **PMBOK** (Project Management Institute) | Fases, abast, planificació, costos, riscos i seguiment |
| **ITIL 4** | Gestió d'incidents, de canvis i de nivells de servei |
| **ISO 9001** | Qualitat, indicadors i millora contínua |
| **Llei 31/1995** de prevenció de riscos laborals i normes que la despleguen | Pla de prevenció de les intervencions |
| **RGPD** i **LOPDGDD** | Tractament de dades personals durant el projecte |
