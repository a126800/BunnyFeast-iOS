from __future__ import annotations

import hashlib
import gzip
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = {
    Path('BunnyFeast_iOS.pck'): 'BunnyFeast_iOS.pck',
    Path('BunnyFeast_iOS.xcframework/ios-arm64/libgodot.a'): 'libgodot-device.a',
}

def digest_file(path: Path) -> tuple[int, str]:
    digest = hashlib.sha256()
    size = 0
    with path.open('rb') as source:
        while data := source.read(1024 * 1024):
            digest.update(data)
            size += len(data)
    return size, digest.hexdigest()

def digest_chunks(asset_name: str) -> tuple[int, str]:
    digest = hashlib.sha256()
    size = 0
    chunks = sorted((ROOT / 'asset-parts' / asset_name).glob('part-*.gz'))
    if not chunks:
        raise FileNotFoundError(f'No chunks found for {asset_name}')
    for chunk in chunks:
        with gzip.open(chunk, 'rb') as source:
            while data := source.read(1024 * 1024):
                digest.update(data)
                size += len(data)
    return size, digest.hexdigest()

def main() -> None:
    for relative_path, asset_name in ASSETS.items():
        source_path = ROOT / relative_path
        expected_size, expected_hash = digest_file(source_path)
        chunk_size, chunk_hash = digest_chunks(asset_name)
        if (expected_size, expected_hash) != (chunk_size, chunk_hash):
            raise SystemExit(f'Chunk verification failed: {relative_path}')
        print(f'OK {relative_path}: {expected_size} bytes, sha256 {expected_hash}')

if __name__ == '__main__':
    main()
