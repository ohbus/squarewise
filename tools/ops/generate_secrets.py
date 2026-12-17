#!/usr/bin/env python3
"""Generate cryptographically secure secrets and keys for Squarewise."""

from __future__ import annotations

import argparse
import base64
import json
import os
import secrets
import sys
from collections.abc import Sequence
from pathlib import Path
import tempfile


DEFAULT_OUTPUT_PATH = Path("infra/local/.env.generated")


def generate_secrets() -> dict[str, str]:
    """Generate high-entropy secrets for all configurable security parameters."""
    return {
        "SQUAREWISE_SECURITY_CREDENTIAL_DIGEST_SECRET": base64.b64encode(
            secrets.token_bytes(32)
        ).decode("ascii"),
        "SQUAREWISE_SECURITY_AUTH_EMAIL_ENVELOPE_KEY": base64.b64encode(
            secrets.token_bytes(32)
        ).decode("ascii"),
        "REDIS_PASSWORD": secrets.token_urlsafe(24),
        "POSTGRES_PASSWORD": secrets.token_urlsafe(24),
        "RABBITMQ_DEFAULT_PASS": secrets.token_urlsafe(24),
        "POSTGRES_REPLICATION_PASSWORD": secrets.token_urlsafe(24),
        "RABBITMQ_ERLANG_COOKIE": secrets.token_urlsafe(24),
        "KEYCLOAK_ADMIN_PASSWORD": secrets.token_urlsafe(24),
    }


def serialize_secrets(generated: dict[str, str], output_format: str) -> str:
    """Serialize generated secrets without exposing them through process output."""
    if output_format == "export":
        return "".join(f"export {key}={value}\n" for key, value in generated.items())
    if output_format == "json":
        return json.dumps(generated, indent=2) + "\n"
    return "".join(f"{key}={value}\n" for key, value in generated.items())


def write_secret_file(output_path: Path, contents: str) -> None:
    """Atomically replace an owner-readable secret file."""
    temporary_path: Path | None = None
    temporary_descriptor: int | None = None
    try:
        temporary_descriptor, temporary_name = tempfile.mkstemp(
            dir=output_path.parent,
            prefix=f".{output_path.name}.",
        )
        temporary_path = Path(temporary_name)
        os.fchmod(temporary_descriptor, 0o600)
        with os.fdopen(temporary_descriptor, "w", encoding="utf-8") as stream:
            temporary_descriptor = None
            stream.write(contents)
        os.replace(temporary_path, output_path)
        temporary_path = None
    finally:
        if temporary_descriptor is not None:
            os.close(temporary_descriptor)
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def main(arguments: Sequence[str] | None = None) -> int:
    """Write generated secrets to a restricted file and print only its path."""
    parser = argparse.ArgumentParser(
        description="Generate cryptographically secure secrets for Squarewise CI and production."
    )
    parser.add_argument(
        "--format",
        choices=("env", "export", "json"),
        default="env",
        help="File format: 'env' (KEY=VALUE), 'export' (export KEY=VALUE), or 'json'.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help=f"Secret file path (default: {DEFAULT_OUTPUT_PATH}).",
    )
    args = parser.parse_args(arguments)
    try:
        write_secret_file(args.output, serialize_secrets(generate_secrets(), args.format))
    except OSError as error:
        print(f"error: unable to write secret file {args.output}: {error}", file=sys.stderr)
        return 1

    print(args.output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
