#!/usr/bin/env python3
"""Volumetric coolant mix math: concentrate, water, and percent concentration."""

from __future__ import annotations

import argparse
import sys


def mix_from_target(percent: float, final_volume: float) -> tuple[float, float]:
    """
    Given target concentration (%) and final mix volume, return
    (concentrate_volume, water_volume).

    percent is concentrate volume / final volume × 100 (volumetric).
    """
    if not (0.0 <= percent <= 100.0):
        raise ValueError("percent must be between 0 and 100")
    if final_volume <= 0:
        raise ValueError("final volume must be positive")
    concentrate = final_volume * (percent / 100.0)
    water = final_volume - concentrate
    return concentrate, water


def percent_from_volumes(concentrate: float, water: float) -> float:
    """Resulting volumetric % = concentrate / (concentrate + water) × 100."""
    if concentrate < 0 or water < 0:
        raise ValueError("volumes must be non-negative")
    total = concentrate + water
    if total <= 0:
        raise ValueError("total volume must be positive")
    return concentrate / total * 100.0


def _fmt(x: float) -> str:
    return f"{x:.6g}"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="coolant-mix-calc",
        description=(
            "Volumetric coolant mix math only. No brand-specific recommendations."
        ),
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    target = sub.add_parser("target", help="From target % and final volume")
    target.add_argument("--percent", type=float, required=True, help="Target concentration %%")
    target.add_argument(
        "--final-volume",
        type=float,
        required=True,
        dest="final_volume",
        help="Final mix volume (any unit; output uses same)",
    )

    from_vol = sub.add_parser("from-volumes", help="From concentrate and water volumes")
    from_vol.add_argument(
        "--concentrate",
        type=float,
        required=True,
        help="Concentrate volume",
    )
    from_vol.add_argument("--water", type=float, required=True, help="Water volume")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.cmd == "target":
            c, w = mix_from_target(args.percent, args.final_volume)
            print(f"target: {_fmt(args.percent)} % of final {_fmt(args.final_volume)}")
            print(f"concentrate: {_fmt(c)}")
            print(f"water:       {_fmt(w)}")
        else:
            pct = percent_from_volumes(args.concentrate, args.water)
            total = args.concentrate + args.water
            print(f"concentrate: {_fmt(args.concentrate)}")
            print(f"water:       {_fmt(args.water)}")
            print(f"final:       {_fmt(total)}")
            print(f"percent:     {_fmt(pct)} % (volumetric)")
        print("note: volumetric mix math only — no brand or material advice")
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
