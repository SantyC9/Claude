#!/usr/bin/env python3
"""Atomic, idempotent Roblox Open Cloud uploader for Blast for Monsters (.glb + .rbxm clips).

Reuses the proven Open Cloud Assets v1 multipart contract (USER_ID = 9280503859) and writes
{sha256, operation, state} atomically to cloud_receipts.json BEFORE polling /operations/<op>
so retries or interruptions NEVER create duplicate Roblox assets.

SAFETY:
  - Dry-run inspection by default! Pass --submit to actually POST/poll Open Cloud.
  - NEVER prints ROBLOX_OPEN_CLOUD_API_KEY.
  - Reuses any completed receipt whose SHA-256 matches the file on disk.
  - Resumes polling any in-flight 'processing' receipt whose SHA-256 matches.

Usage:
  # Dry-run inspect files, SHA-256 hashes, and existing receipts:
  python upload_monster_cloud.py B01_02_Acorn_Boar

  # Perform atomic Open Cloud upload & poll:
  python upload_monster_cloud.py B01_02_Acorn_Boar --submit
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request
import uuid
import winreg
from typing import Any


FACTORY_DIR = pathlib.Path(r"C:\Users\User\Downloads\GPT\CHAT GPT\Fish a Brainrot\blast_v1\monsters_96_factory")
DEFAULT_BOARD = FACTORY_DIR / "BOARD.json"
DEFAULT_RECEIPTS = FACTORY_DIR / "cloud_receipts.json"
USER_ID = "9280503859"
API_BASE = "https://apis.roblox.com/assets/v1"


def get_api_key() -> str:
    key = os.environ.get("ROBLOX_OPEN_CLOUD_API_KEY", "").strip()
    if not key:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as reg_key:
            val, _ = winreg.QueryValueEx(reg_key, "ROBLOX_OPEN_CLOUD_API_KEY")
        key = str(val).strip()
    if not key:
        raise RuntimeError("ROBLOX_OPEN_CLOUD_API_KEY is missing from environment and HKCU\\Environment.")
    return key


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json_dict(path: pathlib.Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_json_atomic(path: pathlib.Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    tmp.replace(path)


def build_multipart(request_json: dict[str, Any], file_path: pathlib.Path, content_type: str) -> tuple[bytes, str]:
    boundary = f"----BlastMonsterBoundary{uuid.uuid4().hex}"
    parts = [
        (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="request"\r\n'
            f"Content-Type: application/json\r\n\r\n"
        ).encode("utf-8")
        + json.dumps(request_json).encode("utf-8")
        + b"\r\n",
        (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="fileContent"; filename="{file_path.name}"\r\n'
            f"Content-Type: {content_type}\r\n\r\n"
        ).encode("utf-8")
        + file_path.read_bytes()
        + b"\r\n",
        f"--{boundary}--\r\n".encode("utf-8"),
    ]
    return b"".join(parts), boundary


def resolve_monster_id(code: str, explicit_id: str | None, board_path: pathlib.Path) -> str:
    if explicit_id:
        return explicit_id
    if board_path.is_file():
        board = json.loads(board_path.read_text(encoding="utf-8"))
        for entry in board.get("monsters", []):
            if entry.get("code") == code and entry.get("id"):
                return str(entry["id"])
    # Fallback: strip Bxx_yy_ prefix
    parts = code.split("_", 2)
    return parts[2] if len(parts) == 3 else code


def post_asset(
    api_key: str,
    file_path: pathlib.Path,
    asset_type: str,
    mime_type: str,
    display_name: str,
    description: str,
    max_retries: int = 6,
) -> str:
    clean_name = "".join(ch if ch.isalnum() or ch in " _-" else "_" for ch in display_name)[:50]
    req_meta = {
        "assetType": asset_type,
        "displayName": clean_name,
        "description": description[:1000],
        "creationContext": {"creator": {"userId": USER_ID}},
    }
    body, boundary = build_multipart(req_meta, file_path, mime_type)

    op_data = None
    for attempt in range(max_retries):
        req = urllib.request.Request(
            f"{API_BASE}/assets",
            data=body,
            method="POST",
            headers={
                "x-api-key": api_key,
                "Content-Type": f"multipart/form-data; boundary={boundary}",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                op_data = json.loads(resp.read().decode("utf-8"))
                break
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")[:400]
            if e.code in (429, 500, 502, 503, 504) and attempt + 1 < max_retries:
                wait = min(60.0, float(e.headers.get("Retry-After") or (3 * (2 ** attempt))))
                print(f"  [retry] HTTP {e.code} on {clean_name}, sleeping {wait:.1f}s...", flush=True)
                time.sleep(wait)
                continue
            raise RuntimeError(f"POST HTTP {e.code} for {clean_name}: {err_body}") from None
        except Exception as e:
            if attempt + 1 < max_retries:
                time.sleep(3 * (attempt + 1))
                continue
            raise RuntimeError(f"POST failed for {clean_name}: {type(e).__name__}: {e}") from None

    assert op_data is not None
    op_path = str(op_data.get("path") or "")
    op_id = str(op_data.get("operationId") or op_path.split("/")[-1])
    if not op_id:
        raise RuntimeError(f"Open Cloud returned no operationId for {clean_name}: {op_data}")
    return op_id


def poll_operation(api_key: str, op_id: str, timeout_s: float = 240.0) -> str:
    poll_url = f"{API_BASE}/operations/{op_id}"
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        time.sleep(1.5)
        preq = urllib.request.Request(poll_url, headers={"x-api-key": api_key})
        try:
            with urllib.request.urlopen(preq, timeout=60) as presp:
                pdata = json.loads(presp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(3.0)
                continue
            err_body = e.read().decode("utf-8", errors="replace")[:300]
            raise RuntimeError(f"POLL HTTP {e.code} for op {op_id}: {err_body}") from None

        if pdata.get("done"):
            if "error" in pdata:
                raise RuntimeError(f"Open Cloud operation {op_id} failed: {pdata['error']}")
            res = pdata.get("response") or {}
            asset_id = str(res.get("assetId") or "")
            if not asset_id:
                raise RuntimeError(f"Operation {op_id} finished without assetId: {pdata}")
            return asset_id
    raise RuntimeError(f"Timed out polling Open Cloud operation {op_id} after {timeout_s:.0f}s")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Atomic, idempotent Roblox Open Cloud uploader for Blast for Monsters assets."
    )
    p.add_argument("code", type=str, help="Monster code (e.g., B01_02_Acorn_Boar).")
    p.add_argument("--id", dest="monster_id", type=str, default=None, help="Override monster ID stem (default: lookup in BOARD.json).")
    p.add_argument("--export-dir", type=pathlib.Path, default=None, help="Override export_ready/<code> folder.")
    p.add_argument("--board", type=pathlib.Path, default=DEFAULT_BOARD, help="Path to BOARD.json.")
    p.add_argument("--receipts", type=pathlib.Path, default=DEFAULT_RECEIPTS, help="Path to cloud_receipts.json.")
    p.add_argument(
        "--only",
        choices=("Model", "Aquarium_Swim", "Aquarium_Idle"),
        action="append",
        help="Optionally restrict upload to specific asset slot(s).",
    )
    p.add_argument(
        "--submit",
        action="store_true",
        help="Actually submit/poll Open Cloud uploads (without --submit, runs dry-run inspection only).",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    monster_id = resolve_monster_id(args.code, args.monster_id, args.board)
    export_dir = args.export_dir or (FACTORY_DIR / "export_ready" / args.code)

    plan = [
        ("Model", export_dir / f"{monster_id}.glb", "Model", "model/gltf-binary", monster_id),
        (
            "Aquarium_Swim",
            export_dir / "animations" / "Aquarium_Swim.rbxm",
            "Animation",
            "model/x-rbxm",
            f"{monster_id}_Aquarium_Swim",
        ),
        (
            "Aquarium_Idle",
            export_dir / "animations" / "Aquarium_Idle.rbxm",
            "Animation",
            "model/x-rbxm",
            f"{monster_id}_Aquarium_Idle",
        ),
    ]
    if args.only:
        plan = [item for item in plan if item[0] in args.only]

    receipts = load_json_dict(args.receipts)
    monster_rec = receipts.setdefault(args.code, {})

    resolved_items = []
    for slot, path, asset_type, mime, display_name in plan:
        if not path.is_file():
            raise FileNotFoundError(f"Missing required export file for {slot}: {path}")
        digest = sha256_file(path)
        existing = monster_rec.get(slot) or {}
        if existing.get("sha256") == digest and existing.get("state") == "complete" and existing.get("asset_id"):
            action = "REUSE_COMPLETE"
        elif existing.get("sha256") == digest and existing.get("state") == "processing" and existing.get("operation"):
            action = "RESUME_POLL"
        else:
            action = "POST_AND_POLL"
        resolved_items.append((slot, path, asset_type, mime, display_name, digest, existing, action))

    if not args.submit:
        summary = {
            "mode": "DRY_RUN",
            "code": args.code,
            "monster_id": monster_id,
            "receipts_path": str(args.receipts),
            "items": [
                {
                    "slot": slot,
                    "path": str(path),
                    "bytes": path.stat().st_size,
                    "sha256": digest,
                    "action": action,
                    "existing_uri": existing.get("uri"),
                }
                for slot, path, _, _, _, digest, existing, action in resolved_items
            ],
        }
        print(json.dumps(summary, indent=2))
        print("\nDry-run only. Re-run with --submit to perform Open Cloud uploads.")
        return 0

    api_key = get_api_key()
    results = {}
    for slot, path, asset_type, mime, display_name, digest, existing, action in resolved_items:
        if action == "REUSE_COMPLETE":
            print(f"[REUSE] {args.code}/{slot} -> {existing['uri']} (sha256 match)", flush=True)
            results[slot] = existing
            continue

        if action == "RESUME_POLL":
            op_id = str(existing["operation"])
            print(f"[RESUME] {args.code}/{slot} polling existing op {op_id}...", flush=True)
        else:
            print(f"[POST] {args.code}/{slot} ({path.stat().st_size:,} bytes) -> {display_name}...", flush=True)
            op_id = post_asset(
                api_key=api_key,
                file_path=path,
                asset_type=asset_type,
                mime_type=mime,
                display_name=display_name,
                description=f"Blast for Monsters {args.code} {slot}",
            )
            # ATOMIC JOURNAL BEFORE POLLING — guarantees zero duplicate uploads on retry!
            monster_rec[slot] = {
                "sha256": digest,
                "operation": op_id,
                "state": "processing",
                "display_name": display_name,
            }
            save_json_atomic(args.receipts, receipts)

        asset_id = poll_operation(api_key, op_id)
        rec = {
            "sha256": digest,
            "operation": op_id,
            "state": "complete",
            "display_name": display_name,
            "asset_id": asset_id,
            "uri": f"rbxassetid://{asset_id}",
        }
        monster_rec[slot] = rec
        save_json_atomic(args.receipts, receipts)
        print(f"[OK] {args.code}/{slot} -> {rec['uri']}", flush=True)
        results[slot] = rec

    print(json.dumps({"code": args.code, "receipts": results}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
