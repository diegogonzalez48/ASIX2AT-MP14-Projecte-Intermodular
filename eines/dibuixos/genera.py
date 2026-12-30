"""Genera els dibuixos de MP14 (0379).

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix que el de MP07 i MP08.
Les xifres surten de les pàgines: si canvies una taula, canvia-la també aquí.
"""
import pathlib
from estil import *

VERD, VERD_C, GROC_C = "#2e7d32", "#e3f3e4", "#fff3cd"


def nota(d, y, *linies):
    d.caixa(28, y, 744, 18 + 22 * len(linies), GRIS_C, VORA, 8)
    for i, l in enumerate(linies):
        d.text(44, y + 24 + i * 22, l, 14, anc="start")


def bloc(d, x, y, w, h, titol, linies=(), color=TEAL, fons=TEAL_C, mida=15):
    """Caixa amb un títol i línies centrades."""
    d.caixa(x, y, w, h, fons, color, 9, 1.6)
    n = len(linies)
    y0 = y + h / 2 + 5 - n * 9.5
    d.text(x + w / 2, y0, titol, mida, color, pes=700)
    for i, l in enumerate(linies):
        d.text(x + w / 2, y0 + 20 + i * 18, l, 13, TINTA)


def abp():
    d = Dibuix("abp-mapa", 440, "El projecte ho lliga tot",
        "0370 i 0374 són la base, 0375 hi posa els serveis, C037 els defensa i C038 els posa a prova. Tot arriba al 0379, "
        "que ho converteix en un projecte: necessitat, disseny, pla i control.")
    capes = ((62, "C038 · Atac i forense", "auditoria i proves", VERMELL, VERMELL_C),
             (134, "C037 · Defensa", "bastionat i monitoratge de seguretat", LILA, LILA_C),
             (206, "0375 · Serveis", "DNS, DHCP, web, correu", BLAU, BLAU_C),
             (278, "0374 · Sistemes", "Proxmox, directori, automatització", TARONJA, TARONJA_C),
             (350, "0370 · Xarxa", "adreces, VLAN, encaminament, perímetre", TEAL, TEAL_C))
    for y, t, s, c, f in capes:
        bloc(d, 28, y, 380, 60, t, (s,), c, f)
        d.linia([(408, y + 30), (506, y + 30)], c, 2.5, fletxa=True)
    d.caixa(512, 62, 260, 348, GRIS_C, TINTA, 12, 2)
    d.text(642, 94, "0379 · Projecte", 18, TINTA, pes=700)
    for i, (a, b) in enumerate((("RA1", "Què necessita el client?"), ("RA2", "Què li proposem i què val?"),
                                ("RA3", "Com ho farem, i quan?"), ("RA4", "Com sabrem que va bé?"))):
        y = 124 + i * 70
        d.caixa(528, y, 228, 56, FONS, VORA, 8); d.text(642, y + 23, a, 14, TEAL, pes=700); d.text(642, y + 43, b, 14)
    return d


def fites():
    d = Dibuix("fites-curs", 344, "El curs, en 33 setmanes",
        "Fita 1, setmanes 1 a 5, lliurament E1. Fita 2, setmanes 6 a 12, lliurament E2. Fita 3, setmanes 13 a 23, lliuraments "
        "E3 i E4. Fita 4, setmanes 24 a 33: memòria i evidències a la setmana 31 i defensa a les setmanes 32 i 33.")
    P = 744 / 33
    X = lambda s: 28 + (s - 1) * P            # inici de la setmana s
    for n, a, b in (("1r trimestre", 1, 12), ("2n trimestre", 13, 23), ("3r trimestre", 24, 33)):
        d.caixa(X(a) + 1, 60, (b - a + 1) * P - 2, 28, GRIS_C, VORA, 5); d.text((X(a) + X(b + 1)) / 2, 79, n, 14, SUAU, pes=600)
    for a, b, t, l, h, c, f in ((1, 5, "Fita 1", "RA1", "30 h", TEAL, TEAL_C), (6, 12, "Fita 2", "RA2", "42 h", BLAU, BLAU_C),
                                (13, 23, "Fita 3", "RA3 i RA4", "66 h", TARONJA, TARONJA_C), (24, 33, "Fita 4", "validar i defensar", "60 h", LILA, LILA_C)):
        w = (b - a + 1) * P
        d.caixa(X(a) + 1, 98, w - 2, 76, f, c, 7); cx = X(a) + w / 2
        d.text(cx, 121, t, 16, c, pes=700); d.text(cx, 142, l, 14); d.text(cx, 162, h, 13, SUAU)
    for s in (1, 5, 12, 23, 31, 33):
        d.text(X(s) + P / 2, 194, str(s), 13, SUAU, pes=600)
    for s, dx, t, a, c in ((5, 0, "E1", "Avantprojecte", TEAL), (12, 0, "E2", "Disseny i pressupost", BLAU),
                           (23, 0, "E3 + E4", "Pla d'execució i qualitat", TARONJA), (31, -46, "EV", "Memòria", LILA), (32.5, 4, "DO", "Defensa", VERMELL)):
        x = X(s) + P / 2
        d.linia([(x, 202), (x, 218), (x + dx, 230)], c, 2)
        d.etiqueta(x + dx, 243, t, c, FONS, 14, pes=700, w=74 if "+" in t else 46); d.text(x + dx, 272, a, 13)
    nota(d, 288, "Cada lliurament tanca una fita. Un capítol amb menys d'un 5 es torna a lliurar corregit a la fita següent.")
    return d


def necessitat():
    d = Dibuix("necessitat-prova", 336, "De la queixa a la prova",
        "Una queixa es converteix en necessitat, després en requeriment mesurable, després en una part del projecte i, al final, "
        "en una prova. Fins al requeriment no s'anomena cap tecnologia.")
    passos = (("Queixa", ("«Fem còpies,", "crec»"), VERMELL, VERMELL_C), ("Necessitat", ("Recuperar la", "feina d'ahir en", "menys de 4 h"), TARONJA, TARONJA_C),
              ("Requeriment", ("RPO ≤ 24 h", "RTO ≤ 4 h"), TARONJA, TARONJA_C), ("Solució", ("Còpies 3-2-1", "i restauració", "cada trimestre"), TEAL, TEAL_C),
              ("Prova", ("Restauració", "cronometrada", "i signada"), BLAU, BLAU_C))
    for i, (t, l, c, f) in enumerate(passos):
        x = 28 + i * 153
        bloc(d, x, 104, 132, 104, t, l, c, f)
        if i < 4:
            d.linia([(x + 134, 156), (x + 151, 156)], TINTA, 2.5, fletxa=True)
    for a, b, t, c in ((28, 466, "Encara no s'anomena cap producte", TARONJA), (487, 772, "Ara sí: tecnologia i evidència", TEAL)):
        d.linia([(a, 96), (a, 86), (b, 86), (b, 96)], c, 2); d.text((a + b) / 2, 76, t, 14, c, pes=600)
    d.linia([(706, 214), (706, 236), (247, 236), (247, 214)], BLAU, 2, "6 4", fletxa=True)
    d.text(476, 256, "la prova ha de respondre a la necessitat, no a la solució", 14, BLAU)
    nota(d, 276, "Si una necessitat no té solució, falta alguna cosa. Si una solució no té necessitat, sobra.")
    return d


def edt():
    d = Dibuix("edt-arbre", 398, "L'EDT: partir el projecte fins que es pugui estimar",
        "El projecte es divideix en gestió, xarxa, servidors, seguretat i formació i documentació. Xarxa i servidors es divideixen "
        "en paquets de treball.")
    bloc(d, 235, 62, 330, 46, "1 · Renovació de la infraestructura", (), TINTA, GRIS_C)
    n2 = (("1.1", "Gestió"), ("1.2", "Xarxa"), ("1.3", "Servidors"), ("1.4", "Seguretat"), ("1.5", "Formació i doc."))
    d.linia([(400, 108), (400, 128)], TINTA, 2); d.linia([(94, 128), (706, 128)], TINTA, 2)
    for i, (n, t) in enumerate(n2):
        x = 28 + i * 153
        d.linia([(x + 66, 128), (x + 66, 146)], TINTA, 2)
        c, f = ((TEAL, TEAL_C) if i in (1, 2) else (SUAU, GRIS_C))
        bloc(d, x, 146, 132, 54, n, (t,), c, f)
    for x, fills in ((181, (("1.2.1", "VLAN i adreces"), ("1.2.2", "Commutadors"))), (334, (("1.3.1", "Hipervisor"), ("1.3.2", "Migrar les VM")))):
        for j, (n, t) in enumerate(fills):
            y = 218 + j * 58
            d.linia([(x + 8, 200), (x + 8, y + 24), (x + 18, y + 24)], TEAL, 2)
            d.caixa(x + 18, y, 118, 48, FONS, TEAL, 6); d.text(x + 77, y + 19, n, 13, TEAL, pes=700); d.text(x + 77, y + 37, t, 13)
    d.text(492, 246, "Paquet de treball: es pot assignar a una", 14, TEAL, "start", 600)
    d.text(492, 266, "persona, estimar en hores i donar per", 14, TEAL, "start", 600); d.text(492, 286, "acabat sense discutir.", 14, TEAL, "start", 600)
    nota(d, 338, "Regla del 100 %: el que no surt a l'arbre no s'estima ni es paga. Se solen oblidar la gestió i la documentació.")
    return d


def cami():
    d = Dibuix("cami-critic", 384, "El camí crític: què no es pot endarrerir",
        "Activitats A, B, D i E amb folgança zero formen el camí crític, de 6 dies. L'activitat C té un dia de folgança.")
    def node(x, y, nom, t, imd, dur, fmd, imt, fol, fmt):
        crit = fol == 0; c, f = (VERMELL, VERMELL_C) if crit else (TEAL, TEAL_C)
        d.caixa(x, y, 144, 96, f, c, 8, 2.4 if crit else 1.6)
        d._(f'<path d="M{x} {y+26}h144M{x} {y+70}h144M{x+48} {y}v26M{x+96} {y}v26M{x+48} {y+70}v26M{x+96} {y+70}v26" stroke="{c}" stroke-width="1.2" fill="none"/>')
        for k, v in enumerate((imd, dur, fmd)): d.text(x + 24 + k * 48, y + 19, str(v), 15, c if k == 1 else TINTA, pes=700)
        for k, v in enumerate((imt, fol, fmt)): d.text(x + 24 + k * 48, y + 89, str(v), 15, c if k == 1 else TINTA, pes=700)
        d.text(x + 72, y + 45, nom, 15, c, pes=700); d.text(x + 72, y + 62, t, 13)
    d.linia([(172, 156), (222, 116)], VERMELL, 3.2, fletxa=True); d.linia([(172, 172), (222, 226)], TEAL, 2.2, fletxa=True)
    d.linia([(372, 116), (422, 156)], VERMELL, 3.2, fletxa=True); d.linia([(372, 226), (422, 172)], TEAL, 2.2, fletxa=True)
    d.linia([(572, 164), (622, 164)], VERMELL, 3.2, fletxa=True)
    node(28, 116, "A", "Còpia completa", 0, 1, 1, 0, 0, 1); node(228, 62, "B", "Hipervisor", 1, 2, 3, 1, 0, 3)
    node(228, 184, "C", "Preparar xarxa", 1, 1, 2, 2, 1, 3); node(428, 116, "D", "Migrar les VM", 3, 2, 5, 3, 0, 5); node(628, 116, "E", "Proves", 5, 1, 6, 5, 0, 6)
    d.text(28, 244, "Com es llegeix cada caixa", 14, SUAU, "start", 700)
    d.text(28, 264, "Dalt: inici · durada · final", 13, SUAU, "start")
    d.text(28, 282, "(el més d'hora)", 13, SUAU, "start")
    d.text(400, 244, "Baix: inici · folgança · final (el més tard)", 13, SUAU, "start")
    d.text(400, 264, "En vermell, el camí crític: A → B → D → E", 14, VERMELL, "start", 700)
    nota(d, 302, "Dura 6 dies. Si B triga un dia més, tot el projecte acaba un dia més tard.", "Si C triga un dia més, el final no es mou. Si en triga dos, el projecte s'allarga un dia.")
    return d


def gantt():
    d = Dibuix("gantt-exemple", 336, "Un diagrama de Gantt petit",
        "T01 Rack i cablatge, de l'11 al 13 de gener; T02 Proxmox VE, 14 i 15 de gener; T03 Migració de dades, 18 i 19 de gener. "
        "El 16 i el 17 són cap de setmana. Les tres tasques van en cadena i, per tant, totes són crítiques.")
    X = lambda dia: 208 + (dia - 11) * 62
    for i, n in enumerate(("dl.", "dt.", "dc.", "dj.", "dv.", "ds.", "dg.", "dl.", "dt.")):
        x = X(11 + i)
        d.caixa(x, 60, 62, 186, GRIS_C if n in ("ds.", "dg.") else FONS, VORA, 0, 1)
        d.text(x + 31, 78, n, 13, SUAU); d.text(x + 31, 95, f"{11 + i}/01", 13, pes=600)
    for i, (t, n, a, b, h) in enumerate((("T01", "Rack i cablatge", 11, 14, "3 dies"), ("T02", "Proxmox VE", 14, 16, "2 dies"), ("T03", "Migració de dades", 18, 20, "2 dies"))):
        y = 108 + i * 46
        d.text(28, y + 21, t, 14, VERMELL, "start", 700); d.text(64, y + 21, n, 14, anc="start")
        d.caixa(X(a) + 2, y, X(b) - X(a) - 4, 32, VERMELL_C, VERMELL, 5, 2); d.text((X(a) + X(b)) / 2, y + 21, h, 14, VERMELL, pes=700)
    d.linia([(X(14) + 12, 140), (X(14) + 12, 153)], TINTA, 2, fletxa=True)
    d.linia([(X(16) - 3, 170), (X(18) + 14, 170), (X(18) + 14, 199)], TINTA, 2, fletxa=True)
    nota(d, 260, "Van una darrere l'altra: totes tres són crítiques. El cap de setmana no es treballa, i la tasca T03", "comença dilluns. Una tasca en paral·lel, com la documentació, sí que tindria marge.")
    return d


def riscos():
    d = Dibuix("matriu-riscos", 436, "Quins riscos mirem primer?",
        "Matriu de probabilitat i impacte d'1 a 5. Material tard: 16, vermell. Còpia que no es restaura: 10, groc. Baixa d'una "
        "persona: 6, i sistema lent: 6, tots dos verds.")
    x0, y0, w, h = 92, 62, 62, 54
    for p in range(1, 6):
        d.text(80, y0 + (5 - p) * h + 32, str(p), 14, SUAU, "end", 600)
        for i in range(1, 6):
            v = p * i; f, c = ((VERMELL_C, VERMELL) if v >= 15 else (GROC_C, TARONJA) if v >= 8 else (VERD_C, VERD))
            d.caixa(x0 + (i - 1) * w, y0 + (5 - p) * h, w - 3, h - 3, f, VORA, 4, 1); d.text(x0 + (i - 1) * w + 9, y0 + (5 - p) * h + 17, str(v), 12, c, "start")
    for i in range(1, 6): d.text(x0 + (i - 1) * w + 30, y0 + 5 * h + 16, str(i), 14, SUAU, pes=600)
    d._(f'<text x="44" y="{y0 + 135}" font-size="14" font-weight="600" fill="{SUAU}" text-anchor="middle" transform="rotate(-90 44 {y0 + 135})">Probabilitat</text>')
    d.text(x0 + 154, y0 + 5 * h + 38, "Impacte", 14, SUAU, pes=600)
    for k, (p, i, t, r, c) in enumerate(((4, 4, "El material arriba tard", "Reduir: demanar-lo el primer dia", VERMELL), (2, 5, "La còpia no es restaura", "Evitar: provar-la abans del tall", TARONJA),
                                         (2, 3, "Baixa d'algú de l'equip", "Reduir: documentar i treballar en parella", VERD), (3, 2, "El sistema va lent", "Acceptar i mesurar", VERD))):
        d.numero(x0 + (i - 1) * w + 36, y0 + (5 - p) * h + 31, k + 1, c)
        y = 90 + k * 68
        d.numero(438, y, k + 1, c); d.text(462, y - 1, f"{t} · {p * i}", 15, c, "start", 700); d.text(462, y + 19, r, 14, anc="start")
    nota(d, 388, "Verd, fins a 6: seguir-lo. Groc, de 8 a 12: tenir un pla. Vermell, 15 o més: actuar abans de començar.")
    return d


def tall():
    d = Dibuix("pla-tall", 366, "El tall de divendres, i l'hora de no tornar enrere",
        "17:30 còpia final i restauració de prova; 18:30 bloqueig; 18:45 última sincronització; 20:00 noms i permisos; 21:00 decisió; "
        "21:30 còpies al servidor nou. Tornar enrere costa dues hores i a les 23:00 tothom ha de poder treballar.")
    X = lambda h: 60 + (h - 17.5) * 122
    d.linia([(X(17.5), 180), (X(21), 180)], TEAL, 7); d.linia([(X(21), 180), (X(23), 180)], VORA, 7)
    for h, t, a, b, dalt in ((17.5, "17:30", "Còpia final", "i restaurar-la", True), (18.5, "18:30", "Bloquejar", "l'escriptura", False), (18.75, "18:45", "Última", "sincronització", True),
                             (20, "20:00", "Canviar noms", "i permisos", False), (21.5, "21:30", "Còpies al", "servidor nou", False)):
        x = X(h); d._(f'<circle cx="{x}" cy="180" r="8" fill="{FONS}" stroke="{TEAL}" stroke-width="3.5"/>')
        if dalt: d.linia([(x, 170), (x, 148)], TEAL, 1.6); ys = (102, 121, 139)
        else: d.linia([(x, 190), (x, 206)], TEAL, 1.6); ys = (222, 241, 259)
        an, xx = ("start", x - 32) if h == 17.5 else ("middle", x)
        d.text(xx, ys[0], t, 15, TEAL, an, 700); d.text(xx, ys[1], a, 14, anc=an); d.text(xx, ys[2], b, 14, anc=an)
    x = X(21)
    d._(f'<path d="M{x} 156L{x+24} 180L{x} 204L{x-24} 180z" fill="{VERMELL}"/>'); d.text(x, 187, "?", 20, "#ffffff", pes=700)
    d.text(x, 104, "21:00", 17, VERMELL, pes=700); d.text(x, 124, "Seguir o", 14, VERMELL, pes=600); d.text(x, 142, "tornar enrere?", 14, VERMELL, pes=600)
    d._(f'<circle cx="{X(23)}" cy="180" r="8" fill="{TINTA}"/>'); d.text(X(23), 140, "23:00", 15, pes=700); d.text(X(23), 160, "A punt", 14)
    d.linia([(x + 30, 80), (X(23), 80)], VERMELL, 2.2, doble=True); d.text((x + 30 + X(23)) / 2, 70, "tornar enrere: 2 h", 14, VERMELL, pes=600)
    nota(d, 284, "L'hora límit es calcula cap enrere: 23:00 menys 2 h = 21:00. S'escriu abans de començar, perquè a mig tall", "tothom vol «provar una cosa més». I si la restauració de les 17:30 falla, no es comença.")
    return d


def valor():
    d = Dibuix("valor-guanyat", 466, "Valor guanyat: dues preguntes amb tres línies",
        "A la data de control el pla preveia 10.000 euros de feina, se n'ha fet per valor de 8.000 i se n'han gastat 9.000. "
        "El projecte va endarrerit i per sobre del pressupost.")
    x0, y0, xc = 84, 380, 380
    Y = lambda v: y0 - v * 0.0178
    for v in (0, 4000, 8000, 12000, 16000):
        d.linia([(x0, Y(v)), (560, Y(v))], VORA, 1); d.text(x0 - 8, Y(v) + 5, f"{v:,}".replace(",", "."), 13, SUAU, "end")
    d.text(28, 68, "Euros", 13, SUAU, "start")
    s = lambda t: 3 * t * t - 2 * t ** 3
    corba = lambda fi, k=1: [(round(x0 + t / 20 * (xc - x0), 1), round(Y(fi * (s(t / 40) * 2) * (1 + (k - 1) * (1 - t / 20))), 1)) for t in range(21)]
    fut = [(round(xc + t * 9, 1), round(Y(20000 * s(.5 + t * .0152)), 1)) for t in range(21)]
    d.linia(corba(10000), BLAU, 3.5); d.linia(fut, BLAU, 2.5, "7 5")
    d.linia(corba(9000), VERMELL, 3.5); d.linia(corba(8000, .8), VERD, 3.5)
    d.linia([(xc, 78), (xc, y0)], TINTA, 1.6, "4 4"); d.text(xc, 70, "avui", 14, pes=700); d.text(xc, 402, "temps", 13, SUAU)
    for v, c in ((10000, BLAU), (9000, VERMELL), (8000, VERD)): d._(f'<circle cx="{xc}" cy="{Y(v)}" r="6" fill="{c}"/>')
    for y, t, a, b, c in ((120, "PV · 10.000 €", "la feina que", "tocava haver fet", BLAU), (212, "AC · 9.000 €", "el que s'ha", "gastat", VERMELL), (304, "EV · 8.000 €", "la feina feta", "de veritat", VERD)):
        d.caixa(584, y - 26, 188, 74, FONS, c, 8, 1.8); d.text(678, y - 4, t, 16, c, pes=700); d.text(678, y + 17, a, 14); d.text(678, y + 35, b, 14)
    nota(d, 412, "Anem tard? EV − PV = −2.000 €: sí.   Gastem massa? EV − AC = −1.000 €: també.")
    return d


def sla():
    d = Dibuix("sla-serie", 414, "Per què tres peces bones fan un servei pitjor",
        "En sèrie, 99,5 per 99,9 per 99,8 per cent dona 99,2 per cent, uns 345 minuts d'aturada en 30 dies. En paral·lel, "
        "dues línies del 99 per cent donen 99,99 per cent si fallen de manera independent.")
    d.text(28, 72, "En sèrie: han de funcionar totes", 16, VERMELL, "start", 700)
    for i, (t, v) in enumerate((("Línia", "99,5 %"), ("Tallafoc", "99,9 %"), ("Servidor", "99,8 %"))):
        x = 28 + i * 168; bloc(d, x, 88, 132, 58, t, (v,), TEAL, TEAL_C)
        d.linia([(x + 132, 117), (x + 164, 117)], TINTA, 2.5, fletxa=True)
    bloc(d, 532, 82, 240, 70, "99,2 %", ("345 minuts aturats al mes",), VERMELL, VERMELL_C, 20)
    d.linia([(28, 176), (772, 176)], VORA, 1.5)
    d.text(28, 206, "En paral·lel: n'hi ha prou amb una", 16, VERD, "start", 700)
    for y, t in ((222, "Línia A"), (292, "Línia B")):
        bloc(d, 196, y, 150, 56, t, ("99 %",), TEAL, TEAL_C)
        d.linia([(130, 285), (160, 285), (160, y + 28), (190, y + 28)], TINTA, 2.5, fletxa=True)
        d.linia([(346, y + 28), (400, y + 28), (400, 285), (526, 285)], TINTA, 2.5, fletxa=True)
    bloc(d, 28, 260, 102, 50, "Oficina", (), SUAU, GRIS_C)
    bloc(d, 532, 250, 240, 70, "99,99 %", ("si fallen per separat",), VERD, VERD_C, 20)
    nota(d, 362, "Dues línies pel mateix tub no són redundància: una excavadora les talla totes dues.")
    return d


PES = {"RA1": 15, "RA2": 30, "RA3": 30, "RA4": 25}
PART = {"RA1": (("E1", 60), ("SG", 20), ("DO", 20)), "RA2": (("E2", 50), ("EV", 10), ("SG", 20), ("DO", 20)),
        "RA3": (("E3", 40), ("EV", 25), ("SG", 15), ("DO", 20)), "RA4": (("E4", 40), ("EV", 25), ("SG", 15), ("DO", 20))}


def nota_modul():
    assert sum(PES.values()) == 100 and all(sum(p for _, p in v) == 100 for v in PART.values())
    d = Dibuix("nota-modul", 468, "D'on surt la nota",
        "Cada columna és un RA, amb l'amplada segons el seu pes: 15, 30, 30 i 25 per cent. Cada tros és un instrument. "
        "En total: lliuraments d'equip, 62,75 per cent; seguiment individual, 17,25, i defensa, 20.")
    col = {"EV": (LILA, LILA_C), "SG": (TARONJA, TARONJA_C), "DO": (VERMELL, VERMELL_C)}
    tot, x, H = {}, 28, 280
    for ra, pes in PES.items():
        w = 744 * pes / 100; y = 88
        d.text(x + w / 2, 78, f"{ra} · {pes} %", 15, pes=700)
        for i, p in PART[ra]:
            c, f = col.get(i, (TEAL, TEAL_C)); h = H * p / 100
            d.caixa(x + 2, y + 1, w - 4, h - 2, f, c, 5, 1.4); d.text(x + w / 2, y + h / 2 + 5, f"{i} · {p} %", 14, c, pes=600)
            tot[i] = tot.get(i, 0) + pes * p / 100; y += h
        x += w
    equip = sum(v for k, v in tot.items() if k not in ("SG", "DO")); assert abs(sum(tot.values()) - 100) < 1e-9
    n = lambda v: f"{v:g}".replace(".", ",")
    for x, c, t in ((46, LILA, f"Equip (E1–E4 i EV): {n(equip)} %"), (330, TARONJA, f"Seguiment (SG): {n(tot['SG'])} %"), (574, VERMELL, f"Defensa (DO): {n(tot['DO'])} %")):
        d._(f'<rect x="{x}" y="384" width="14" height="14" rx="3" fill="{c}"/>'); d.text(x + 21, 396, t, 14, anc="start", pes=600)
    d._(f'<rect x="28" y="384" width="14" height="14" rx="3" fill="{TEAL}"/>')
    nota(d, 410, "L'àrea de cada tros és el que pesa a la nota final. Més d'un terç és individual. I cada RA ha d'arribar al 5.")
    return d


def defensa():
    parts = ((1, "Portada i abstract en anglès", "", SUAU), (2, "Context i necessitat", "RA1", TEAL), (4, "Arquitectura de la solució", "RA2", BLAU), (2, "Costos i sostenibilitat", "RA2", BLAU),
             (2, "Planificació i PRL", "RA3", TARONJA), (2, "Qualitat, SLA i continuïtat", "RA4", LILA), (1.5, "Demostració", "", VERMELL), (.5, "Conclusions", "", SUAU))
    assert sum(p[0] for p in parts) == 15
    d = Dibuix("defensa-temps", 344, "Quinze minuts, repartits",
        "Portada 1 minut, context 2, arquitectura 4, costos 2, planificació 2, qualitat 2, demostració 1 minut i mig i conclusions "
        "mig minut: 15 minuts. Després, 5 minuts de preguntes.")
    x = 28; M = 744 / 20
    for k, (m, t, ra, c) in enumerate(parts):
        d.caixa(x + 1, 66, m * M - 2, 58, c, c, 4); d.text(x + m * M / 2, 101, str(k + 1), 16, "#ffffff", pes=700); x += m * M
    d.caixa(x + 5, 66, 5 * M - 5, 58, FONS, TINTA, 6, 1.6, "6 4"); d.text(x + 2.5 * M, 92, "Preguntes", 15, pes=700); d.text(x + 2.5 * M, 112, "5 min", 13, SUAU)
    for m in (0, 5, 10, 15, 20): d.text(28 + m * M, 144, f"{m} min" if m else "0", 13, SUAU, "start" if m == 0 else "end" if m == 20 else "middle")
    for k, (m, t, ra, c) in enumerate(parts):
        X, y = 41 + (k // 4) * 372, 182 + (k % 4) * 27
        temps = "1 min 30 s" if m == 1.5 else "30 s" if m == .5 else f"{m} min"
        d.numero(X, y, k + 1, c); d.text(X + 22, y + 5, f"{t}{' · ' + ra if ra else ''}", 14, anc="start"); d.text(X + 338, y + 5, temps, 14, c, "end", 700)
    nota(d, 288, "L'arquitectura és la part més llarga. La demostració és curta: assageu-la i porteu un vídeo de respatller.")
    return d


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parents[2] / "docs/assets/images"
    out.mkdir(parents=True, exist_ok=True)
    for f in (abp, fites, necessitat, edt, cami, gantt, riscos, tall, valor, sla, nota_modul, defensa):
        d = f()
        (out / f"{d.nom}.svg").write_text(d.svg(), encoding="utf-8")
