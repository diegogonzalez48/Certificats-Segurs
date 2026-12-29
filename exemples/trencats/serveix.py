#!/usr/bin/env python3
"""Serveix els nou webs a 127.0.0.1, ports 8441 a 8449.  Ús: serveix.py CARPETA"""
import http.server, pathlib, ssl, sys, threading


class Web(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'Hola\n')

    def log_message(self, *a):
        pass


class Servidor(http.server.ThreadingHTTPServer):
    def handle_error(self, *a):          # clients que pengen en veure el certificat: és el que esperem
        pass


if len(sys.argv) != 2:
    sys.exit(__doc__)
d, fils = pathlib.Path(sys.argv[1]), []
for n in range(1, 10):
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    try:
        ctx.load_cert_chain(d / f'web{n}.crt', d / f'web{n}.key')
    except ssl.SSLError as e:
        print(f'web{n}: NO ARRENCA: {e.reason}', flush=True)
        continue
    s = Servidor(('127.0.0.1', 8440 + n), Web)
    s.socket = ctx.wrap_socket(s.socket, server_side=True)
    fils.append(threading.Thread(target=s.serve_forever, daemon=True))
    fils[-1].start()
    print(f'web{n}: https://web{n}.empresa.lab:{8440 + n}/', flush=True)
threading.Event().wait()
