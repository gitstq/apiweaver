"""
Auth Manager — Handle API authentication configuration for generated CLIs.
"""

import json
from pathlib import Path


class AuthManager:
    """Manage authentication configuration for API clients."""

    def __init__(self, pkg_name: str = "apiweaver", base_dir: Path = None):
        self.pkg_name = pkg_name
        self.config_dir = Path.home() / ".config" / "apiweaver"
        self.config_file = self.config_dir / "credentials.json"
        self.base_dir = base_dir or Path.cwd()

    def configure(self):
        """Interactive auth configuration."""
        import click

        self.config_dir.mkdir(parents=True, exist_ok=True)

        click.echo("\n🔐  API Authentication Setup")
        click.echo(f"{'─' * 40}")

        api_key = click.prompt("Enter your API key", default="", hide_input=True)
        base_url = click.prompt("API Base URL", default="")
        save = click.confirm("Save configuration?", default=True)

        if save:
            config = self._load()
            if api_key:
                config[self.pkg_name] = config.get(self.pkg_name, {})
                config[self.pkg_name]["api_key"] = api_key
            if base_url:
                config[self.pkg_name] = config.get(self.pkg_name, {})
                config[self.pkg_name]["base_url"] = base_url
            self._save(config)
            click.echo("✅ Configuration saved.")

    def _load(self) -> dict:
        if self.config_file.exists():
            try:
                return json.loads(self.config_file.read_text())
            except (json.JSONDecodeError, OSError):
                pass
        return {}

    def _save(self, config: dict):
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.config_file.write_text(json.dumps(config, indent=2))

    def show(self) -> dict:
        """Show current configuration (masking secrets)."""
        config = self._load()
        # Mask API keys
        for pkg, cfg in config.items():
            if "api_key" in cfg and cfg["api_key"]:
                key = cfg["api_key"]
                cfg["api_key"] = key[:4] + "*" * (len(key) - 8) + key[-4:] if len(key) > 8 else "****"
        return config

    def clear(self):
        """Clear configuration."""
        if self.config_file.exists():
            self.config_file.unlink()