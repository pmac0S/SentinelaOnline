from flask import Flask, render_template, request, jsonify, session
import os, sys, subprocess, threading, tempfile, secrets, time, atexit
from urllib.parse import urlsplit
from pathlib import Path
app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY') or secrets.token_hex(32)
app.config['MAX_CONTENT_LENGTH'] = 8192
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax',
                  SESSION_COOKIE_SECURE=bool(os.environ.get('RENDER')))
quota_folder = tempfile.TemporaryDirectory(prefix='sentinela-quota-')
ROOT = Path(__file__).resolve().parent / 'original'
runs = {}
lock = threading.Lock()
class Run:
    def __init__(self, key):
        self.folder = tempfile.TemporaryDirectory(prefix='sentinela-')
        self.output = ''
        self.last = time.monotonic()
        env = dict(os.environ, PYTHONIOENCODING='utf-8', TERM='dumb', SENTINELA_RUN_ID=key,
                   SENTINELA_QUOTA_DB=str(Path(quota_folder.name)/'quota.sqlite3'))
        self.p = subprocess.Popen([sys.executable, '-u', str(ROOT/'main.py')], cwd=self.folder.name, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
        os.set_blocking(self.p.stdin.fileno(), False)
        threading.Thread(target=self.read, daemon=True).start()
    def read(self):
        import codecs
        decoder = codecs.getincrementaldecoder('utf-8')('replace')
        while True:
            chunk = os.read(self.p.stdout.fileno(), 4096)
            if not chunk: break
            self.output = (self.output + decoder.decode(chunk))[-100000:]
    def close(self):
        if self.p.poll() is None:
            self.p.kill(); self.p.wait()
        self.p.stdin.close()
        self.p.stdout.close()
        self.folder.cleanup()
def reap():
    for key, run in list(runs.items()):
        if time.monotonic()-run.last > 900 or run.p.poll() is not None:
            run.close()
            del runs[key]

def janitor():
    while True:
        time.sleep(30)
        with lock:
            reap()

threading.Thread(target=janitor, daemon=True).start()

@atexit.register
def shutdown():
    with lock:
        for run in runs.values():
            run.close()
        runs.clear()

@app.before_request
def protect():
    if request.method == 'POST':
        if not request.is_json:
            return jsonify(error='Requisição inválida.'), 415
        origin = request.headers.get('Origin')
        if origin and urlsplit(origin).netloc != request.host:
            return jsonify(error='Origem não autorizada.'), 403
        if request.headers.get('Sec-Fetch-Site') == 'cross-site':
            return jsonify(error='Origem não autorizada.'), 403

@app.after_request
def headers(response):
    response.headers['Cache-Control'] = 'no-store'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    return response

@app.get('/')
def home(): return render_template('index.html')
@app.post('/start')
def start():
    with lock:
        reap()
        old = runs.pop(session.get('run'), None)
        if old: old.close()
        if len(runs)>=12: return jsonify(error='Limite de sessões atingido.'), 503
        key = secrets.token_hex(24); runs[key] = Run(key); session['run'] = key
    return jsonify(ok=True)
@app.get('/state')
def state():
    with lock:
        run = runs.get(session.get('run'))
        if not run: return jsonify(output='', ended=True)
        return jsonify(output=run.output, ended=run.p.poll() is not None)
@app.post('/send')
def send():
    payload = request.get_json(silent=True)
    value = payload.get('value') if isinstance(payload, dict) else None
    if not isinstance(value,str) or len(value)>1000 or '\n' in value or '\r' in value: return jsonify(error='Entrada inválida'),400
    with lock:
        run = runs.get(session.get('run'))
        if not run or run.p.poll() is not None: return jsonify(error='Inicie uma sessão.'),409
        if time.monotonic()-run.last > 900:
            return jsonify(error='Sessão expirada.'),409
        if time.monotonic()-run.last < 0.15:
            return jsonify(error='Aguarde antes de enviar novamente.'),429
        try: os.write(run.p.stdin.fileno(), (value+'\n').encode())
        except BlockingIOError: return jsonify(error='Sistema ocupado. Aguarde.'),429
        except (BrokenPipeError, OSError): return jsonify(error='Sessão encerrada.'),409
        run.last=time.monotonic()
    return jsonify(ok=True)
if __name__=='__main__': app.run(host='127.0.0.1',port=8000,debug=False)
