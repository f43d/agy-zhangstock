#!/usr/bin/env python3
"""
Offline Unit & Parity Tests for agy-zhangstock Apache Ossie Certified Metric Registry.
Compatible with both `python3 -m unittest` and `pytest`.
"""

from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
TESTS_DIR = REPO_ROOT / "tests"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import validate_metrics_registry as vmr  # noqa: E402


class TestZhangstockMetricRegistry(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.registry_path = SCRIPTS_DIR / "metrics_registry.yaml"
        cls.registry = vmr.load_registry(cls.registry_path)
        cls.raw_extracted = json.loads((TESTS_DIR / "sample_raw_extracted.json").read_text(encoding="utf-8"))

    def test_ossie_structure_and_14_certified_metrics(self) -> None:
        errors = vmr.validate_ossie_structure(self.registry, expected_min_metrics=14)
        self.assertEqual(errors, [], f"Registry structure errors: {errors}")
        self.assertEqual(len(self.registry["metrics"]), 14)
        self.assertTrue(str(self.registry["version"]).startswith("0.3."))

    def test_all_14_formulas_match_verify_financials(self) -> None:
        checks, failures = vmr.verify_zhangstock_parity(self.registry, self.raw_extracted)
        self.assertEqual(len(checks), 14)
        self.assertEqual(failures, [], f"Formula parity failures: {failures}")

    def test_negative_yi_divisor_drift_is_caught(self) -> None:
        mutated = copy.deepcopy(self.registry)
        for m in mutated["metrics"]:
            if m["name"] == "unrestricted_cash":
                vmr.get_agy_extension(m)["yi_divisor"] = 1e6
        _, failures = vmr.verify_zhangstock_parity(mutated, self.raw_extracted)
        self.assertTrue(
            any("unrestricted_cash" in f for f in failures),
            f"Expected yi_divisor drift failure, got: {failures}",
        )

    def test_negative_tolerance_drift_is_caught(self) -> None:
        mutated = copy.deepcopy(self.registry)
        for m in mutated["metrics"]:
            if m["name"] == "accounting_identity_bs_balance":
                vmr.get_agy_extension(m)["min_tolerance_yuan"] = 50000.0
        _, failures = vmr.verify_zhangstock_parity(mutated, self.raw_extracted)
        self.assertTrue(
            any("accounting_identity_bs_balance" in f for f in failures),
            f"Expected tolerance drift failure, got: {failures}",
        )

    def test_parser_rejects_duplicate_keys_and_legacy_wrapper(self) -> None:
        with self.assertRaises(ValueError):
            vmr.parse_yaml_stdlib('version: "0.3.0.dev0"\nversion: "0.3.0.dev0"\n')

        bad = copy.deepcopy(self.registry)
        bad["semantic_model"] = {"name": "legacy"}
        errors = vmr.validate_ossie_structure(bad, expected_min_metrics=14)
        self.assertTrue(any("semantic_model" in e for e in errors))

    def test_cli_check_fixtures_exits_zero(self) -> None:
        rc = vmr.main(["--registry", str(self.registry_path), "--check-fixtures"])
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
