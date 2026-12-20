from __future__ import annotations

from pathlib import Path
import gzip

ROOT = Path(__file__).resolve().parent.parent
CHUNK_SIZE = 95 * 1024 * 1024
ASSETS = {
    Path('BunnyFeast_iOS.pck'): 'BunnyFeast_iOS.pck',
    Path('BunnyFeast_iOS.xcframework/ios-arm64/libgodot.a'): 'libgodot-device.a',
}

def split(relative_path: Path, asset_name: str) -> None:
    source_path = ROOT / relative_path
    output_dir = ROOT / 'asset-parts' / asset_name
    if not source_path.is_file():
        raise FileNotFoundError(source_path)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f'Chunks already exist: {output_dir}')
    output_dir.mkdir(parents=True, exist_ok=True)

    with source_path.open('rb') as source:
        index = 0
        while data := source.read(CHUNK_SIZE):
            part_path = output_dir / f'part-{index:03d}.gz'
            with gzip.open(part_path, 'wb', compresslevel=9) as output:
                output.write(data)
            index += 1
    print(f'Split {relative_path}: {source_path.stat().st_size} bytes into {index} chunks')

def main() -> None:
    for relative_path, asset_name in ASSETS.items():
        split(relative_path, asset_name)

if __name__ == '__main__':
    main()
