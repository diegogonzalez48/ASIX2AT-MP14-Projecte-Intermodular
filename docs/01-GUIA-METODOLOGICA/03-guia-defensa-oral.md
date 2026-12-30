# 🎤 Guia per a l'Exposició i Defensa Oral

La defensa oral té una durada màxima de **15 minuts d'exposició** seguits de **5 minuts de torn de preguntes** per part del professorat. Es fa a les **setmanes 32–33** i és obligatòria per superar el mòdul.

!!! info "Defensa en equip"
    En equips de 2–3 persones, l'exposició pot arribar a **20 minuts**. Cada membre presenta una part, però **tothom ha de poder respondre sobre qualsevol part del projecte**: el tribunal adreça les preguntes a persones concretes i la nota de la defensa és individual.

## Estructura recomanada de la presentació (10–14 diapositives)

[![Repartiment dels 15 minuts d'exposició i dels 5 de preguntes](../assets/images/defensa-temps.svg){ width="800" loading=lazy }](../assets/images/defensa-temps.svg)
1. **Portada i *abstract* (1 min):** Títol del projecte, autoria, cicle (ASIX · Perfil Ciberseguretat) i centre. Presenta l'*abstract* en anglès en una diapositiva (30 s, `CA 2.10 (*)`).
2. **Context i necessitat detectada · `RA1` (2 min):** Qui és l'empresa client, quins problemes tècnics/seguretat té i quin és l'objectiu del projecte.
3. **Arquitectura de la solució · `RA2` (4 min):** Diagrama general de xarxa i sistemes (VLANs, tallafocs, servidors, serveis, monitoratge). Justificació de les decisions clau.
4. **Viabilitat econòmica, ambiental i pressupost · `RA2` (2 min):** Resum de costos (maquinari, llicències, hores d'enginyeria), consum estimat i retorn/benefici per a l'empresa.
5. **Planificació i Prevenció de Riscos · `RA3` (2 min):** Fases d'implantació (Gantt resumit) i mesures de seguretat laboral aplicades.
6. **Qualitat, SLA i Continuïtat · `RA4` (2 min):** Indicadors de qualitat (disponibilitat, RPO/RTO), gestió d'incidències i còpies de seguretat.
7. **Demostració / Evidències del laboratori (1 min 30 s):** Captures clau o demostració en directe dels serveis desplegats i auditats.
8. **Conclusions i línies futures (30 s):** Grau d'assoliment dels objectius i possibles ampliacions (alta disponibilitat, cloud híbrid, etc.).

!!! tip "Preparar la demostració i les diapositives"
    Material opcional del curs [Demos segures](https://diegogonzalez48.github.io/Demos-Segures/):

    - [Guió de 90 segons](https://diegogonzalez48.github.io/Demos-Segures/l0-que/): abans, després i una prova que ha de fallar.
    - [Pantalla neta](https://diegogonzalez48.github.io/Demos-Segures/l1-pantalla/): que no s'escapi cap contrasenya.
    - [Plantilla de diapositives](https://diegogonzalez48.github.io/Demos-Segures/l6-diapositives/) i [vídeo de respatller](https://diegogonzalez48.github.io/Demos-Segures/l7-defensa/), per si falla el directe. El vídeo no substitueix la defensa.

## Consells clau per a la nota màxima
- **No llegeixis les diapositives:** Utilitza diagrames visuals, esquemes i xifres clau; el discurs l'aportes tu.
- **Domina el "per què":** Les preguntes del tribunal aniran dirigides a comprovar per què has triat una tecnologia o configuració i com resoldries una caiguda o incident de seguretat.
- **Controla el temps:** Assaja l'exposició amb cronòmetre per ajustar-te als 15 minuts.
