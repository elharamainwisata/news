"""Penulis "News ringan": Claude Code langganan, tanpa alat, tanpa memuat workspace atau riwayat.

Yang dibaca hanya aturan menulis (instruksi.md) dan bahan artikel yang disetujui di web, jadi token minimal.
Antarmukanya meniru klien Anthropic yang dipakai tulis.py.
"""
import json
import os
import subprocess
import tempfile
import uuid
from types import SimpleNamespace

CLAUDE = os.path.expanduser("~/.local/bin/claude")
MODEL = "claude-sonnet-5-5"


def _buat(**params):
    pesan = {"type": "user", "message": {"role": "user", "content": params["messages"][0]["content"]}}
    if isinstance(pesan["message"]["content"], str):
        pesan["message"]["content"] = [{"type": "text", "text": pesan["message"]["content"]}]
    env = {k: v for k, v in os.environ.items() if not k.startswith("ANTHROPIC_")}  # selalu langganan, bukan API
    env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
    model = params.get("model") or MODEL
    perintah = [CLAUDE, "-p", "--model", model, "--system-prompt", params["system"][0]["text"], "--tools", "",
                "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands", "--no-session-persistence",
                "--effort", params.get("effort_cli", "low"), "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
                "--json-schema", json.dumps(params["output_config"]["format"]["schema"])]
    with tempfile.TemporaryDirectory() as kosong:
        p = subprocess.run(perintah, input=json.dumps(pesan) + "\n", capture_output=True, text=True, cwd=kosong,
                           env=env, timeout=420)
    hasil = {}
    for baris in p.stdout.splitlines():
        try:
            j = json.loads(baris)
        except ValueError:
            continue
        if j.get("type") == "result":
            hasil = j
    isi = hasil.get("structured_output")
    if not isi:
        raise RuntimeError("Penulis News gagal: " + str(hasil.get("result") or p.stderr.strip() or p.returncode)[:300])
    return SimpleNamespace(content=[SimpleNamespace(type="text", text=json.dumps(isi, ensure_ascii=False))],
                           stop_reason="end_turn", stop_details=None, model=model, id="news-" + uuid.uuid4().hex,
                           usage=None, langganan=True)


class Klien:
    def __init__(self):
        buat = lambda betas=None, fallbacks=None, **p: _buat(**p)
        self.messages = SimpleNamespace(create=buat)
        self.beta = SimpleNamespace(messages=SimpleNamespace(create=buat))
