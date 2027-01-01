"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def cadena_ca():
    d = Dibuix("cadena-certificats", 420, "Per què el navegador es refia d'un certificat",
        "La CA arrel, guardada fora de línia, signa la intermèdia. La intermèdia signa els certificats dels servidors. El client només té instal·lada l'arrel i comprova les signatures de baix a dalt.")
    d.bloc(260, 98, 300, 62, "CA arrel", "fora de línia · 10 anys", c="v", ple=True); d.bloc(260, 198, 300, 62, "CA intermèdia", "en línia · 3 anys", c="o"); d.linia([(260, 131), (260, 164)], TINTA, 2.8, fletxa=True); d.text(272, 153, "signa", 13, SUAU, "start")
    for x, n in ((110, "www"), (260, "mail"), (410, "radius")): d.linia([(260, 231), (260, 248), (x, 248), (x, 266)], TINTA, 2.4, fletxa=True); d.bloc(x, 296, 138, 54, n, "empresa.lab · 1 any", c="t")
    d.pc(620, 110, BLAU); d.text(620, 154, "Client", 15, pes=700); d.text(620, 173, "només té l'arrel", 13, SUAU); d.linia([(590, 98), (414, 98)], BLAU, 2.6, "6 4", True)
    for i, t in enumerate(("El nom és el que volia?", "No ha caducat?", "Cada signatura és bona?", "Acaba en una arrel meva?")): d.numero(530, 212 + i * 32, i + 1, BLAU); d.text(552, 217 + i * 32, t, 14, anc="start")
    d.nota(340, "Si es compromet la intermèdia, es revoca i se'n fa una altra: l'arrel, guardada apagada, continua valent.", "Al servidor s'hi instal·la el certificat i la intermèdia. Si falta la segona, alguns clients donen error.")
    return d


def renovar():
    d = Dibuix("renovar-tres-passos", 400, "Renovar té tres passos, i tothom oblida el tercer",
        "Quan queda un terç de vida, es demana el certificat nou, es desa al disc i es diu al servei que el torni a llegir. Sense el tercer pas, el servei continua ensenyant el vell fins que caduca.")
    d.text(28, 76, "Un certificat de 90 dies", 14, SUAU, "start", 600); d.caixa(28, 86, 494, 34, TEAL_C, TEAL, 6); d.caixa(524, 86, 248, 34, TARONJA_C, TARONJA, 6); d.text(275, 108, "60 dies: tot tranquil", 14, TEAL, pes=700); d.text(648, 108, "últim terç: renova", 14, TARONJA, pes=700); d.linia([(523, 148), (523, 124)], TARONJA, 3, fletxa=True)
    xs = d.cadena(186, (("b", "1 · Demanar", "step ca renew"), ("b", "2 · Desar", ".crt i .key"), ("v", "3 · Rellegir", "systemctl reload"), ("t", "Comprovar", "des de fora")), 70, 28, 772, 30)
    d.caixa(28, 240, 744, 58, VERMELL_C, VERMELL, 8, 1.7); d.creu(54, 269); d.text(78, 264, "Sense el pas 3, el fitxer del disc és nou i el servei ensenya el vell.", 15, VERMELL, "start", 700); d.text(78, 285, "Ningú no se n'adona fins al dia que caduca.", 14, anc="start")
    d.nota(314, "Compta percentatge de vida, no dies: «renova als 60 dies» no serveix si el certificat en dura 64.", "La comprovació bona és connectar-s'hi i llegir la data, no mirar el fitxer.")
    return d


def mtls():
    d = Dibuix("tls-i-mtls", 420, "Qui ensenya el carnet",
        "A TLS normal només el servidor ensenya certificat i el client el comprova. A mTLS també el client n'ensenya, i el servidor comprova que l'ha signat la seva CA i que aquell nom té permís.")
    for x, t, c in ((28, "TLS de cada dia", "b"), (412, "mTLS: tots dos", "t")):
        col = C[c][0]; d.zona(x, 62, 360, 214, t, c); (d.pc if c == "b" else d.servidor)(x + 64, 150, col); d.text(x + 64, 196, "Client", 15, pes=700); d.servidor(x + 296, 150, col); d.text(x + 296, 196, "Servidor", 15, pes=700)
        d.linia([(x + 260, 132), (x + 100, 132)], col, 3, fletxa=True); d.etiqueta(x + 180, 131, "el meu certificat", col, FONS, 13)
        if c == "t": d.linia([(x + 100, 172), (x + 260, 172)], TARONJA, 3, fletxa=True); d.etiqueta(x + 180, 171, "i aquest, el meu", TARONJA, FONS, 13)
        else: d.linia([(x + 100, 172), (x + 260, 172)], SUAU, 2.4, "6 4", True); d.etiqueta(x + 180, 171, "usuari i contrasenya", SUAU, FONS, 13)
        d.text(x + 180, 232, "Una web, una botiga" if c == "b" else "Màquina amb màquina, VPN, Wi-Fi", 14, pes=600); d.text(x + 180, 254, "el client no cal que en tingui cap" if c == "b" else "no hi ha cap contrasenya per robar", 13, SUAU)
    d.nota(292, "El servidor fa dues comprovacions: que l'ha signat la meva CA, i que aquest nom pot fer això.", "La primera sola no n'hi ha prou: qualsevol amb un certificat de l'empresa hi entraria.", "Si es perd un equip, s'ha de revocar el seu. Sense algú que gestioni les baixes, no facis mTLS.")
    return d


desa(cadena_ca, renovar, mtls)
