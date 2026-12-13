"""Klien MCP Tebar minimal (streamable HTTP, tanpa AI). Kunci dibaca dari ~/.openclaw/openclaw.json, tidak pernah dicetak."""
import json, os, requests

CONF = os.path.expanduser("~/.openclaw/openclaw.json")

class Tebar:
    def __init__(self):
        s = json.load(open(CONF))["mcp"]["servers"]["tebar"]
        self.url, self.h = s["url"], dict(s["headers"])
        self.h.update({"Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
        self.n = 0
        r = self._kirim({"jsonrpc": "2.0", "id": self._id(), "method": "initialize",
                         "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "bagikan-sosmed", "version": "1"}}})
        sid = r.headers.get("Mcp-Session-Id") or r.headers.get("mcp-session-id")
        if sid: self.h["Mcp-Session-Id"] = sid
        self._kirim({"jsonrpc": "2.0", "method": "notifications/initialized"}, tunggu=False)

    def _id(self):
        self.n += 1; return self.n

    def _kirim(self, isi, tunggu=True):
        r = requests.post(self.url, headers=self.h, data=json.dumps(isi), timeout=90)
        r.raise_for_status()
        return r

    @staticmethod
    def _urai(r):
        ct = r.headers.get("Content-Type", "")
        if "text/event-stream" in ct:
            hasil = None
            for baris in r.text.splitlines():
                if baris.startswith("data:"):
                    try: hasil = json.loads(baris[5:].strip())
                    except ValueError: pass
            return hasil
        return r.json() if r.text.strip() else None

    def panggil(self, nama, **arg):
        r = self._kirim({"jsonrpc": "2.0", "id": self._id(), "method": "tools/call", "params": {"name": nama, "arguments": arg}})
        j = self._urai(r) or {}
        if "error" in j: raise RuntimeError(f"{nama}: {j['error']}")
        hasil = j.get("result", {})
        if hasil.get("isError"): raise RuntimeError(f"{nama}: {hasil.get('content')}")
        teks = "".join(c.get("text", "") for c in hasil.get("content", []) if c.get("type") == "text")
        try: return json.loads(teks)
        except ValueError: return teks
