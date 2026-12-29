#!/usr/bin/env bash
# Baixa step-ca i step, i només els instal·la si l'empremta és la que esperem. Ús: sudo ./installa.sh
set -euo pipefail
CA=0.31.0; CLI=0.31.1
t=$(mktemp -d); cd "$t"
curl -fsSLO "https://github.com/smallstep/certificates/releases/download/v$CA/step-ca_linux_${CA}_amd64.tar.gz"
curl -fsSLO "https://github.com/smallstep/cli/releases/download/v$CLI/step_linux_${CLI}_amd64.tar.gz"
sha256sum -c <<FI
becdf68fc6c6385db0c9f3f896884a98e17eae0ad860f1d03267d07fea72cfe3  step-ca_linux_${CA}_amd64.tar.gz
8144fbbfb63ed28516ede7d13c09c6d3f108b78cf127f6c0394a4d72ae545cb0  step_linux_${CLI}_amd64.tar.gz
FI
for f in ./*.tar.gz; do tar -xzf "$f"; done
find . -type f \( -name step-ca -o -name step \) -exec install -m 0755 {} /usr/local/bin/ \;
step-ca version | head -1; step version | head -1
