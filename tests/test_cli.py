# SPDX-License-Identifier: ISC
#
# ISC License
#
# Copyright (c) 2020, Timothée Mazzucotelli and contributors
#
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted, provided that the above
# copyright notice and this permission notice appear in all copies.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
# WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
# MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
# ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
# WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
# ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
# OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

"""Tests for the CLI."""

from __future__ import annotations

import json
import sys
from typing import TYPE_CHECKING

import pytest
from colorama import Fore

from dependenpy import main
from dependenpy._internal import debug

if TYPE_CHECKING:
    from pathlib import Path


def test_main() -> None:
    """Basic CLI test."""
    with pytest.raises(SystemExit) as exit:  # noqa: PT012
        main([])
        assert exit.code == 2  # ty:ignore[missing-attribute]


def test_show_help(capsys: pytest.CaptureFixture) -> None:
    """Show help.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    with pytest.raises(SystemExit):
        main(["-h"])
    captured = capsys.readouterr()
    assert "dependenpy" in captured.out


def test_show_version(capsys: pytest.CaptureFixture) -> None:
    """Show version.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    with pytest.raises(SystemExit):
        main(["-v"])
    captured = capsys.readouterr()
    assert debug._get_version() in captured.out


def test_show_debug_info(capsys: pytest.CaptureFixture) -> None:
    """Show debug information.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    with pytest.raises(SystemExit):
        main(["--debug-info"])
    captured = capsys.readouterr().out.lower()
    assert "python" in captured
    assert "system" in captured
    assert "environment" in captured
    assert "packages" in captured


@pytest.mark.parametrize("color", ["auto", "always", "never"])
@pytest.mark.parametrize("terminal", [True, False])
def test_matrix_colors(
    capsys: pytest.CaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    color: str,
    terminal: bool,
) -> None:
    """Apply the CLI color policy to stdout, including forced color in pipes."""
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.setattr(sys.stdout, "isatty", lambda: terminal)

    result = main(["internal", "--color", color])
    text = capsys.readouterr().out

    expected = color == "always" or (color == "auto" and terminal)

    assert result == 0
    assert (f"{Fore.CYAN}" in text) is expected
    assert ("\x1b[" in text) is expected


@pytest.mark.parametrize("color", ["auto", "always", "never"])
def test_matrix_colors_in_output_file(tmp_path: Path, color: str) -> None:
    """Style output files only when colors are explicitly requested."""
    output_path = tmp_path / "matrix.txt"

    result = main(["internal", "--color", color, "--output", str(output_path)])
    text = output_path.read_text(encoding="utf8")

    assert result == 0
    assert (f"{Fore.CYAN}" in text) is (color == "always")
    assert ("\x1b[" in text) is (color == "always")


@pytest.mark.parametrize("output_format", ["json", "csv"])
def test_matrix_colors_in_structured_output(capsys: pytest.CaptureFixture, output_format: str) -> None:
    """Leave CLI structured output valid even when colors are forced."""
    result = main(["internal", "--color", "always", "--format", output_format])
    text = capsys.readouterr().out

    assert result == 0
    assert "\x1b[" not in text
    if output_format == "json":
        assert "data" in json.loads(text)
    else:
        assert text.startswith("module,")
