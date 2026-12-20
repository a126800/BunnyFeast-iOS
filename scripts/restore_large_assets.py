from __future__ import annotations

import hashlib
import gzip
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = {
    Path('BunnyFeast_iOS.pck'): 'BunnyFeast_iOS.pck',
    Path('BunnyFeast_iOS.xcframework/ios-arm64/libgodot.a'): 'libgodot-device.a',
}

def restore(relative_path: Path, asset_name: str) -> None:
    destination = ROOT / relative_path
    chunk_dir = ROOT / 'asset-parts' / asset_name
    chunks = sorted(chunk_dir.glob('part-*.gz'))
    if not chunks:
        if destination.is_file():
            print(f'Already present: {relative_path}')
            return
        raise FileNotFoundError(f'No chunks found for {relative_path}')

    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(destination.name + '.restoring')
    digest = hashlib.sha256()
    try:
        with temporary.open('wb') as output:
            for chunk in chunks:
                with gzip.open(chunk, 'rb') as source:
                    while data := source.read(1024 * 1024):
                        output.write(data)
                        digest.update(data)
        temporary.replace(destination)
    except OSError:
        temporary.unlink(missing_ok=True)
        raise
    print(f'Restored {relative_path}: {destination.stat().st_size} bytes, sha256 {digest.hexdigest()}')

def main() -> None:
    for relative_path, asset_name in ASSETS.items():
        restore(relative_path, asset_name)

if __name__ == '__main__':
    main()
