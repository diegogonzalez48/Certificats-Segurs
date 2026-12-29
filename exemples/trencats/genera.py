#!/usr/bin/env python3
"""Fa nou webs de laboratori: un de bo i vuit de trencats.  Ús: genera.py CARPETA   (cal python3-cryptography)"""
import datetime as dt, pathlib, sys
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import ExtendedKeyUsageOID as EKU, NameOID

ARA = dt.datetime.now(dt.timezone.utc)


def dia(n):
    return ARA + dt.timedelta(days=n)


def nom(cn):
    return x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, cn)])


def clau():
    return ec.generate_private_key(ec.SECP256R1())


def certificat(cn, k, emissor=None, kem=None, inici=-1, fi=90, ca=False, san=None, eku=EKU.SERVER_AUTH):
    kem = kem or k
    b = (x509.CertificateBuilder().subject_name(nom(cn)).issuer_name(emissor.subject if emissor else nom(cn))
         .public_key(k.public_key()).serial_number(x509.random_serial_number())
         .not_valid_before(dia(inici)).not_valid_after(dia(fi))
         .add_extension(x509.BasicConstraints(ca, None), True)
         .add_extension(x509.KeyUsage(not ca, False, False, False, False, ca, ca, False, False), True)
         .add_extension(x509.SubjectKeyIdentifier.from_public_key(k.public_key()), False)
         .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(kem.public_key()), False))
    if not ca:
        b = b.add_extension(x509.ExtendedKeyUsage([eku]), False)
    if san:
        b = b.add_extension(x509.SubjectAlternativeName([x509.DNSName(s) for s in san]), False)
    return b.sign(kem, hashes.SHA256())


def main(d):
    d.mkdir(parents=True)
    ka, ki, kx = clau(), clau(), clau()
    arrel = certificat('Arrel del lab', ka, ca=True, inici=-400, fi=3000)
    inter = certificat('Intermedia del lab', ki, arrel, ka, ca=True, inici=-399, fi=1000)
    estranya = certificat('Arrel desconeguda', kx, ca=True, fi=3000)

    def pem(c):
        return c.public_bytes(ser.Encoding.PEM)

    def web(n, cadena, k):
        (d / f'web{n}.crt').write_bytes(b''.join(pem(c) for c in cadena))
        (d / f'web{n}.key').write_bytes(k.private_bytes(ser.Encoding.PEM, ser.PrivateFormat.PKCS8, ser.NoEncryption()))

    (d / 'arrel.crt').write_bytes(pem(arrel))
    for n, canvis in {1: {}, 2: {'inici': -100, 'fi': -3}, 3: {'san': ['botiga.empresa.lab']}, 6: {'inici': 5},
                      7: {'eku': EKU.CLIENT_AUTH}, 9: {'san': None}}.items():
        k = clau()
        web(n, [certificat(f'web{n}.empresa.lab', k, inter, ki, **{'san': [f'web{n}.empresa.lab'], **canvis}), inter], k)
    k = clau()
    web(4, [certificat('web4.empresa.lab', k, inter, ki, san=['web4.empresa.lab'])], k)              # falta la intermèdia
    k = clau()
    web(5, [certificat('web5.empresa.lab', k, estranya, kx, san=['web5.empresa.lab'])], k)           # una altra CA
    k = clau()
    web(8, [certificat('web8.empresa.lab', k, inter, ki, san=['web8.empresa.lab']), inter], clau())  # la clau no fa parella


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(pathlib.Path(sys.argv[1]))
    print(f'Fet: {sys.argv[1]}')
