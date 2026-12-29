#!/usr/bin/env bash
# Prova tots els guions. Cal nginx, curl, openssl i python3-cryptography. Amb --step, també step-ca (com a root).
set -euo pipefail
cd "$(dirname "$0")/.."
umask 022
t=$(mktemp -d); chmod 755 "$t"
n=0; be() { n=$((n+1)); echo "BÉ $n · $1"; }
falla() { echo "FALLA · $1"; exit 1; }
CA=exemples/ca/ca.sh; A="$t/ca/arrel/arrel.crt"; I="$t/ca/inter/inter.crt"

$CA crea "$t/ca" >/dev/null
openssl verify -CAfile "$A" "$I" >/dev/null; be "l'arrel signa la intermèdia"
$CA emet "$t/ca" api.empresa.lab servidor 90 >/dev/null
$CA emet "$t/ca" copies01.empresa.lab client 90 >/dev/null
$CA emet "$t/ca" altre.empresa.lab client 90 >/dev/null
openssl verify -x509_strict -purpose sslserver -verify_hostname api.empresa.lab -CAfile "$A" -untrusted "$I" "$t/ca/emesos/api.empresa.lab.crt" >/dev/null; be "certificat de servidor estricte"
if openssl verify -purpose sslserver -CAfile "$A" -untrusted "$I" "$t/ca/emesos/altre.empresa.lab.crt" >/dev/null 2>&1; then falla "un de client fa de servidor"; fi; be "un certificat de client no serveix per a un servidor"
if openssl verify -CAfile "$A" "$t/ca/emesos/api.empresa.lab.crt" >/dev/null 2>&1; then falla cadena; fi; be "sense la intermèdia no es verifica"

# mTLS amb nginx
sed "s#CARPETA#$t#g" exemples/mtls/nginx.conf > "$t/nginx.conf"; mkdir "$t/tmp"
cat "$I" "$A" > "$t/ca-clients.crt"
: > "$t/buit.txt"; echo 01 > "$t/num"
printf '%s\n' '[ca]' 'default_ca=c' '[c]' "database=$t/buit.txt" "crlnumber=$t/num" "certificate=$A" "private_key=$t/ca/arrel/arrel.key" 'default_md=sha384' 'default_crl_days=180' > "$t/arrel.cnf"
openssl ca -config "$t/arrel.cnf" -gencrl -out "$t/arrel.crl" 2>"$t/crl.err" || { cat "$t/crl.err"; falla "CRL de l'arrel"; }
cat "$t/ca/inter/revocats.crl" "$t/arrel.crl" > "$t/crl.pem"
nginx -c "$t/nginx.conf"
demana() { curl -s --noproxy api.empresa.lab -o "$t/resp" -w '%{http_code}' --cacert "$A" --resolve api.empresa.lab:8460:127.0.0.1 "$@" https://api.empresa.lab:8460/ || true; }
amb() { demana --cert "$t/ca/emesos/$1.cadena.crt" --key "$t/ca/emesos/$1.key"; }
[ "$(demana)" = 400 ]; be "mTLS: sense certificat, 400"
[ "$(amb copies01.empresa.lab)" = 200 ]; be "mTLS: el client autoritzat entra"
[ "$(amb altre.empresa.lab)" = 403 ]; be "mTLS: certificat bo però sense permís, 403"
$CA revoca "$t/ca" copies01.empresa.lab >/dev/null
[ "$(amb copies01.empresa.lab)" = 200 ]; be "revocat però amb la llista vella: encara entra"
# Fitxer nou i mv, no reescriure: Nginx (1.27.4 o posterior) reaprofita els objectes TLS si l'inode i la data no canvien
cat "$t/ca/inter/revocats.crl" "$t/arrel.crl" > "$t/crl.nova"; mv "$t/crl.nova" "$t/crl.pem"
nginx -c "$t/nginx.conf" -s reload; sleep 2
[ "$(amb copies01.empresa.lab)" = 400 ]; be "revocat amb la llista nova: fora"
nginx -c "$t/nginx.conf" -s stop

# Lab 2
python3 exemples/trencats/genera.py "$t/webs" >/dev/null
python3 exemples/trencats/serveix.py "$t/webs" > "$t/webs.log" 2>&1 & pid=$!; sleep 2
espera() { python3 exemples/caduca/caduca.py --ca "$t/webs/arrel.crt" --adreca 127.0.0.1 "web$1.empresa.lab:844$1" > "$t/out" || true; grep -qi "$2" "$t/out" || { cat "$t/out"; falla "web$1"; }; }
espera 1 '^BÉ'; espera 2 expired; espera 3 'hostname mismatch'; espera 4 'unable to get local issuer'; espera 5 'unable to get local issuer'
espera 6 'not yet valid'; espera 7 'unsuitable certificate purpose\|unsupported certificate purpose'; espera 9 'mismatch'
grep -q 'web8: NO ARRENCA' "$t/webs.log"; be "lab 2: els nou webs fallen com toca"
kill $pid
total=10

if [ "${1:-}" = --step ]; then
  exemples/step/installa.sh >/dev/null
  export STEPPATH="$t/step"; echo contrasenya-de-prova > "$t/pw"
  step ca init --name "Lab" --dns ca.empresa.lab --dns localhost --address 127.0.0.1:9443 --provisioner admin --deployment-type standalone --password-file "$t/pw" >/dev/null 2>&1
  step ca provisioner add acme --type ACME >/dev/null 2>&1
  step-ca "$t/step/config/ca.json" --password-file "$t/pw" > "$t/step.log" 2>&1 & pid=$!
  for _ in $(seq 30); do step ca health --ca-url https://localhost:9443 --root "$t/step/certs/root_ca.crt" >/dev/null 2>&1 && break; sleep 1; done
  step ca certificate localhost "$t/s.crt" "$t/s.key" --provisioner admin --provisioner-password-file "$t/pw" --ca-url https://localhost:9443 --root "$t/step/certs/root_ca.crt" >/dev/null 2>&1
  h=$(( ( $(date -d "$(openssl x509 -in "$t/s.crt" -noout -enddate | cut -d= -f2)" +%s) - $(date +%s) ) / 3600 )); [ "$h" -ge 23 ] && [ "$h" -le 24 ]; be "step-ca: 24 h per defecte"
  step ca renew --force --ca-url https://localhost:9443 --root "$t/step/certs/root_ca.crt" "$t/s.crt" "$t/s.key" >/dev/null 2>&1; be "step-ca: renovació sense contrasenya"
  step ca certificate localhost "$t/a.crt" "$t/a.key" --provisioner acme --standalone --ca-url https://localhost:9443 --root "$t/step/certs/root_ca.crt" >/dev/null 2>&1; be "step-ca: ACME (http-01)"
  kill $pid; total=13
fi
echo "$n de $total"; [ "$n" = "$total" ]
