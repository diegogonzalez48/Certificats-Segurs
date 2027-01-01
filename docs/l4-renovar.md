# L4 · Que no caduquin

!!! abstract "En 1 minut"
    Renovar té **tres** passos i tothom oblida el tercer: demanar-lo, desar-lo i **que el servei el torni a llegir**.

## Quan

[![Demanar, desar i fer que el servei el rellegeixi quan en queda un terç de vida](assets/images/renovar-tres-passos.svg){ width="800" loading=lazy }](assets/images/renovar-tres-passos.svg)

No comptis dies: compta **percentatge de vida**. Quan en queda un terç, es renova.

| Durada | Renova quan en queden |
| --- | --- |
| 90 dies | 30 |
| 64 dies | 21 |
| 24 hores | 8 hores |

!!! danger "🔒 Busca els números fixos"
    Un guió que renova «als 60 dies» anava bé amb certificats de 90. Amb els de 64 de Let's Encrypt et deixa quatre dies de marge. Busca `60`, `80` i `83` als teus guions i tasques programades.

## Fer-ho amb systemd

```ini
# /etc/systemd/system/renova-web.service
[Service]
Type=oneshot
Environment=STEPPATH=/etc/step
ExecStart=/usr/local/bin/step ca renew --force --expires-in 8h --exec "systemctl reload nginx" /etc/nginx/tls/web.crt /etc/nginx/tls/web.key
```

```ini
# /etc/systemd/system/renova-web.timer
[Timer]
OnCalendar=*:0/15
RandomizedDelaySec=5min
Persistent=true
[Install]
WantedBy=timers.target
```

- `--expires-in 8h`: s'executa sovint, però només renova quan toca.
- `--exec`: el tercer pas. Només recarrega si ha renovat.
- `RandomizedDelaySec`: que no hi vagin tots els servidors alhora.
- A `step`, **les opcions van davant dels fitxers**. Al revés respon «too many positional arguments».

## Vigilar des de fora

La renovació pot dir «bé» i el servei continuar amb el vell a la memòria. L'única prova bona és **connectar-s'hi**:

```bash
python3 exemples/caduca/caduca.py --ca arrel.crt web01.empresa.lab:443 api.empresa.lab:8443
```

```text
BÉ      web1.empresa.lab:8441        queden 90.0 dies (99 %)
TRENCAT web2.empresa.lab:8442        certificate has expired
```

| Estat | Vol dir | Codi de sortida |
| --- | --- | --- |
| BÉ | Més d'un terç de vida | 0 |
| RENOVA | Entre el 15 % i el 33 %: ja s'hauria d'haver renovat | 1 |
| ALARMA | Menys del 15 % | 1 |
| TRENCAT | Caducat, nom dolent, sense resposta… | 2 |

El codi de sortida serveix per a Zabbix o qualsevol altra eina de [Monitoratge segur](https://diegogonzalez48.github.io/Monitoratge-Segur/).

## Els que ningú vigila

- [ ] La **intermèdia** i l'**arrel**. Caduquen d'aquí a anys, quan ja no hi siguis. Al calendari de l'empresa, no al teu.
- [ ] Impressores, commutadors, càmeres, SAI.
- [ ] LDAPS, RADIUS, bases de dades, VPN.
- [ ] Els certificats **de client**.
- [ ] Les llistes de revocats (CRL): també caduquen, i llavors no entra ningú.

## Comprova què has après

??? question "El fitxer del disc és nou i el navegador veu el vell. Per què?"
    El servei no l'ha tornat a llegir. Cal `reload`. Comprova-ho amb `openssl s_client`, no mirant el fitxer.

??? question "Per què vigilar el percentatge i no «menys de 30 dies»?"
    Perquè amb certificats de 24 hores «menys de 30 dies» sonaria sempre, i amb els d'un any 30 dies és molt marge. El percentatge serveix per a tots.
