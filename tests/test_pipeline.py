#!/usr/bin/env python3
"""Automated regression tests for agy-zhangstock deterministic pipeline scripts."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / ".agents/skills/zhang-financial-analysis/scripts"
FETCH_SCRIPT = ROOT / ".agents/skills/fetch-financial-reports/scripts/fetch_reports.py"


def load_mod(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


class TestBuildReport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.br = load_mod("build_report", SCRIPTS / "build_report.py")

    def test_appendix_split_keeps_main_chapters_outside(self):
        md = (
            "## 第 1 章｜概覽\n\n內容一\n\n---\n\n"
            "## 第 2 章｜業務\n\n內容二\n\n---\n\n"
            "## 附錄 A｜明細\n\n附錄內容\n"
        )
        body = self.br.convert(md, {})
        self.assertEqual(body.count("<!--APPENDIX-->"), 1)
        main_part, app = body.split("<!--APPENDIX-->", 1)
        self.assertIn("第 2 章", main_part)
        self.assertIn("<hr/>", main_part)
        self.assertIn("附錄 A", app)
        self.assertNotIn("第 2 章", app)

    def test_horizontal_bar_chart_exported_to_notebook_md(self):
        charts = {
            "fig_hbar": {
                "title": "圖 6｜情景價",
                "height": 200,
                "tell": "現價貼近基準。",
                "source": "資料來源：測算",
                "option": {
                    "xAxis": {"type": "value"},
                    "yAxis": {"type": "category", "data": ["熊市", "基準", "牛市"]},
                    "series": [{"name": "目標價", "type": "bar", "data": [9.9, 21.4, 34.7]}],
                },
            }
        }
        md = self.br.chart_to_markdown("fig_hbar", charts)
        self.assertIn("| 熊市 | 9.9 |", md)
        self.assertIn("| 基準 | 21.4 |", md)
        self.assertIn("| 牛市 | 34.7 |", md)

    def test_chart_gates_reject_dual_y_and_bar_line_mix(self):
        dual_y = {
            "f1": {
                "height": 240,
                "option": {
                    "xAxis": {"type": "category", "data": ["2025"]},
                    "yAxis": [{"type": "value"}, {"type": "value"}],
                    "series": [{"type": "bar", "data": [1]}],
                },
            }
        }
        with self.assertRaises(SystemExit):
            self.br.chart_js(dual_y)

        mixed = {
            "f2": {
                "height": 240,
                "option": {
                    "xAxis": {"type": "category", "data": ["2025"]},
                    "yAxis": {"type": "value"},
                    "series": [
                        {"type": "bar", "data": [1]},
                        {"type": "line", "data": [2]},
                    ],
                },
            }
        }
        with self.assertRaises(SystemExit):
            self.br.chart_js(mixed)

    def test_chart_js_escapes_script_close_and_fig_missing_fails(self):
        ok = {
            "f1": {
                "height": 200,
                "option": {
                    "title": {"text": "</script><alert>"},
                    "xAxis": {"type": "category", "data": ["A"]},
                    "yAxis": {"type": "value"},
                    "series": [{"type": "bar", "data": [1]}],
                },
            }
        }
        js = self.br.chart_js(ok)
        self.assertNotIn("</script>", js)
        self.assertIn("<\\/script>", js)
        with self.assertRaises(SystemExit):
            self.br.fig_html("missing_fig", ok)

    def test_inline_sanitizes_javascript_links(self):
        safe = self.br.inline("[click](javascript:alert(1)) and [ok](https://example.com?a=\"1\")")
        self.assertNotIn("javascript:", safe)
        self.assertIn('href="https://example.com?a=&quot;1&quot;"', safe)


class TestFetchAndSlice(unittest.TestCase):
    def test_fetch_reports_classify(self):
        fr = load_mod("fetch_reports", FETCH_SCRIPT)
        self.assertEqual(fr.classify("2025年報及賬目"), "annual")
        self.assertEqual(fr.classify("2026年中期業績報告"), "interim")
        self.assertEqual(fr.classify("2026年第三季度業績公告"), "quarterly")
        self.assertIsNotNone(fr.Q1_PAT.search("2026年第一季業績公告"))

    def test_slice_ocr_pages_and_spec(self):
        so = load_mod("slice_ocr", SCRIPTS / "slice_ocr.py")
        self.assertEqual(so.parse_page_spec("3,1-2,5-6"), [1, 2, 3, 5, 6])
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "sample.md"
            p.write_text("<!-- page 1 -->\n# Title A\nfoo\n<!-- page 2 -->\n# Title B\nbar\n", encoding="utf-8")
            pages = so.split_pages(p)
            self.assertEqual(list(pages.keys()), [1, 2])
            self.assertIn("Title B", pages[2])

    def test_fetch_market_symbol_normalization(self):
        # Load only normalize_symbol without requiring yfinance in bare system python
        src = (SCRIPTS / "fetch_market.py").read_text(encoding="utf-8")
        ns = {"re": __import__("re")}
        fn_src = src.split("def normalize_symbol")[1].split("\n\ndef safe_round")[0]
        exec("def normalize_symbol" + fn_src, ns)
        norm = ns["normalize_symbol"]
        self.assertEqual(norm("00005"), "0005.HK")
        self.assertEqual(norm("HK.09988"), "9988.HK")
        self.assertEqual(norm("600519.SH"), "600519.SS")
        self.assertEqual(norm("600519"), "600519.SS")
        self.assertEqual(norm("000858"), "000858.SZ")
        self.assertEqual(norm("BARC.L"), "BARC.L")


class TestVerifyAndCheckNumbers(unittest.TestCase):
    def test_verify_financials_pass_and_fail_exit_codes(self):
        with tempfile.TemporaryDirectory() as td:
            p_ok = subprocess.run(
                [sys.executable, str(SCRIPTS / "verify_financials.py"),
                 "--input", str(ROOT / "tests/sample_raw_extracted.json"),
                 "--output", str(Path(td) / "pass.json")],
                capture_output=True, text=True,
            )
            self.assertEqual(p_ok.returncode, 0, p_ok.stderr)

            bad_in = Path(td) / "bad.json"
            bad_in.write_text(json.dumps({
                "meta": {"stock_code": "99999", "company_name": "BadCo", "unit_multiplier": 1},
                "periods": [{"period_id": "2025FY", "period_type": "FY",
                             "balance_sheet": {"total_assets": 1000000, "total_liabilities": 100000, "total_equity": 100000}}],
            }), encoding="utf-8")
            p_bad = subprocess.run(
                [sys.executable, str(SCRIPTS / "verify_financials.py"),
                 "--input", str(bad_in),
                 "--output", str(Path(td) / "fail.json")],
                capture_output=True, text=True,
            )
            self.assertEqual(p_bad.returncode, 2)

    def test_verify_financials_edge_cases(self):
        vf = load_mod("verify_financials", SCRIPTS / "verify_financials.py")
        # 1. Non-monetary notes (percentages/ratios) must NOT be scaled by unit_multiplier
        p = vf.normalize_period_units(
            {
                "period_id": "2026Q3",
                "period_type": "Q3",
                "balance_sheet": {"total_assets": 1001, "total_liabilities": 900, "total_equity": 100},
                "notes": {"nim_pct": 1.60, "parent_ltei_subsidiaries": 150},
            },
            default_multiplier=1000000.0,
        )
        self.assertEqual(p["notes"]["nim_pct"], 1.60)
        self.assertEqual(p["notes"]["parent_ltei_subsidiaries"], 150_000_000.0)
        # 2. Million-denominated 1-unit rounding passes identity gate
        checks = vf.check_identities(p)
        self.assertEqual(checks[0]["status"], "PASS")
        # 3. Non-digit period_id prefix must not crash TTM derivation
        derived = vf.derive_standalone_and_ttm([{"period_id": "FY2025Q3", "period_type": "Q3"}])
        self.assertEqual(derived["ttm"], [])

    def test_check_numbers_extracts_chart_tokens(self):
        cn = load_mod("check_numbers", SCRIPTS / "check_numbers.py")
        charts = {
            "fig1": {
                "title": "圖 1｜收入（億美元）",
                "option": {
                    "yAxis": {"type": "value", "name": "億美元"},
                    "series": [{"name": "收入", "type": "bar", "data": [100.5, {"value": 200.2}]}],
                },
            }
        }
        toks = cn.extract_chart_tokens(charts)
        self.assertEqual([t.value for t in toks], [100.5, 200.2])
        self.assertTrue(all(t.category == "amount_yi" for t in toks))


class TestSyncGdrive(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sg = load_mod("sync_gdrive", SCRIPTS / "sync_gdrive.py")

    def test_detect_company_and_period_and_collect_files(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "companies" / "00005_匯豐控股" / "reports").mkdir(parents=True)
            (root / "companies" / "00005_匯豐控股" / "reports" / "00005_FY2025.pdf").write_bytes(b"%PDF")
            (root / "workspace" / "00005").mkdir(parents=True)
            (root / "workspace" / "00005" / "00005_FY2025_ocr.md").write_text("ok", encoding="utf-8")
            (root / "output").mkdir(parents=True)
            (root / "output" / "00005_2026Q3_zhang_report.pdf").write_bytes(b"%PDF")
            (root / "output" / "00005_2026Q3_zhang_report.html").write_text("<html/>", encoding="utf-8")
            (root / "output" / "00005_滙豐控股_2026Q3_持有觀察_80分.md").write_text("# report", encoding="utf-8")

            self.assertEqual(self.sg.detect_company_name(root, "00005"), "滙豐控股")
            self.assertEqual(self.sg.detect_period(root, "00005"), "2026Q3")
            self.assertEqual(len(self.sg.collect_local_pdfs(root, "00005")), 1)
            self.assertEqual(len(self.sg.collect_local_ocr_files(root, "00005")), 1)
            self.assertEqual(len(self.sg.collect_local_deliverables(root, "00005", "2026Q3")), 3)

    def test_graceful_degradation_without_gdrive(self):
        parser = self.sg.build_parser()
        args = parser.parse_args(["--pull", "00005"])
        args.code = "00005"
        self.assertEqual(self.sg.cmd_pull(args, None), 0)
        args_strict = parser.parse_args(["--pull", "00005", "--strict"])
        args_strict.graceful = False
        args_strict.code = "00005"
        self.assertEqual(self.sg.cmd_pull(args_strict, None), 1)


if __name__ == "__main__":
    unittest.main()
