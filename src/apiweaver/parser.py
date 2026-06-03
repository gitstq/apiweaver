"""
OpenAPI Parser — Parse OpenAPI 3.x specifications into a normalized internal format.
"""

import json
import re
from pathlib import Path

import yaml


class OpenAPIParser:
    """Parse OpenAPI 3.x specifications (JSON or YAML) into a structured dict."""

    def __init__(self, spec_data: str):
        self.raw = spec_data
        self.spec = self._load(spec_data)

    def _load(self, data: str) -> dict:
        """Parse the spec string as JSON or YAML."""
        # Try JSON first
        try:
            return json.loads(data)
        except json.JSONDecodeError:
            pass
        # Try YAML
        try:
            return yaml.safe_load(data)
        except yaml.YAMLError:
            pass
        raise ValueError("Unable to parse spec as JSON or YAML")

    def parse(self) -> dict:
        """Parse the OpenAPI spec into a normalized structure."""
        spec = self.spec
        info = spec.get("info", {})
        servers = spec.get("servers", [])
        base_url = servers[0].get("url", "http://localhost") if servers else "http://localhost"

        # Determine auth type from securitySchemes
        auth_type = "None"
        components = spec.get("components", {})
        security_schemes = components.get("securitySchemes", {})
        if security_schemes:
            for scheme_name, scheme in security_schemes.items():
                if scheme.get("type") == "http":
                    auth_type = scheme.get("scheme", "bearer").title()
                elif scheme.get("type") == "apiKey":
                    auth_type = "ApiKey"
                elif scheme.get("type") == "oauth2":
                    auth_type = "OAuth2"
                break

        # Parse all paths and methods
        paths = spec.get("paths", {})
        endpoints = []
        for path, path_item in paths.items():
            if not isinstance(path_item, dict):
                continue
            for method in ("get", "post", "put", "delete", "patch", "head", "options"):
                operation = path_item.get(method)
                if not operation:
                    continue

                endpoint = {
                    "path": path,
                    "method": method.upper(),
                    "operationId": operation.get("operationId", f"{method}_{self._path_to_name(path)}"),
                    "summary": operation.get("summary", ""),
                    "description": operation.get("description", ""),
                    "tags": operation.get("tags", ["default"]),
                    "parameters": self._parse_parameters(operation.get("parameters", [])),
                    "request_body": self._parse_request_body(operation.get("requestBody")),
                    "responses": self._parse_responses(operation.get("responses", {})),
                    "security": operation.get("security", spec.get("security", [])),
                    "deprecated": operation.get("deprecated", False),
                }
                endpoints.append(endpoint)

        # Sort endpoints by path for consistent output
        endpoints.sort(key=lambda e: (e["path"], e["method"]))

        return {
            "title": info.get("title", "Untitled API"),
            "version": info.get("version", "1.0.0"),
            "description": info.get("description", ""),
            "base_url": base_url.rstrip("/"),
            "auth_type": auth_type,
            "auth_schemes": security_schemes,
            "endpoints": endpoints,
        }

    def infer_package_name(self) -> str:
        """Infer a Python-safe package name from the spec title."""
        title = self.spec.get("info", {}).get("title", "api-client")
        # Convert to safe package name
        name = title.lower().strip()
        name = re.sub(r'[^a-z0-9]+', '-', name)
        name = name.strip('-')
        if not name:
            name = "api-client"
        return name

    def _path_to_name(self, path: str) -> str:
        """Convert a URL path to a valid identifier segment."""
        parts = re.sub(r'[{}]', '', path).strip('/').split('/')
        clean = [re.sub(r'[^a-zA-Z0-9]', '_', p) for p in parts]
        return '_'.join(clean)

    def _parse_parameters(self, params: list) -> list:
        """Parse OpenAPI parameters into a normalized list."""
        result = []
        for param in params:
            schema = param.get("schema", {})
            result.append({
                "name": param.get("name", ""),
                "in": param.get("in", "query"),
                "required": param.get("required", False),
                "description": param.get("description", ""),
                "type": schema.get("type", "string"),
                "default": schema.get("default"),
                "enum": schema.get("enum", []),
            })
        return result

    def _parse_request_body(self, body) -> dict:
        """Parse request body schema."""
        if not body:
            return {}
        content = body.get("content", {})
        result = {
            "required": body.get("required", False),
            "content_types": list(content.keys()),
        }
        # Extract schema from first content type
        for ct, ct_info in content.items():
            schema = ct_info.get("schema", {})
            result["schema"] = schema
            result["type"] = schema.get("type", "object")
            if "properties" in schema:
                result["properties"] = {
                    k: {"type": v.get("type", "string"),
                        "description": v.get("description", "")}
                    for k, v in schema["properties"].items()
                }
            break
        return result

    def _parse_responses(self, responses: dict) -> list:
        """Parse response schemas."""
        result = []
        for status_code, response in responses.items():
            content = response.get("content", {})
            schema = {}
            for ct, ct_info in content.items():
                schema = ct_info.get("schema", {})
                break
            result.append({
                "status_code": status_code,
                "description": response.get("description", ""),
                "schema": schema,
            })
        return result