#!/usr/bin/env python3
"""Create an offline, gzip-compressed HTML data URL (Python 3, stdlib only)."""
import base64
import gzip
import sys
from pathlib import Path
from urllib.parse import quote


def make_url(html: bytes) -> str:
    payload = base64.b64encode(gzip.compress(html, compresslevel=9, mtime=0)).decode('ascii')
    loader = ('<!doctype html><meta charset=utf-8><script>'
              '(async()=>{let b=Uint8Array.from(atob("' + payload + '"),c=>c.charCodeAt(0));'
              'let s=await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).text();'
              'document.open();document.write(s);document.close()})().catch(e=>document.body.textContent=e)</script>')
    return 'data:text/html;charset=utf-8,' + quote(loader, safe='+/=')

if __name__ == '__main__':
    if len(sys.argv) not in (2,3):
        raise SystemExit('Usage: python3 pack_flight_url.py input.html [output.txt]')
    source = Path(sys.argv[1])
    output = Path(sys.argv[2]) if len(sys.argv) == 3 else source.with_suffix('.url.txt')
    url = make_url(source.read_bytes())
    output.write_text(url, encoding='ascii')
    print(f'{output}: {len(url):,} URL characters')
