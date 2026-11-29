import http.server, threading, http.client, hashlib, json, datetime, time, sys
start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.perf_counter(); state={'phase':0}; rows=[]
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        lang=self.headers.get('Accept-Language','en'); phase=state['phase']; tag='W/"en-1"' if lang=='en' else 'W/"zh-1"'
        body=([b'{"value":1}',b'{ "value": 1 }'][phase] if lang=='en' else b'{"value":2}')
        match=self.headers.get('If-None-Match','').removeprefix('W/')==tag.removeprefix('W/')
        self.send_response(304 if match else 200);self.send_header('ETag',tag);self.send_header('Vary','Accept-Language');self.end_headers()
        if not match:self.wfile.write(body)
    def log_message(self,*args):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); th=threading.Thread(target=s.serve_forever,daemon=True);th.start()
def req(name,lang,tag=None):
    c=http.client.HTTPConnection('127.0.0.1',s.server_port);h={'Accept-Language':lang}
    if tag:h['If-None-Match']=tag
    c.request('GET','/artifact',headers=h);r=c.getresponse();b=r.read();rows.append(dict(name=name,phase=state['phase'],lang=lang,request_tag=tag,status=r.status,etag=r.getheader('ETag'),vary=r.getheader('Vary'),bytes=len(b),sha256=hashlib.sha256(b).hexdigest() if b else None,semantic=json.loads(b) if b else None));c.close()
try:
    req('initial','en');state['phase']=1;req('conditional_same_variant','en','W/"en-1"');req('unconditional_same_variant','en');req('different_variant_control','zh','W/"en-1"');req('different_variant_matching','zh','W/"zh-1"')
finally:s.shutdown();s.server_close();th.join()
print(json.dumps(dict(run='PX-20261129-WEAK-VALIDATOR-01',start=start,end=datetime.datetime.now(datetime.timezone.utc).isoformat(),elapsed_ms=round((time.perf_counter()-t)*1000,3),python=sys.version.split()[0],rows=rows),indent=2))
