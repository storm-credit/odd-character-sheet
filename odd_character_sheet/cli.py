"""CLI: `odd-character-sheet` — spec 생성 + sheet.yaml 저장."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path

import yaml

from .spec import build_sheet_spec
from .presets import list_presets


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="odd-character-sheet", description="Build character reference sheet spec.")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list-presets", help="list available presets")

    b = sub.add_parser("build", help="build a sheet spec")
    b.add_argument("--character", required=True, help="character_id (e.g. KR-02/female)")
    b.add_argument("--anchor", required=True, help="base character anchor description")
    b.add_argument("--outfit", required=True, help="outfit description")
    b.add_argument("--preset", default="soul_cinema_20", help=f"preset ({'/'.join(list_presets())})")
    b.add_argument("--out", required=True, help="output sheet.yaml path")
    b.add_argument("--prefix", default="char", help="filename prefix")

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.cmd == "list-presets":
        for name in list_presets():
            print(name)
        return 0

    if args.cmd == "build":
        spec = build_sheet_spec(
            character_id=args.character,
            base_anchor=args.anchor,
            outfit=args.outfit,
            preset=args.preset,
            filename_prefix=args.prefix,
        )
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(yaml.safe_dump(spec.manifest, allow_unicode=True, sort_keys=False), encoding="utf-8")
        print(f"[output] {out}")
        print(f"[summary] {len(spec.entries)} entries ({spec.preset_name})")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
