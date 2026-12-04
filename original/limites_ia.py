"""Cota compartilhada pelos subprocessos da demonstração, via SQLite local."""
import os
import sqlite3
import time
from datetime import datetime, timezone


def reservar():
    caminho = os.environ.get('SENTINELA_QUOTA_DB')
    if not caminho:
        return None  # execução original no terminal, fora da demonstração web
    sessao = os.environ['SENTINELA_RUN_ID']
    agora = time.time()
    dia = datetime.now(timezone.utc).date().isoformat()
    try:
        with sqlite3.connect(caminho, timeout=5) as db:
            db.execute('BEGIN IMMEDIATE')
            db.execute('CREATE TABLE IF NOT EXISTS chamadas (sessao TEXT, instante REAL, dia TEXT)')
            db.execute('DELETE FROM chamadas WHERE instante < ?', (agora-172800,))
            total = db.execute('SELECT COUNT(*) FROM chamadas WHERE dia=?', (dia,)).fetchone()[0]
            n, ultima = db.execute('SELECT COUNT(*), MAX(instante) FROM chamadas WHERE sessao=? AND instante>?', (sessao, agora-3600)).fetchone()
            if total >= 100:
                return 'Limite diário da demonstração atingido.'
            if n >= 10:
                return 'Limite de 10 consultas por hora nesta sessão atingido.'
            if ultima is not None and agora-ultima < 5:
                return 'Aguarde 5 segundos entre consultas.'
            db.execute('INSERT INTO chamadas VALUES (?, ?, ?)', (sessao, agora, dia))
    except (sqlite3.Error, KeyError):
        return 'Controle de cota indisponível. Tente novamente mais tarde.'
    return None
