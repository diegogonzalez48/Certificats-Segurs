#!/usr/bin/env python3
"""Diu què li queda de vida a cada certificat, en dies i en percentatge.

Ús: caduca.py [--ca arrel.crt] [--adreca 127.0.0.1] nom:port ...
Codi de sortida: 0 tot bé, 1 n'hi ha que s'haurien d'haver renovat, 2 n'hi ha de trencats.
"""
import argparse, socket, ssl, sys, time

RENOVA, ALARMA = 33, 15        # percentatge de vida que queda


def mira(nom, port, ca, adreca):
    ctx = ssl.create_default_context(cafile=ca)
    ctx.hostname_checks_common_name = False      # com els navegadors: el nom ha de ser al SAN
    with socket.create_connection((adreca or nom, port), timeout=5) as s, ctx.wrap_socket(s, server_hostname=nom) as t:
        c = t.getpeercert()
    inici, fi = (ssl.cert_time_to_seconds(c[k]) for k in ('notBefore', 'notAfter'))
    return (fi - time.time()) / 86400, 100 * (fi - time.time()) / (fi - inici)


p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
p.add_argument('llocs', nargs='+')
p.add_argument('--ca')
p.add_argument('--adreca')
a = p.parse_args()
pitjor = 0
for lloc in a.llocs:
    nom, _, port = lloc.partition(':')
    try:
        dies, pct = mira(nom, int(port or 443), a.ca, a.adreca)
        estat, codi = ('BÉ', 0) if pct > RENOVA else ('RENOVA', 1) if pct > ALARMA else ('ALARMA', 1)
        print(f'{estat:<7} {lloc:<28} queden {dies:.1f} dies ({pct:.0f} %)')
    except ssl.SSLCertVerificationError as e:
        codi = 2
        print(f'TRENCAT {lloc:<28} {e.verify_message}')
    except (OSError, ValueError) as e:
        codi = 2
        print(f'TRENCAT {lloc:<28} {e}')
    pitjor = max(pitjor, codi)
sys.exit(pitjor)
