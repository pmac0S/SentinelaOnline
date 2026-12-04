from flask import Flask, render_template, request, jsonify, session
import os, sys, subprocess, threading, tempfile, secrets, time
from pathlib import Path
app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY') or secrets.token_hex(32)
app.config['MAX_CONTENT_LENGTH'] = 8192
ROOT = Path(__file__).resolve().parent / 'original'
runs = {}
lock = threading.Lock()
class Run:
    def __init__(self):
        self.folder = tempfile.TemporaryDirectory(prefix='sentinela-')
        self.output = ''
        self.last = time.monotonic()
        env = dict(os.environ, PYTHONIOENCODING='utf-8', TERM='dumb')
        self.p = subprocess.Popen([sys.executable, '-u', str(ROOT/'main.py')], cwd=self.folder.name, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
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
        self.folder.cleanup()
@app.get('/')
def home(): return render_template('index.html')
@app.post('/start')
def start():
    with lock:
        for key, run in list(runs.items()):
            if time.monotonic()-run.last > 900:
                run.close(); del runs[key]
        old = runs.pop(session.get('run'), None)
        if old: old.close()
        if len(runs)>=12: return jsonify(error='Limite de sessões atingido.'), 503
        key = secrets.token_hex(24); runs[key] = Run(); session['run'] = key
    return jsonify(ok=True)
@app.get('/state')
def state():
    with lock:
        run = runs.get(session.get('run'))
        if not run: return jsonify(output='', ended=True)
        run.last = time.monotonic()
        return jsonify(output=run.output, ended=run.p.poll() is not None)
@app.post('/send')
def send():
    value = (request.get_json(silent=True) or {}).get('value')
    if not isinstance(value,str) or len(value)>1000 or '\n' in value or '\r' in value: return jsonify(error='Entrada inválida'),400
    with lock:
        run = runs.get(session.get('run'))
        if not run or run.p.poll() is not None: return jsonify(error='Inicie uma sessão.'),409
        try: run.p.stdin.write((value+'\n').encode()); run.p.stdin.flush()
        except BrokenPipeError: return jsonify(error='Sessão encerrada.'),409
        run.last=time.monotonic()
    return jsonify(ok=True)
if __name__=='__main__': app.run(host='127.0.0.1',port=8000,debug=False)
