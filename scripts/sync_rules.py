#!/usr/bin/env python3
"""Sync Shadowrocket rules from Johnshall/Shadowrocket-ADBlock-Rules-Forever
and merge Futu/Moomoo proxy rules from proxyBug/tigertrade-moomoo-rules.

The Futu/Moomoo rules are injected at the very top of each [Rule] section so
they take precedence over DOMAIN-SUFFIX,cn,DIRECT, China rule-sets, and
GEOIP,CN,DIRECT.
"""

from __future__ import annotations

import pathlib
import sys
import time
import urllib.error
import urllib.request

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent

UPSTREAM_BASE_URL = (
    "https://raw.githubusercontent.com/Johnshall/"
    "Shadowrocket-ADBlock-Rules-Forever/release"
)
CONF_FILES = [
    "sr_top500_whitelist_ad.conf",
    "sr_top500_whitelist.conf",
    "sr_top500_banlist_ad.conf",
    "sr_top500_banlist.conf",
    "sr_cnip_ad.conf",
    "sr_cnip.conf",
    "sr_backcn_ad.conf",
    "sr_backcn.conf",
    "sr_proxy_banad.conf",
    "sr_direct_banad.conf",
    "sr_adb.conf",
    "sr_ad_only.conf",
    "lazy.conf",
    "lazy_group.conf",
]

MOOMOO_LIST_URL = (
    "https://raw.githubusercontent.com/proxyBug/tigertrade-moomoo-rules/"
    "main/rule/Shadowrocket/Moomoo.list"
)
MOOMOO_LOCAL_PATH = REPO_ROOT / "rules" / "Moomoo.list"

BLOCK_BEGIN = "# --- BEGIN Futu/Moomoo Rules (from proxyBug/tigertrade-moomoo-rules) ---"
BLOCK_END = "# --- END Futu/Moomoo Rules ---"
POLICY = "PROXY"


def fetch_text(url: str, retries: int = 3, timeout: int = 30) -> str:
    """Download UTF-8 text from url with simple retry backoff."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "BurningSea-Shadowrocket-Rules-Sync/1.0"},
    )
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                return raw.decode("utf-8")
        except (urllib.error.URLError, TimeoutError) as err:
            last_err = err
            if attempt < retries:
                time.sleep(2 * attempt)
    raise RuntimeError(f"Failed to fetch {url} after {retries} attempts: {last_err}")


def parse_moomoo_rules(list_text: str) -> tuple[list[str], set[tuple[str, str]]]:
    """Parse Shadowrocket rule-set lines and attach the PROXY policy.

    Returns (formatted_rules, seen_keys) where each key is (RULE_TYPE, value_lower).
    """
    formatted: list[str] = []
    seen: set[tuple[str, str]] = set()

    for raw_line in list_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or line.startswith(";"):
            continue
        if "#" in line:
            line = line.split("#", 1)[0].strip()
        if not line:
            continue

        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 2:
            raise ValueError(f"Unexpected rule format in Moomoo.list: {raw_line!r}")

        rule_type = parts[0].upper()
        value = parts[1]
        key = (rule_type, value.lower())
        if key in seen:
            continue
        seen.add(key)

        if len(parts) == 2:
            rule_line = f"{rule_type},{value},{POLICY}"
        elif len(parts) == 3:
            if parts[2].lower() == "no-resolve":
                rule_line = f"{rule_type},{value},{POLICY},no-resolve"
            else:
                rule_line = f"{rule_type},{value},{POLICY}"
        else:
            extra = ",".join(parts[3:])
            rule_line = f"{rule_type},{value},{POLICY},{extra}"

        formatted.append(rule_line)

    if len(formatted) < 10:
        raise ValueError(
            f"Expected at least 10 rules from Moomoo.list, got {len(formatted)}"
        )

    return formatted, seen


def extract_rule_key(line: str) -> tuple[str, str] | None:
    """Return (RULE_TYPE, value_lower) for a Shadowrocket rule line, or None."""
    stripped = line.strip()
    if not stripped or stripped.startswith("#") or stripped.startswith(";"):
        return None
    if "#" in stripped:
        stripped = stripped.split("#", 1)[0].strip()
    parts = [p.strip() for p in stripped.split(",")]
    if len(parts) >= 2:
        return (parts[0].upper(), parts[1].lower())
    return None


def merge_conf(
    conf_text: str,
    moomoo_rules: list[str],
    moomoo_keys: set[tuple[str, str]],
) -> str:
    """Inject Futu/Moomoo PROXY rules at the top of the [Rule] section."""
    lines = conf_text.replace("\r\n", "\n").replace("\r", "\n").splitlines()

    rule_header_idx: int | None = None
    for idx, line in enumerate(lines):
        if line.strip().lower() == "[rule]":
            rule_header_idx = idx
            break

    if rule_header_idx is None:
        raise ValueError("Missing [Rule] section in upstream conf")

    rule_end_idx = len(lines)
    for idx in range(rule_header_idx + 1, len(lines)):
        stripped = lines[idx].strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            rule_end_idx = idx
            break

    before_rules = lines[: rule_header_idx + 1]
    original_rule_body = lines[rule_header_idx + 1 : rule_end_idx]
    after_rules = lines[rule_end_idx:]

    # Deduplicate any existing rules in [Rule] that match the injected Moomoo keys
    filtered_body: list[str] = []
    for line in original_rule_body:
        key = extract_rule_key(line)
        if key is not None and key in moomoo_keys:
            continue
        filtered_body.append(line)

    injected_block = [
        "",
        BLOCK_BEGIN,
        *moomoo_rules,
        BLOCK_END,
        "",
    ]

    merged_lines = [*before_rules, *injected_block, *filtered_body, *after_rules]
    return "\n".join(merged_lines).rstrip("\n") + "\n"


def validate_conf(
    conf_name: str,
    upstream_text: str,
    merged_text: str,
    moomoo_rules: list[str],
) -> None:
    """Verify the merged .conf is well-formed and Futu/Moomoo rules take precedence."""
    if "[Rule]" not in merged_text:
        raise ValueError(f"{conf_name}: missing [Rule] section")
    if "[General]" in upstream_text and "[General]" not in merged_text:
        raise ValueError(f"{conf_name}: lost [General] section during merge")

    lines = merged_text.splitlines()
    rule_start = next(
        (i for i, l in enumerate(lines) if l.strip().lower() == "[rule]"),
        None,
    )
    if rule_start is None:
        raise ValueError(f"{conf_name}: [Rule] header not found")

    earliest_override_idx = len(lines)
    for idx in range(rule_start + 1, len(lines)):
        stripped = lines[idx].strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            break
        upper = stripped.upper()
        if (
            upper.startswith("GEOIP,CN,DIRECT")
            or upper.startswith("DOMAIN-SUFFIX,CN,DIRECT")
            or upper.startswith("FINAL,")
            or ("CHINA.LIST,DIRECT" in upper)
        ):
            earliest_override_idx = min(earliest_override_idx, idx)

    line_to_idx = {line.strip(): idx for idx, line in enumerate(lines)}
    for rule in moomoo_rules:
        if rule not in line_to_idx:
            raise ValueError(f"{conf_name}: missing injected rule {rule!r}")
        if line_to_idx[rule] >= earliest_override_idx:
            raise ValueError(
                f"{conf_name}: rule {rule!r} appears at line {line_to_idx[rule] + 1}, "
                f"after DIRECT/GEOIP/FINAL at line {earliest_override_idx + 1}"
            )


def main() -> int:
    print(f"Fetching Moomoo rules from {MOOMOO_LIST_URL} ...")
    moomoo_raw = fetch_text(MOOMOO_LIST_URL)
    moomoo_rules, moomoo_keys = parse_moomoo_rules(moomoo_raw)
    print(f"Parsed {len(moomoo_rules)} Futu/Moomoo rules.")

    MOOMOO_LOCAL_PATH.parent.mkdir(parents=True, exist_ok=True)
    MOOMOO_LOCAL_PATH.write_text(
        moomoo_raw.replace("\r\n", "\n").replace("\r", "\n"),
        encoding="utf-8",
    )

    for conf_name in CONF_FILES:
        url = f"{UPSTREAM_BASE_URL}/{conf_name}"
        print(f"Fetching {url} ...")
        upstream_conf = fetch_text(url)
        merged = merge_conf(upstream_conf, moomoo_rules, moomoo_keys)
        validate_conf(conf_name, upstream_conf, merged, moomoo_rules)

        output_path = REPO_ROOT / conf_name
        output_path.write_text(merged, encoding="utf-8")
        print(f"Wrote and validated {conf_name} ({len(merged.splitlines())} lines).")

    print("Sync completed successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
