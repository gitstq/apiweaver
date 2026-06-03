"""
APIWeaver CLI — Main entry point for spec parsing, CLI generation, and config management.
"""

import os
import sys
import json
from pathlib import Path

import click

from . import __version__
from .parser import OpenAPIParser
from .generator import CLIGenerator
from .auth import AuthManager
from .utils import print_banner, validate_spec_source, SUPPORTED_LANGUAGES

CONTEXT_SETTINGS = dict(help_option_names=["-h", "--help"])


@click.group(context_settings=CONTEXT_SETTINGS)
@click.version_option(__version__, "-V", "--version", prog_name="APIWeaver")
@click.option("--debug", is_flag=True, help="Enable debug output")
def apiweaver(debug):
    """🦞 APIWeaver — Weave CLI clients from OpenAPI specs.

    Transform any OpenAPI 3.x specification into a production-ready,
    installable Python CLI client with zero manual coding.
    """
    if debug:
        import logging
        logging.basicConfig(level=logging.DEBUG)
        click.echo("🐛 Debug mode enabled", err=True)


@apiweaver.command()
@click.argument("source", required=True)
@click.option("--output", "-o", default=".", help="Output directory (default: current dir)")
@click.option("--name", "-n", help="CLI package name (auto-detected from spec if omitted)")
@click.option("--lang", type=click.Choice(list(SUPPORTED_LANGUAGES.keys())),
              default="python", help="Generated client language (default: python)")
@click.option("--with-auth", is_flag=True, help="Include interactive auth setup")
@click.option("--force", is_flag=True, help="Overwrite existing output directory")
def weave(source, output, name, lang, with_auth, force):
    """🔍 Parse an OpenAPI spec and weave a CLI from it.

    SOURCE can be a URL (https://...), a local file path, or a pasted spec string.
    """
    print_banner()

    # 1. Resolve and validate the spec source
    spec_data = validate_spec_source(source)
    if not spec_data:
        click.echo("❌ Failed to load OpenAPI spec. Check the source URL or path.", err=True)
        sys.exit(1)

    click.echo(f"📖 Loaded OpenAPI spec ({len(spec_data)} bytes)")

    # 2. Parse the spec
    parser = OpenAPIParser(spec_data)
    api_info = parser.parse()
    click.echo(f"📋 API: {api_info.get('title', 'Untitled')} "
               f"(v{api_info.get('version', '?')})")
    click.echo(f"🔗 Endpoints found: {len(api_info.get('endpoints', []))}")

    pkg_name = name or parser.infer_package_name()

    # 3. Generate the CLI
    output_dir = Path(output) / pkg_name
    if output_dir.exists() and not force:
        click.echo(f"⚠️  Output directory '{output_dir}' exists. Use --force to overwrite.", err=True)
        sys.exit(1)

    generator = CLIGenerator(api_info, pkg_name, output_dir, lang)
    generated_files = generator.generate()

    click.echo(f"\n✅ Generated {len(generated_files)} files:")
    for f in generated_files:
        click.echo(f"   📄 {f}")

    # 4. Optional auth setup
    if with_auth:
        auth = AuthManager(pkg_name, output_dir)
        auth.configure()

    click.echo(f"\n🎉 Done! CD into '{pkg_name}' and run:")
    click.echo(f"\n   cd {pkg_name}")
    click.echo(f"   pip install -e .")
    click.echo(f"   {pkg_name} --help")
    click.echo("")


@apiweaver.command()
@click.argument("spec_file", required=False)
@click.option("--show", is_flag=True, help="Show current configuration")
@click.option("--clear", is_flag=True, help="Clear all saved configurations")
def config(spec_file, show, clear):
    """🔧 Manage APIWeaver and API authentication configuration."""
    auth = AuthManager()

    if clear:
        auth.clear()
        click.echo("🗑️  Configuration cleared.")
        return

    if show:
        cfg = auth.show()
        if cfg:
            click.echo(json.dumps(cfg, indent=2))
        else:
            click.echo("ℹ️  No configuration found.")
        return

    if spec_file:
        click.echo(f"📋 Validating spec: {spec_file}")
        data = validate_spec_source(spec_file)
        if data:
            parser = OpenAPIParser(data)
            info = parser.parse()
            click.echo(f"✅ Valid OpenAPI spec: {info.get('title', 'Untitled')} v{info.get('version', '?')}")
        else:
            click.echo("❌ Invalid or unreachable spec.", err=True)
            sys.exit(1)
    else:
        click.echo("📋 Usage: apiweaver config <spec_file>  — validate a spec")
        click.echo("        apiweaver config --show         — show config")
        click.echo("        apiweaver config --clear        — clear config")


@apiweaver.command()
@click.argument("spec_source", required=True)
@click.option("--output", "-o", default=".", help="Output directory")
def inspect(spec_source, output):
    """🔎 Inspect an OpenAPI spec and preview what would be generated."""
    data = validate_spec_source(spec_source)
    if not data:
        click.echo("❌ Failed to load spec.", err=True)
        sys.exit(1)

    parser = OpenAPIParser(data)
    info = parser.parse()

    click.echo(f"\n📋  Spec Analysis")
    click.echo(f"{'─' * 50}")
    click.echo(f"  Title:      {info.get('title', 'Untitled')}")
    click.echo(f"  Version:    {info.get('version', '?')}")
    click.echo(f"  Description: {info.get('description', 'N/A')[:80]}...")
    click.echo(f"  Base URL:   {info.get('base_url', 'N/A')}")
    click.echo(f"  Auth Type:  {info.get('auth_type', 'None')}")
    click.echo(f"  Endpoints:  {len(info.get('endpoints', []))}")
    click.echo(f"{'─' * 50}")
    click.echo(f"\n📌  Endpoints Preview:")
    for ep in info.get('endpoints', [])[:10]:
        method = ep.get('method', 'GET').ljust(7)
        path = ep.get('path', '/')
        summary = ep.get('summary', ep.get('operationId', 'No description'))
        click.echo(f"  {method} {path}")
        click.echo(f"         ↳ {summary[:70]}")
        if ep.get('parameters'):
            click.echo(f"         params: {len(ep['parameters'])}")

    total = len(info.get('endpoints', []))
    if total > 10:
        click.echo(f"  ... and {total - 10} more endpoints")

    pkg_name = parser.infer_package_name()
    click.echo(f"\n📦  Suggested package name: {pkg_name}")
    click.echo(f"📁  Will generate to:       {Path(output).absolute() / pkg_name}")
    click.echo("")


@apiweaver.command()
@click.argument("spec_source", required=True)
@click.option("--output", "-o", default=".", help="Output directory")
@click.option("--name", "-n", help="CLI package name")
@click.option("--force", is_flag=True, help="Overwrite existing directory")
def quickstart(spec_source, output, name, force):
    """🚀 Full pipeline: inspect + generate + auth setup in one command."""
    click.echo("🚀 APIWeaver Quickstart — Full pipeline")
    click.echo(f"{'═' * 50}")

    # Step 1: Load
    data = validate_spec_source(spec_source)
    if not data:
        click.echo("❌ Failed to load spec.", err=True)
        sys.exit(1)
    click.echo("✅ Step 1/4: Spec loaded")

    # Step 2: Parse
    parser = OpenAPIParser(data)
    api_info = parser.parse()
    pkg_name = name or parser.infer_package_name()
    click.echo(f"✅ Step 2/4: Parsed — {api_info.get('title')} ({len(api_info['endpoints'])} endpoints)")

    # Step 3: Generate
    output_dir = Path(output) / pkg_name
    if output_dir.exists() and not force:
        click.echo(f"⚠️  Directory exists. Use --force to overwrite.", err=True)
        sys.exit(1)

    generator = CLIGenerator(api_info, pkg_name, output_dir)
    files = generator.generate()
    click.echo(f"✅ Step 3/4: Generated {len(files)} files")

    # Step 4: Summary
    click.echo(f"✅ Step 4/4: Ready!")
    click.echo(f"\n{'═' * 50}")
    click.echo(f"📦 Package: {pkg_name}")
    click.echo(f"📁 Location: {output_dir.absolute()}")
    click.echo(f"▶️  Try:    cd {pkg_name} && pip install -e . && {pkg_name} --help")
    click.echo(f"{'═' * 50}")


def main():
    apiweaver()


if __name__ == "__main__":
    main()