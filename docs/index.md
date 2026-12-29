# Certificats segurs

El web va bé al teu navegador i falla al mòbil. L'API va deixar de funcionar a mitjanit. Algú et diu «posa-hi `--insecure` i ja està». Darrere de tot això hi ha un certificat. CFGS ASIX, perfil professional en ciberseguretat. Curs 2026-27.

!!! abstract "En 1 minut"
    Muntaràs una CA pròpia, faràs que els certificats es renovin sols, exigiràs certificat també als clients i arreglaràs vuit webs que fallen per vuit motius diferents.

## Per què ara

Els certificats públics cada cop duren menys. Renovar-los a mà s'ha acabat:

| Des del… | Durada màxima d'un certificat públic |
| --- | --- |
| 15 de març de 2026 | 200 dies |
| 15 de març de 2027 | 100 dies |
| 15 de març de 2029 | 47 dies |

Let's Encrypt va per davant: **64 dies** des del 10 de febrer de 2027 i 45 des del 16 de febrer de 2028. Una CA interna no hi està obligada, però el problema és el mateix: el que es renova un cop l'any, un dia s'oblida.

## Ruta d'aprenentatge

| Bloc | Lliçó | Aprendràs a… | Temps |
| --- | --- | --- | --- |
| 1 · Entendre-ho | [L0 · Què diu un certificat](l0-que-es.md) | Llegir-lo camp a camp | 60 min |
| | [L1 · La cadena de confiança](l1-cadena.md) | Saber per què el teu equip se'l creu | 60 min |
| 2 · Fer-ne | [L2 · Una CA amb OpenSSL](l2-ca.md) | Arrel, intermèdia i emissió | 90 min |
| | [L3 · step-ca i ACME](l3-step.md) | Una CA que contesta sola | 90 min |
| | [L4 · Que no caduquin](l4-renovar.md) | Renovar i vigilar | 60 min |
| 3 · Fer-los servir bé | [L5 · mTLS](l5-mtls.md) | Exigir certificat al client | 75 min |
| | [L6 · Quan es filtra la clau](l6-revocar.md) | Revocar, i saber quan no serveix | 60 min |
| | [L7 · Windows, públics i quàntica](l7-mon-real.md) | AD CS, CA públiques i el que ve | 60 min |
| 4 · Laboratoris | [Lab 1 · La CA d'empresa.lab](labs/lab1.md) | Muntar-ho sencer | 2 h |
| | [Lab 2 · Vuit webs trencats](labs/lab2.md) | Diagnosticar | 90 min |

Unes **12 hores**. Curs curt, de 6 hores: L0, L1, L2, L4 i lab 2.

## Què necessites

Ubuntu 26.04 (o un Linux amb OpenSSL 3), `nginx`, `curl` i `python3-cryptography`. Tot escolta a `127.0.0.1`.

```bash
sudo apt install nginx-light curl python3-cryptography
git clone https://github.com/diegogonzalez48/Certificats-Segurs && cd Certificats-Segurs
```

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Les marques són dels seus propietaris.
