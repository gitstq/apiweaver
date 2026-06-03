"""
Utility functions for APIWeaver.
"""

import json
import sys
from pathlib import Path

import click
import requests

SUPPORTED_LANGUAGES = {
    "python": "Python with Click library",
    "typescript": "TypeScript with Commander.js (coming soon)",
    "go": "Go with Cobra (coming soon)",
}


def print_banner():
    """Print APIWeaver banner."""
    banner = """
╔══════════════════════════════════════╗
║        🦞  APIWeaver  v1.0.0        ║
║  OpenAPI Spec → Python CLI Generator ║
╚══════════════════════════════════════╝
"""
    click.echo(banner)


def validate_spec_source(source: str) -> str | None:
    """Load an OpenAPI spec from URL, file path, or raw string.

    Returns the raw spec text, or None if unreachable.
    """
    # Check if it's a URL
    if source.startswith(("http://", "https://")):
        try:
            resp = requests.get(source, timeout=30)
            resp.raise_for_status()
            return resp.text
        except requests.RequestException as e:
            click.echo(f"❌ Failed to fetch URL: {e}", err=True)
            return None

    # Check if it's a local file
    path = Path(source)
    if path.exists():
        try:
            return path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            click.echo(f"❌ Failed to read file: {e}", err=True)
            return None

    # Assume it's raw spec text
    if source.strip().startswith(("{", "openapi", "swagger")):
        return source

    click.echo("❌ Source must be a URL, existing file path, or valid spec string.", err=True)
    return None


def detect_spec_format(data: str) -> str:
    """Detect whether the spec is JSON or YAML."""
    try:
        json.loads(data)
        return "json"
    except json.JSONDecodeError:
        pass

    # Check for YAML indicators
    if "openapi:" in data[:200] or "swagger:" in data[:200]:
        return "yaml"

    return "unknown"