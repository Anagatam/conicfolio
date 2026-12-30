# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Atheris coverage-guided fuzz harness for `conicfolio` public SDK payload & endpoint validation."""

from __future__ import annotations

import sys

import atheris

with atheris.instrument_imports():
    import conicfolio


def _fuzz_one_input(data: bytes) -> None:
    fdp = atheris.FuzzedDataProvider(data)
    try:
        endpoint = fdp.ConsumeUnicodeNoSurrogates(64)
        api_key = fdp.ConsumeUnicodeNoSurrogates(48)
        if endpoint.startswith("https://"):
            conicfolio.set_api_endpoint(endpoint)
        if api_key:
            conicfolio.set_api_key(api_key)
    except (ValueError, TypeError, conicfolio.ValidationError):
        return


def main() -> None:
    atheris.Setup(sys.argv, _fuzz_one_input)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
