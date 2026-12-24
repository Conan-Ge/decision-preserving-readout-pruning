"""Create and optionally publish this artifact through the Zenodo deposition API.

Usage:
    ZENODO_TOKEN=... python deposit/publish_zenodo.py
    ZENODO_TOKEN=... python deposit/publish_zenodo.py --publish

The token is read from the environment and is never written to disk.
"""
from pathlib import Path
import argparse
import json
import os
import tempfile
import urllib.parse
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://zenodo.org/api'


def api(method, url, token, payload=None, data=None, content_type=None):
    headers = {'Authorization': 'Bearer '+token}
    body = None
    if payload is not None:
        body = json.dumps(payload).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    elif data is not None:
        body = data
        headers['Content-Type'] = content_type or 'application/octet-stream'
    request = urllib.request.Request(url, data=body, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.loads(response.read().decode('utf-8'))


def archive(path):
    excluded = {'.git', '__pycache__'}
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for item in sorted(ROOT.rglob('*')):
            if not item.is_file() or any(part in excluded for part in item.parts):
                continue
            rel = item.relative_to(ROOT)
            if rel.parts[0] == 'deposit' and item.suffix == '.zip':
                continue
            z.write(item, rel.as_posix())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--publish', action='store_true', help='Publish immediately instead of leaving a draft')
    args = parser.parse_args()
    token = os.environ.get('ZENODO_TOKEN')
    if not token:
        raise SystemExit('Set ZENODO_TOKEN before running this script.')
    metadata = json.loads((ROOT/'deposit/zenodo.json').read_text(encoding='utf-8'))
    deposition = api('POST', BASE+'/deposit/depositions', token, payload={})
    dep_id, bucket = deposition['id'], deposition['links']['bucket']
    metadata['metadata']['prereserve_doi'] = True
    api('PUT', BASE+f'/deposit/depositions/{dep_id}', token, payload=metadata)
    with tempfile.TemporaryDirectory() as tmp:
        filename = f'decision-preserving-readout-pruning-v{metadata["metadata"]["version"]}.zip'
        local = Path(tmp)/filename
        archive(local)
        quoted = urllib.parse.quote(filename)
        api('PUT', f'{bucket}/{quoted}', token, data=local.read_bytes(),
            content_type='application/zip')
    if args.publish:
        result = api('POST', BASE+f'/deposit/depositions/{dep_id}/actions/publish', token,
                     payload={})
        print(result.get('doi'), result.get('links', {}).get('html'))
    else:
        print('draft', dep_id, 'reserved DOI', metadata['metadata'].get('prereserve_doi'))
        print('https://zenodo.org/deposit/'+str(dep_id))


if __name__ == '__main__':
    main()
