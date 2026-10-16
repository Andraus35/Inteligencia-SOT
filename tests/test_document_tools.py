"""Required system tools cannot be silently skipped in the document suite."""

import importlib.util
from pathlib import Path
import subprocess
from unittest import mock

SPEC = importlib.util.spec_from_file_location(
    "document_tools", Path(__file__).resolve().parents[1] / "scripts/document_tools.py"
)
tools = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tools)


def test_missing_document_tools_fail_before_suite(tmp_path):
    with (
        mock.patch.object(tools, "TOOLS", {"extractor": (str(tmp_path / "absent"), "-v")}),
        mock.patch.object(tools, "DATA", {}),
    ):
        report = tools.check()
    assert report["passed"] is False
    assert "Missing required executable" in report["errors"][0]


def test_broken_document_binary_is_not_ready(tmp_path):
    binary = tmp_path / "binary"
    binary.write_text("synthetic")
    binary.chmod(0o700)
    with (
        mock.patch.object(tools, "TOOLS", {"extractor": (str(binary), "-v")}),
        mock.patch.object(tools, "DATA", {}),
        mock.patch.object(
            tools.subprocess, "run", side_effect=subprocess.TimeoutExpired("binary", 15)
        ),
    ):
        report = tools.check()
    assert report["passed"] is False and report["records"] == {}


def test_required_model_data_is_not_optional(tmp_path):
    with (
        mock.patch.object(tools, "TOOLS", {}),
        mock.patch.object(tools, "DATA", {"eng": str(tmp_path / "missing")}),
    ):
        assert tools.check()["passed"] is False
