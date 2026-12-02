"""Serve local source data and a live VWorld basemap; no map tiles are stored."""
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import os, urllib.parse
HERE = Path(__file__).resolve().parent
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def do_GET(self):
        if self.path == '/':
            text = (HERE/'index.html').read_text(encoding='utf-8')
            text = text.replace('__VWORLD_KEY__', urllib.parse.quote(os.environ['VWORLD_API_KEY'], safe=''))
            text = text.replace('__VWORLD_DOMAIN__', urllib.parse.quote('http://127.0.0.1:8080', safe=''))
            body, kind = text.encode(), 'text/html; charset=utf-8'
        elif self.path == '/data':
            body, kind = (HERE.parent/'input/P8_관광지.json').read_bytes(), 'application/json; charset=utf-8'
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Type', kind)
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)
if __name__ == '__main__':
    if not os.environ.get('VWORLD_API_KEY'):
        raise SystemExit('VWORLD_API_KEY 설정이 필요합니다.')
    try:
        server = ThreadingHTTPServer(('127.0.0.1', 8080), Handler)
    except OSError:
        raise SystemExit('8080 포트를 이미 쓰고 있습니다. 먼저 켠 서버를 종료한 뒤 다시 실행합니다. (Address already in use)') from None
    print('관광지 지도: http://127.0.0.1:8080', flush=True)
    server.serve_forever()
