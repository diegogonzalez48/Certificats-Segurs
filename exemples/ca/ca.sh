#!/usr/bin/env bash
# Una CA de laboratori de dos nivells amb OpenSSL.
#   ca.sh crea  CARPETA                          arrel (10 anys) i intermèdia (3 anys)
#   ca.sh emet  CARPETA NOM servidor|client DIES [NOM_EXTRA...]
#   ca.sh revoca CARPETA NOM                     i torna a fer la llista de revocats
set -euo pipefail
umask 077
que="${1:?crea, emet o revoca}"; dir="${2:?Cal la carpeta}"

if [ "$que" = crea ]; then
  [ -e "$dir" ] && { echo "Ja existeix $dir" >&2; exit 1; }
  mkdir -p "$dir"/{arrel,inter,emesos}
  openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-384 -out "$dir/arrel/arrel.key"
  openssl req -x509 -new -key "$dir/arrel/arrel.key" -days 3650 -sha384 -subj "/O=empresa.lab/CN=Arrel empresa.lab" \
    -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign" -out "$dir/arrel/arrel.crt"
  openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-384 -out "$dir/inter/inter.key"
  openssl req -new -key "$dir/inter/inter.key" -subj "/O=empresa.lab/CN=Intermedia empresa.lab" -out "$dir/inter/inter.csr"
  printf '%s\n' 'basicConstraints=critical,CA:TRUE,pathlen:0' 'keyUsage=critical,keyCertSign,cRLSign' \
    'subjectKeyIdentifier=hash' 'authorityKeyIdentifier=keyid' > "$dir/inter/ext.cnf"
  openssl x509 -req -in "$dir/inter/inter.csr" -CA "$dir/arrel/arrel.crt" -CAkey "$dir/arrel/arrel.key" -CAcreateserial \
    -days 1095 -sha384 -extfile "$dir/inter/ext.cnf" -out "$dir/inter/inter.crt" 2>/dev/null
  : > "$dir/inter/index.txt"; echo 1000 > "$dir/inter/crlnumber"
  printf '%s\n' '[ca]' 'default_ca=c' '[c]' "database=$dir/inter/index.txt" "crlnumber=$dir/inter/crlnumber" \
    "certificate=$dir/inter/inter.crt" "private_key=$dir/inter/inter.key" 'default_md=sha384' 'default_crl_days=30' \
    'policy=p' '[p]' 'commonName=supplied' > "$dir/inter/ca.cnf"
  openssl ca -config "$dir/inter/ca.cnf" -gencrl -out "$dir/inter/revocats.crl" 2>/dev/null
  echo "Fet. Reparteix NOMÉS $dir/arrel/arrel.crt. La clau de l'arrel, fora de línia."
  exit 0
fi

nom="${3:?Cal el nom}"; base="$dir/emesos/$nom"
case "$que" in
  emet)
    tipus="${4:?servidor o client}"; dies="${5:?Cal la durada en dies}"; shift 5
    case "$tipus" in servidor) eku=serverAuth ;; client) eku=clientAuth ;; *) echo "Tipus: servidor o client" >&2; exit 1 ;; esac
    san="DNS:$nom"; for x in "$@"; do san="$san,DNS:$x"; done
    openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out "$base.key"
    openssl req -new -key "$base.key" -subj "/CN=$nom" -out "$base.csr"
    printf '%s\n' 'basicConstraints=critical,CA:FALSE' 'keyUsage=critical,digitalSignature' "extendedKeyUsage=$eku" \
      "subjectAltName=$san" 'subjectKeyIdentifier=hash' 'authorityKeyIdentifier=keyid' > "$base.cnf"
    openssl x509 -req -in "$base.csr" -CA "$dir/inter/inter.crt" -CAkey "$dir/inter/inter.key" -CAcreateserial \
      -days "$dies" -sha256 -extfile "$base.cnf" -out "$base.crt" 2>/dev/null
    cat "$base.crt" "$dir/inter/inter.crt" > "$base.cadena.crt"
    echo "Emès $base.crt ($tipus, $dies dies). El servidor ha de fer servir $base.cadena.crt" ;;
  revoca)
    openssl ca -config "$dir/inter/ca.cnf" -revoke "$base.crt" -crl_reason keyCompromise 2>/dev/null
    openssl ca -config "$dir/inter/ca.cnf" -gencrl -out "$dir/inter/revocats.crl" 2>/dev/null
    echo "Revocat $nom. Reparteix $dir/inter/revocats.crl" ;;
  *) echo "crea, emet o revoca" >&2; exit 1 ;;
esac
