# RA3. Planifica l'execució del projecte, determinant-ne el pla d'intervenció i la documentació associada

> **On s'aplica:** capítol 3 de la [memòria](../02-PLANTILLES-PROJECTE/01-memoria-tecnica.md) i plantilla del [pla d'execució, Gantt i PRL](../02-PLANTILLES-PROJECTE/03-pla-execucio-i-prl.md).

El RA2 defineix **què** es farà. El RA3 defineix **com, quan, amb qui i amb quins riscos** es farà la intervenció a les instal·lacions del client: l'ordre de les tasques, els recursos i la logística, els permisos, els procediments pas a pas, la prevenció de riscos laborals, el calendari, la valoració econòmica de l'execució i la documentació que l'acompanya.

---

## 3.1 Seqüencia les tasques, ordenant-les en funció de les necessitats d'implementació

### De l'EDT a la llista d'activitats

Cada paquet de treball de l'EDT (RA2) es divideix en **activitats** concretes, cadascuna amb un verb d'acció, una durada estimada i un responsable. A continuació, s'estableixen les **dependències**: quines activitats no poden començar fins que n'acabi una altra.

### Tipus de dependències

| Tipus | Significat | Exemple |
| :--- | :--- | :--- |
| **Fi–inici (FS)** | B comença quan acaba A (la més habitual) | Configurar les VLAN després d'instal·lar els commutadors |
| **Inici–inici (SS)** | B comença quan comença A | Documentar mentre es configura |
| **Fi–fi (FF)** | B acaba quan acaba A | Les proves acaben quan acaba la migració |
| **Inici–fi (SF)** | B acaba quan comença A (poc habitual) | El sistema antic s'atura quan arrenca el nou |

Les dependències poden tenir un **retard** (temps d'espera obligat, p. ex. esperar 48 hores la propagació d'un canvi de DNS) o un **avançament** (solapament).

### Criteris d'ordenació en projectes de sistemes

1. **Dependències tècniques:** la xarxa abans que els servidors; el directori abans que els serveis que l'utilitzen; les còpies de seguretat **abans** de qualsevol migració.
2. **Impacte sobre el negoci:** les tasques que interrompen el servei, en finestres de manteniment (nits, caps de setmana, períodes de poca activitat).
3. **Disponibilitat de recursos:** lliurament del maquinari, presència de persones del client.
4. **Reducció de risc:** primer un **pilot** amb pocs usuaris, després la resta.
5. **Reversibilitat:** mantenir el sistema antic disponible fins que el nou s'hagi validat.

### Mètode del camí crític (CPM)

El **camí crític** és la seqüència d'activitats dependents més llarga: determina la durada mínima del projecte. Les activitats del camí crític **no tenen marge** (folgança zero): si se n'endarrereix una, s'endarrereix tot el projecte.

Per calcular-lo:

1. **Passada endavant:** per a cada activitat, l'inici més d'hora (IMD) és el màxim dels finals més d'hora de les seves predecessores; el final més d'hora és IMD + durada.
2. **Passada enrere:** des del final, el final més tard (FMT) és el mínim dels inicis més tard de les successores; l'inici més tard és FMT − durada.
3. **Folgança** = inici més tard − inici més d'hora. Les activitats amb folgança 0 formen el camí crític.

| Activitat | Durada (dies) | Predecessores | IMD | FMD | IMT | FMT | Folgança |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| A Còpia completa | 1 | — | 0 | 1 | 0 | 1 | **0** |
| B Instal·lar hipervisor | 2 | A | 1 | 3 | 1 | 3 | **0** |
| C Preparar xarxa | 1 | A | 1 | 2 | 2 | 3 | 1 |
| D Migrar màquines virtuals | 2 | B, C | 3 | 5 | 3 | 5 | **0** |
| E Proves i validació | 1 | D | 5 | 6 | 5 | 6 | **0** |

Camí crític: **A → B → D → E** (6 dies). L'activitat C té un dia de marge.

### PERT: estimacions amb incertesa

Quan la durada és incerta, el mètode **PERT** fa servir tres estimacions: optimista (O), més probable (M) i pessimista (P):

```text
Durada esperada = (O + 4·M + P) / 6
```

Per a una migració amb O = 2, M = 3 i P = 7 dies, la durada esperada és (2 + 12 + 7) / 6 = 3,5 dies.

---

## 3.2 Determina els recursos i la logística necessària per a cada tasca

### Recursos per activitat

Per a cada activitat s'identifiquen:

- **Recursos humans:** perfil, nombre de persones i hores.
- **Recursos materials:** equips, eines, programari, mitjans d'instal·lació.
- **Recursos del client:** accés a sales, persones de contacte, credencials temporals, aturada del servei.

### Logística

| Aspecte | Què cal planificar |
| :--- | :--- |
| **Aprovisionament** | Comanda amb prou antelació (alguns equips tenen terminis de setmanes), recepció i comprovació del material |
| **Emmagatzematge** | On es guarda el material fins a la instal·lació, en condicions adequades |
| **Transport** | Com arriben els equips a les instal·lacions; manipulació segura de càrregues |
| **Accés a les instal·lacions** | Horaris, acreditacions, aparcament, ascensors de càrrega |
| **Espai i infraestructura** | Espai al rack, preses elèctriques, potència del SAI, refrigeració, punts de xarxa |
| **Residus** | Retirada dels embalatges i dels equips substituïts (gestor de RAEE) |
| **Esborrat segur** | Destrucció o esborrat certificat dels discos dels equips retirats |

---

## 3.3 Identifica les necessitats de permisos i autoritzacions per dur a terme les tasques

### Tipus de permisos i autoritzacions

| Tipus | Exemples | Qui l'atorga |
| :--- | :--- | :--- |
| **De negoci** | Aprovació del projecte i del pressupost; finestres de tall de servei | Direcció del client |
| **D'accés físic** | Accés a la sala tècnica o al CPD, acreditacions, claus | Responsable d'instal·lacions o seguretat |
| **D'accés lògic** | Comptes temporals d'administrador, VPN de suport | Responsable de sistemes del client |
| **De protecció de dades** | Contracte d'encàrrec del tractament si s'accedeix a dades personals | Responsable del tractament (el client) |
| **De fabricants i proveïdors** | Llicències, activacions, obertura de casos de suport | Fabricant o distribuïdor |
| **Administratius** | Llicències d'obres si cal modificar instal·lacions; permisos de comunitats de propietaris | Ajuntament, propietat |
| **De seguretat i auditoria** | Autorització escrita abans de fer escanejos de vulnerabilitats o proves d'intrusió | Direcció del client |

!!! warning "Proves de seguretat sense autorització"
    Escanejar sistemes o provar-ne la seguretat sense una autorització escrita i un abast definit pot constituir un delicte (accés il·lícit a sistemes, Codi penal). L'autorització ha d'indicar qui fa les proves, sobre quins sistemes, en quines dates i amb quines limitacions.

### Gestió de les credencials

Les credencials que el client proporciona per al projecte han de ser **nominals** (una per persona), **temporals**, amb els **privilegis mínims** necessaris, i s'han de **revocar** en acabar. Mai no s'envien per canals no segurs ni es deixen escrites a la documentació.

---

## 3.4 Determina els procediments d'actuació o execució de les tasques

### Procediments operatius estàndard (SOP)

Un **procediment operatiu** descriu pas a pas com es fa una tasca, de manera que qualsevol persona qualificada la pugui repetir amb el mateix resultat. Estructura recomanada:

1. **Identificació:** codi, títol, versió, autor, data.
2. **Objectiu i abast:** què s'aconsegueix i a quins sistemes s'aplica.
3. **Prerequisits:** permisos, còpia de seguretat feta, material, finestra autoritzada.
4. **Passos numerats:** una acció per pas, amb les ordres o les pantalles exactes.
5. **Verificació:** com es comprova que ha funcionat.
6. **Marxa enrere (*rollback*):** com es torna a l'estat anterior si alguna cosa falla.
7. **Registre:** què cal anotar en acabar (data, persona, resultat, incidències).

### Llista de comprovació (*checklist*)

Per a tasques crítiques i repetitives, una **llista de comprovació** redueix errors: es marca cada punt en fer-lo i es signa. És especialment útil abans d'un tall de servei («còpia verificada», «usuaris avisats», «persona de contacte localitzable», «pla de marxa enrere a mà»).

### Pla de posada en producció

Per al dia de la posada en producció (*go-live*) es prepara un **pla minut a minut** amb:

- Hora d'inici i de fi de la finestra.
- Seqüència de passos amb responsable i durada.
- **Punts de decisió (go/no-go):** moments en què es decideix continuar o tornar enrere segons criteris acordats prèviament.
- Comunicacions previstes (inici, final, incidències).
- Contactes d'escalat (fabricant, proveïdor, direcció del client).

---

## 3.5 Identifica riscos inherents a l'execució, definint el pla de prevenció de riscos i els mitjans i equips necessaris

Aquest criteri inclou dos tipus de riscos: els **riscos del projecte** (que alguna cosa surti malament) i els **riscos laborals** (que les persones que hi treballen pateixin un dany).

### Riscos del projecte

| Pas | Acció |
| :--- | :--- |
| **Identificar** | Llistar què pot sortir malament: retard de material, incompatibilitats, pèrdua de dades, absència de personal, canvis de requeriments |
| **Avaluar** | Puntuar **probabilitat** i **impacte** (p. ex. d'1 a 5); el **nivell de risc** és el producte |
| **Tractar** | Triar una estratègia: **evitar** (canviar el pla), **mitigar** (reduir probabilitat o impacte), **transferir** (assegurança, contracte) o **acceptar** (amb un pla de contingència) |
| **Seguir** | Revisar el registre de riscos a cada reunió de seguiment |

### Riscos laborals en les intervencions TIC

| Risc | Situacions | Mesures preventives | Equips de protecció |
| :--- | :--- | :--- | :--- |
| **Elèctric** | Connexió d'equips, SAI, quadres | Treballar sense tensió quan sigui possible; intervencions en quadres només per personal qualificat (RD 614/2001); comprovar la presa de terra | Eines aïllades, guants dielèctrics si cal |
| **Manipulació de càrregues** | Servidors, SAI, bateries, racks | Manipulació entre dues persones; carros; tècnica correcta (RD 487/1997) | Calçat de seguretat, guants |
| **Caigudes i cops** | Escales, falsos terres i falsos sostres, cables | Escales adequades, senyalització, ordre | Casc si es treballa sota càrregues |
| **Talls** | Racks, xapes, eines de cablejat | Eines en bon estat, protecció de vores | Guants anticorte |
| **Soroll i temperatura** | CPD amb molts ventiladors i passadissos freds o calents | Limitar el temps d'exposició, pauses | Protectors auditius |
| **Pantalles (PVD)** | Configuració i documentació | Pauses, ergonomia del lloc (RD 488/1997) | — |
| **Incendi i gasos d'extinció** | CPD amb extinció per gas | Conèixer el pla d'emergència del client i les sortides | — |
| **Fatiga** | Finestres de manteniment nocturnes | Torns, descansos, no treballar sol | — |

### Pla de prevenció de la intervenció

El pla recull: avaluació dels riscos de cada tasca, mesures preventives, equips de protecció individual (EPI) i col·lectiva, formació i informació necessàries, **coordinació d'activitats empresarials** amb el client (RD 171/2004: intercanvi d'informació sobre els riscos de les instal·lacions), procediment d'emergència i primers auxilis, i persona responsable de la prevenció.

---

## 3.6 Planifica l'assignació de recursos materials i humans i els temps d'execució

### Diagrama de Gantt

El **diagrama de Gantt** representa les activitats com a barres sobre un eix de temps, amb les dependències i les fites. És l'eina estàndard per comunicar el calendari. Ha de mostrar:

- Les activitats (agrupades segons l'EDT) i les seves durades.
- Les dependències entre activitats.
- Les **fites**: esdeveniments sense durada que marquen un punt de control (p. ex. «maquinari rebut», «acceptació del client»).
- El **camí crític** destacat.
- Els recursos assignats a cada activitat.

### Assignació i anivellament de recursos

Una vegada assignats els recursos, pot passar que una persona tingui més hores assignades de les que pot fer en un període (**sobreassignació**). L'**anivellament de recursos** ho resol desplaçant activitats que tenen folgança o repartint-les entre més persones. Si no hi ha folgança, cal afegir recursos o allargar el projecte.

### Matriu de responsabilitats (RACI)

Per a cada activitat o lliurament, la matriu **RACI** indica qui és:

| Lletra | Rol | Regla |
| :---: | :--- | :--- |
| **R** | Responsable: qui fa la feina | Almenys un per activitat |
| **A** | Aprovador (*accountable*): qui en respon i l'aprova | Exactament un per activitat |
| **C** | Consultat: qui aporta informació abans | Opcional |
| **I** | Informat: qui ha de saber el resultat | Opcional |

### Estimació del temps

Les durades s'estimen per **analogia** (projectes semblants), **paramètricament** (p. ex. 20 minuts per punt de xarxa × 120 punts) o amb **tres valors** (PERT). Cal afegir-hi una **reserva de contingència** proporcional al risc i distingir l'**esforç** (hores de treball) de la **durada** (temps de calendari).

---

## 3.7 Fa la valoració econòmica que dóna resposta a les condicions d'execució del projecte

### Del pressupost del disseny al pressupost d'execució

El pressupost del RA2 valora la solució. El del RA3 valora **la intervenció tal com s'ha planificat**: amb les hores reals del Gantt, les condicions d'execució (horaris nocturns o de cap de setmana, desplaçaments, guàrdies) i els recursos assignats.

| Concepte | Com es calcula |
| :--- | :--- |
| **Mà d'obra per activitat** | Hores del Gantt × tarifa del perfil |
| **Recàrrecs** | Hores fora d'horari × percentatge de recàrrec |
| **Desplaçaments i dietes** | Viatges × cost |
| **Lloguer d'eines o equips temporals** | Dies × preu |
| **Contingència** | Percentatge sobre el total, segons el nivell de risc |

### Línia de base de cost i flux de caixa

Repartint el cost de cada activitat al llarg del temps segons el Gantt s'obté la **línia de base de cost**: quant s'hauria d'haver gastat en cada moment. Es fa servir al RA4 per comparar el pla amb la realitat. També permet preveure els **pagaments** (quan s'han de pagar els proveïdors) i els **cobraments** (quan es factura al client: a la comanda, a cada fita, a l'acceptació).

### Certificacions i facturació per fites

En projectes llargs, és habitual facturar per **fites certificades**: el client signa que una fase s'ha completat i se'n factura la part corresponent. La planificació econòmica ha de definir les fites de facturació i el percentatge de cadascuna.

---

## 3.8 Defineix i elabora la documentació necessària per a l'execució del projecte

| Document | Funció |
| :--- | :--- |
| **Pla del projecte** (o pla d'execució) | Recull l'abast, el calendari, els recursos, els riscos i les comunicacions |
| **Diagrama de Gantt** i **matriu RACI** | Calendari i responsabilitats |
| **Registre de riscos** | Riscos identificats, valoració, tractament i responsable |
| **Pla de prevenció** de la intervenció | Riscos laborals i mesures |
| **Procediments operatius** i **llistes de comprovació** | Com es fa cada tasca crítica |
| **Pla de posada en producció** | Seqüència del dia del canvi i criteris de marxa enrere |
| **Pla de proves** | Casos de prova i criteris d'acceptació |
| **Pla de comunicació** | Qui rep quina informació, quan i per quin canal |
| **Autoritzacions** signades | Accés, tall de servei, proves de seguretat, encàrrec del tractament |
| **Fulls de treball** | Registre del que s'ha fet cada dia, per qui i amb quin resultat |

### Control de versions de la documentació

Cada document porta un **control de versions** (número, data, autor, canvis). Els documents es desen en un lloc únic i compartit, i es fa servir sempre la versió vigent. Un sistema de control de versions com Git permet saber qui ha canviat què i quan.

---

!!! info "Criteris afegits (*) a partir de l'antic RA5"
    El currículum del 2013 (MP14, DOGC 6426) tenia un **RA5 «Executa una part del projecte, aplicant els processos i tècniques pròpies de l'administració de sistemes informàtics en xarxa»**, que el currículum actual de 0379 ja no inclou. Com que els RA són tancats però es poden afegir criteris, el centre l'incorpora amb dos criteris marcats amb asterisc en aquest RA (3.9\* i 3.10\*) i un al RA4 (4.8\*). Vegeu la [correspondència](index.md#lantic-ra5-execucio-duna-part-del-projecte).

## 3.9\* Executa una part del pla d'intervenció, implantant el sistema informàtic, els serveis i les aplicacions necessàries i administrant i configurant la xarxa segons la planificació realitzada

### Per què s'executa una part

Un pla d'execució no es pot validar del tot sobre el paper. Executar-ne **una part representativa** en un entorn controlat (laboratori, pilot) permet comprovar que les estimacions de temps són realistes, que els procediments funcionen i que el disseny resol els requeriments, abans de comprometre's amb la intervenció completa.

### Quina part triar

| Criteri | Pregunta |
| :--- | :--- |
| **Representativitat** | Inclou els elements principals de l'arquitectura (xarxa, sistemes, serveis, seguretat)? |
| **Risc** | Prova les parts més incertes o noves per a l'equip? |
| **Verificabilitat** | Es pot demostrar que funciona amb proves objectives? |
| **Abast assumible** | Es pot fer amb els recursos i el temps disponibles? |

Una tria habitual en administració de sistemes és un **pilot vertical**: un segment de xarxa complet amb el seu adreçament i la seva segmentació, els servidors i serveis que hi donen servei, la seguretat bàsica i el monitoratge, per a un departament o un grup reduït d'usuaris.

### Entorns

| Entorn | Ús |
| :--- | :--- |
| **Desenvolupament o laboratori** | Provar configuracions i procediments sense afectar ningú |
| **Preproducció (proves)** | Còpia tan fidel com sigui possible de la producció, per validar abans del canvi |
| **Producció** | Sistema real que fan servir les persones usuàries |

Cada canvi passa per aquests entorns en ordre. Les diferències entre el laboratori i la producció (maquinari, volum de dades, nombre d'usuaris) s'han d'anotar, perquè limiten el que es pot concloure de les proves.

### Com s'executa

1. **Preparar** l'entorn: inventari, adreçament, accessos, còpia de seguretat de partida.
2. **Seguir els procediments** (SOP) del 3.4 tal com estan escrits. Si un pas no funciona, es corregeix el procediment (no només el sistema) i es registra el canvi.
3. **Implantar per capes**: primer la xarxa (connectivitat, segmentació, encaminament), després els sistemes (hipervisor, sistemes operatius, directori), després els serveis i les aplicacions.
4. **Registrar** al full de treball cada acció, amb data, persona, durada real i resultat. La durada real s'acaba comparant amb l'estimada (RA4).
5. **Desar la configuració** final de cada element en un lloc únic i versionat.

### Automatització i reproductibilitat

Una implantació que es pot repetir és més fiable. Les eines d'**infraestructura com a codi** (fitxers de configuració versionats, guions i eines d'automatització com Ansible) permeten reconstruir el sistema a partir de la documentació, reduir errors manuals i demostrar exactament què s'ha configurat. La configuració de xarxa dels dispositius (commutadors, encaminadors, tallafocs) també s'ha d'exportar i versionar.

---

## 3.10\* Elabora la documentació per a la implantació i configuració del sistema, la documentació de l'administrador i la guia d'usuari

Cada tipus de documentació té un **destinatari** diferent i, per tant, un contingut i un estil diferents.

| Document | Destinatari | Contingut | Estil |
| :--- | :--- | :--- | :--- |
| **Documentació d'implantació i configuració** | Tècnics que han de reproduir o revisar la instal·lació | Prerequisits, passos d'instal·lació, configuració final de cada element, decisions preses i desviacions respecte al disseny | Tècnic, exhaustiu, amb ordres i fitxers de configuració |
| **Manual de l'administrador** | Qui mantindrà el sistema | Arquitectura real (*as built*), inventari, credencials (on es guarden, no quines són), tasques periòdiques, còpies i restauració, monitoratge i alertes, resolució de problemes habituals, contactes de suport | Tècnic, orientat a tasques |
| **Guia d'usuari** | Persones que fan servir el sistema | Com accedir, com fer les tasques habituals, què fer si alguna cosa falla, a qui demanar ajuda | Senzill, sense tecnicismes, amb captures i passos numerats |

### Documentació *as built*

El disseny (RA2) descriu com havia de ser el sistema. La documentació **tal com s'ha construït** (*as built*) descriu com és realment, amb tots els canvis fets durant l'execució. És la que ha de rebre el client, perquè és la que farà servir per mantenir-lo.

### Bones pràctiques

- **Control de versions** a cada document (versió, data, autor, canvis).
- **Sense secrets:** les contrasenyes i claus no s'escriuen mai a la documentació; s'indica on es guarden (gestor de contrasenyes, caixa forta).
- **Captures** llegibles, retallades a la zona rellevant i sense dades personals.
- **Prova per una altra persona:** un company segueix la documentació d'implantació o la guia d'usuari sense ajuda; on s'encalla, cal millorar el document.
- **Accessibilitat** de la guia d'usuari: llenguatge clar, estructura amb títols, text alternatiu a les imatges.

---

## Glossari

| Terme | Definició |
| :--- | :--- |
| **Camí crític** | Seqüència d'activitats sense folgança que fixa la durada mínima del projecte |
| **Coordinació d'activitats empresarials** | Obligació de compartir informació de riscos quan diverses empreses treballen al mateix centre |
| **Fita** | Esdeveniment de durada zero que marca un punt de control |
| **Folgança** | Temps que una activitat es pot endarrerir sense endarrerir el projecte |
| **Go/no-go** | Punt de decisió per continuar o fer marxa enrere |
| **PERT** | Mètode d'estimació amb tres durades (optimista, probable, pessimista) |
| **RACI** | Matriu de responsabilitats (responsable, aprovador, consultat, informat) |
| ***As built*** | Documentació que descriu el sistema tal com s'ha construït realment |
| **Pilot** | Execució d'una part del projecte amb un abast reduït per validar-lo abans del desplegament complet |
| ***Rollback*** | Procediment per tornar a l'estat anterior a un canvi |
| **SOP** | Procediment operatiu estàndard |

## Autoavaluació

1. Calcula el camí crític d'un projecte amb aquestes activitats: A (2 dies), B (3, després d'A), C (1, després d'A), D (2, després de B i C), E (1, després de D). Quina folgança té C?
2. Calcula la durada esperada PERT d'una tasca amb O = 1, M = 2 i P = 9 hores.
3. Quines autoritzacions necessites abans de fer un escaneig de vulnerabilitats a la xarxa d'un client? Què hi ha de constar?
4. Escriu el procediment operatiu, amb verificació i marxa enrere, per actualitzar el firmware d'un commutador.
5. Identifica tres riscos laborals en la instal·lació d'un rack en un fals terra i proposa'n les mesures preventives.
6. En una matriu RACI, per què només hi pot haver una A per activitat?
7. Quina part d'un projecte de renovació de xarxa i servidors triaries per executar com a pilot? Justifica-ho amb els quatre criteris de 3.9\*.
8. Indica tres diferències entre el manual de l'administrador i la guia d'usuari d'un mateix servei d'accés remot.

## Relació amb el projecte

| Criteri | On es treballa |
| :--- | :--- |
| 3.1, 3.6 | Memòria 3.1 · Pla d'execució, apartat 1 |
| 3.2 – 3.3 | Memòria 3.2 · Pla d'execució, apartat 1 |
| 3.4, 3.8 | Memòria 3.3 · Pla d'execució, apartat 2 |
| 3.5 | Memòria 3.4 · Pla d'execució, apartat 3 (matriu de PRL) |
| 3.7 | Memòria 3.5 |
| 3.9\* | Memòria 3.6 · Annex A (evidències del laboratori) |
| 3.10\* | Annexos A, B i C · [Manuals d'administració i d'usuari](../02-PLANTILLES-PROJECTE/05-manual-admin-i-usuari.md) |
