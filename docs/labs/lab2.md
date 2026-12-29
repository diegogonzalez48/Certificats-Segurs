# Lab 2 · Vuit webs trencats

**90 minuts.** Nou webs: un va bé i vuit no. Troba què els passa **sense mirar el codi que els crea**.

## Preparació

```bash
python3 exemples/trencats/genera.py webs
python3 exemples/trencats/serveix.py webs        # deixa'l obert
```

En un altre terminal, per al web número `N`:

```bash
N=2
openssl s_client -connect 127.0.0.1:844$N -servername web$N.empresa.lab -verify_hostname web$N.empresa.lab \
  -CAfile webs/arrel.crt </dev/null 2>&1 | grep -E 'Verif|verify|^ *[0-9] s:'
openssl x509 -in webs/web$N.crt -noout -text | less
```

## Omple la taula

| Web | Símptoma | Causa | Com s'arregla | Culpa de la CA, del servidor o del client? |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| … | | | | |
| 9 | | | | |

Quan acabis, compara-ho amb `caduca.py`:

```bash
for i in 1 2 3 4 5 6 7 8 9; do
  python3 exemples/caduca/caduca.py --ca webs/arrel.crt --adreca 127.0.0.1 web$i.empresa.lab:844$i
done
```

??? tip "Pista: el 4 i el 5 diuen el mateix"
    Però no tenen la mateixa causa. Mira **qui** els ha signat i quants certificats envia cadascun.

??? success "Solució"
    | Web | Missatge | Causa | Arreglar-ho |
    | --- | --- | --- | --- |
    | 1 | Cap | És el bo | — |
    | 2 | `certificate has expired` | Va caducar fa 3 dies | Renovar, i automatitzar-ho |
    | 3 | `Hostname mismatch` | És per a `botiga.empresa.lab` | Emetre'l amb el nom correcte al SAN |
    | 4 | `unable to get local issuer` | El servidor no envia la intermèdia | Fitxer amb la cadena |
    | 5 | `unable to get local issuer` | El signa una arrel desconeguda | Emetre'l amb la nostra CA. **No** instal·lar l'altra arrel |
    | 6 | `not yet valid` | Comença d'aquí a 5 dies | Mirar el rellotge del client i de la CA |
    | 7 | `unsuitable certificate purpose` | És un certificat de client | Emetre'l amb `serverAuth` |
    | 8 | No respon: `KEY_VALUES_MISMATCH` al servidor | La clau és d'un altre certificat | Buscar la clau bona o tornar a emetre |
    | 9 | `Hostname mismatch` | Només té CN, sense SAN | Emetre'l amb SAN |

    El 9 és el més trampós: amb Python sense configurar **passa**, i amb un navegador no.

## Repte

Fes el web número 10, amb un error que no hi sigui, i passa'l a un company.

!!! note "Per al docent"
    La solució és pública. Per avaluar, canvia l'ordre dels webs a `genera.py` i demana la justificació amb la línia concreta de la sortida.
