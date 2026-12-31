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


    def test_verify_financials_attaches_market_quotes(self):
        with tempfile.TemporaryDirectory() as td:
            mq_path = Path(td) / "market_quotes.json"
            mq_path.write_text(json.dumps({
                "source": "Yahoo Finance (yfinance, public zero-auth)",
                "fetched_at_utc": "2026-12-23T10:00:00Z",
                "fx_rates": {"HKD=X": 7.78, "CNY=X": 7.25},
                "benchmark_rf_10y": {"symbol": "^TNX", "as_of_date": "2026-12-22", "yield_pct": 4.25},
                "dividend_yield_spread": {
                    "target_dividend_yield_pct": 6.50,
                    "rf_10y_pct": 4.25,
                    "dividend_yield_spread_pct": 2.25,
                    "dividend_yield_spread_bps": 225.0,
                },
                "quotes": [{"yahoo_symbol": "0005.HK", "close_price": 75.0, "dividend_yield_pct": 6.50}],
                "peer_comparison": {"target_symbol": "0005.HK", "peer_symbols": ["0011.HK"], "is_bank": True, "metrics": {}},
            }), encoding="utf-8")
            out_path = Path(td) / "verified_with_mq.json"
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS / "verify_financials.py"),
                 "--input", str(ROOT / "tests/sample_raw_extracted.json"),
                 "--output", str(out_path),
                 "--market-quotes", str(mq_path)],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            out = json.loads(out_path.read_text(encoding="utf-8"))
            self.assertIn("market_valuation", out)
            self.assertEqual(out["market_valuation"]["dividend_yield_spread"]["dividend_yield_spread_pct"], 2.25)
            self.assertTrue(out["market_valuation"]["peer_comparison"]["is_bank"])


class TestUpgradePackDeterministic(unittest.TestCase):
    def test_fetch_market_peer_percentiles_bank_gate_and_spread(self):
        fm = load_mod("fetch_market", SCRIPTS / "fetch_market.py")
        target = {
            "yahoo_symbol": "0005.HK",
            "pe_ttm": 8.0,
            "pe_forward": 7.5,
            "pb": 1.0,
            "ev_ebitda": 99.0,  # 銀行業應被強制禁用
            "dividend_yield_pct": 6.5,
            "operating_margin_pct": 42.0,
            "roe_pct": 14.0,
            "ret_1y_pct": 25.0,
        }
        peers = [
            {"yahoo_symbol": "0011.HK", "pe_ttm": 10.0, "pe_forward": 9.5, "pb": 1.1, "ev_ebitda": 12.0,
             "dividend_yield_pct": 5.5, "operating_margin_pct": 45.0, "roe_pct": 11.0, "ret_1y_pct": 10.0},
            {"yahoo_symbol": "2388.HK", "pe_ttm": 7.0, "pe_forward": 6.8, "pb": 0.8, "ev_ebitda": 10.0,
             "dividend_yield_pct": 7.0, "operating_margin_pct": 50.0, "roe_pct": 12.0, "ret_1y_pct": 15.0},
            {"yahoo_symbol": "2888.HK", "pe_ttm": 9.0, "pe_forward": 8.5, "pb": 0.9, "ev_ebitda": 11.0,
             "dividend_yield_pct": 4.0, "operating_margin_pct": 38.0, "roe_pct": 10.0, "ret_1y_pct": 30.0},
        ]
        # Bank sector: EV/EBITDA must be disabled & null
        bank_stats = fm.compute_peer_stats(target, peers, is_bank=True)
        self.assertTrue(bank_stats["metrics"]["ev_ebitda"]["disabled"])
        self.assertIsNone(bank_stats["metrics"]["ev_ebitda"]["peer_median"])
        self.assertIsNone(bank_stats["metrics"]["ev_ebitda"]["target_percentile"])

        # Peer median of [10, 7, 9] is 9.0; target 8.0 in [7, 8, 9, 10] -> percentile 33.3
        pe_m = bank_stats["metrics"]["pe_ttm"]
        self.assertEqual(pe_m["peer_median"], 9.0)
        self.assertEqual(pe_m["target_percentile"], 33.3)
        self.assertEqual(pe_m["target_vs_median_pct"], -11.11)

        # ROE: peers [11, 12, 10] -> median 11.0; target 14.0 is highest -> percentile 100.0
        roe_m = bank_stats["metrics"]["roe_pct"]
        self.assertEqual(roe_m["peer_median"], 11.0)
        self.assertEqual(roe_m["target_percentile"], 100.0)

        # General sector: EV/EBITDA enabled
        gen_stats = fm.compute_peer_stats(target, peers, is_bank=False)
        self.assertFalse(gen_stats["metrics"]["ev_ebitda"]["disabled"])
        self.assertEqual(gen_stats["metrics"]["ev_ebitda"]["peer_median"], 11.0)
        self.assertEqual(gen_stats["metrics"]["ev_ebitda"]["target_percentile"], 100.0)

        # Dividend yield spread vs 10Y Rf
        sp = fm.compute_dividend_spread(6.50, 4.25)
        self.assertEqual(sp["dividend_yield_spread_pct"], 2.25)
        self.assertEqual(sp["dividend_yield_spread_bps"], 225.0)

    def test_blind_metrics_strips_identity_and_dates(self):
        bm = load_mod("blind_metrics", SCRIPTS / "blind_metrics.py")
        sample_verified = {
            "meta": {
                "stock_code": "00005",
                "company_name": "滙豐控股",
                "market": "HKEX",
                "accounting_standard": "HKFRS",
                "industry": "銀行業",
            },
            "periods_verified": [
                {"period_id": "2024FY", "period_type": "FY", "ratios": {"gross_margin_pct": 40.5}, "red_amber_flags": ["2024FY 滙豐控股 (00005) 測試提醒"]},
                {"period_id": "2025FY", "period_type": "FY", "ratios": {"gross_margin_pct": 42.1}, "red_amber_flags": []},
                {"period_id": "2026H1", "period_type": "H1", "ratios": {"gross_margin_pct": 43.0}, "red_amber_flags": []},
            ],
            "ttm_verified": [
                {"period_id": "2026H1_TTM", "period_type": "TTM", "ratios": {"net_margin_parent_pct": 25.0}},
            ],
            "cross_period_deltas": {
                "yoy_flow_pct": {"2025FY_vs_2024FY": {"revenue": 8.5}},
                "sequential_bs_pct": {"2026H1_vs_2025FY_BS": {"total_assets": 3.2}},
            },
            "market_valuation": {
                "fetched_at_utc": "2026-12-23T10:00:00Z",
                "peer_comparison": {
                    "target_symbol": "0005.HK",
                    "peer_symbols": ["0011.HK", "2388.HK"],
                    "metrics": {"pb": {"target_value": 1.0, "peer_median": 0.95, "target_percentile": 66.7}},
                },
            },
        }
        sample_report_metrics = {
            "as_of_date": "2026-12-22",
            "note": "滙豐控股 0005.HK 2026H1 補充指標",
            "rotce_pct": 15.2,
        }
        blinded = bm.blind_payload(sample_verified, sample_report_metrics)
        dumped = json.dumps(blinded, ensure_ascii=False)

        # No identifying company name, stock code, yahoo ticker, or calendar years leaked
        for forbidden in ("00005", "0005.HK", "滙豐控股", "0011.HK", "2388.HK", "2024", "2025", "2026", "HKEX"):
            self.assertNotIn(forbidden, dumped, f"Leaked token: {forbidden}")

        # Chronological period mapping preserved
        pids = [p["period_id"] for p in blinded["periods_verified"]]
        self.assertEqual(pids, ["Period T-2", "Period T-1", "Period T"])
        self.assertEqual(blinded["ttm_verified"][0]["period_id"], "Period T_TTM")
        self.assertIn("Period T-1_vs_Period T-2", blinded["cross_period_deltas"]["yoy_flow_pct"])
        self.assertIn("Period T_vs_Period T-1_BS", blinded["cross_period_deltas"]["sequential_bs_pct"])

        # Numeric values & industry metadata intact
        self.assertEqual(blinded["meta"]["company_name"], "Company X")
        self.assertEqual(blinded["meta"]["industry"], "銀行業")
        self.assertEqual(blinded["periods_verified"][2]["ratios"]["gross_margin_pct"], 43.0)
        self.assertEqual(blinded["report_metrics_blinded"]["rotce_pct"], 15.2)
        self.assertEqual(blinded["market_valuation"]["peer_comparison"]["peer_symbols"], ["Peer 1", "Peer 2"])
        self.assertTrue(blinded["blinding_manifest"]["calendar_dates_stripped"])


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


class _FakeHTTPResponse:
    def __init__(self, body: bytes, status: int = 200, headers: dict | None = None):
        self._body = body
        self.status = status
        self.headers = headers or {"Content-Type": "application/json"}

    def read(self) -> bytes:
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


class TestPhase1DataIntegrityDrills(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dg = load_mod("data_guard", SCRIPTS / "data_guard.py")
        cls.fm = load_mod("fetch_market_p1", SCRIPTS / "fetch_market.py")

    def _chart_payload(self, sym: str, ts_epoch: int, close_val: float, quote_override: dict | None = None) -> bytes:
        quote_block = quote_override if quote_override is not None else {
            "close": [close_val],
            "high": [close_val + 1.0],
            "low": [close_val - 1.0],
        }
        doc = {
            "chart": {
                "result": [{
                    "meta": {
                        "symbol": sym,
                        "currency": "HKD",
                        "regularMarketPrice": close_val,
                        "regularMarketTime": ts_epoch,
                        "shortName": "HSBC HOLDINGS",
                    },
                    "timestamp": [ts_epoch],
                    "indicators": {"quote": [quote_block]},
                }],
                "error": None,
            }
        }
        return json.dumps(doc).encode("utf-8")

    def test_drill_a_stale_http_200_blocks_fetch_and_verifier(self):
        import datetime as dt
        from unittest import mock

        # 2026-12-30 10:00 UTC (18:00 HKT) -> HKEX expected_as_of = 2026-12-30
        # Return stale 2026-12-28 close inside an HTTP 200 payload
        stale_ts = int(dt.datetime(2026, 12, 28, 8, 0, tzinfo=dt.timezone.utc).timestamp())
        stale_bytes = self._chart_payload("0005.HK", stale_ts, 75.5)

        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            raw_dir = td_path / "raw"
            out_dir = td_path / "out"
            mq_path = out_dir / "market_quotes.json"
            argv = [
                "fetch_market.py",
                "--symbols", "00005",
                "--fx", "",
                "--rf-symbol", "",
                "--raw-dir", str(raw_dir),
                "--now-utc", "2026-12-30T10:00:00Z",
                "--output", str(mq_path),
            ]
            with mock.patch.object(self.fm, "yf", None), \
                 mock.patch.object(self.fm.urllib.request, "urlopen", return_value=_FakeHTTPResponse(stale_bytes)), \
                 mock.patch.object(sys, "argv", argv):
                with self.assertRaises(SystemExit) as ctx:
                    self.fm.main()
            self.assertEqual(ctx.exception.code, 2)

            quality_path = out_dir / "quality.json"
            manifest_path = out_dir / "manifest.json"
            self.assertTrue(quality_path.exists())
            self.assertTrue(manifest_path.exists())
            quality = json.loads(quality_path.read_text(encoding="utf-8"))
            self.assertEqual(quality["freshness"]["status"], "stale")
            self.assertEqual(quality["freshness"]["actual_as_of"], "2026-12-28")
            self.assertEqual(quality["freshness"]["expected_as_of"], "2026-12-30")

            # Downstream verify_financials.py auto-checks sibling manifest.json and exits 2 without writing output
            verified_out = out_dir / "verified_metrics.json"
            proc = subprocess.run(
                [
                    sys.executable, str(SCRIPTS / "verify_financials.py"),
                    "--input", str(ROOT / "tests/sample_raw_extracted.json"),
                    "--output", str(verified_out),
                    "--market-quotes", str(mq_path),
                ],
                capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 2, proc.stderr)
            self.assertFalse(verified_out.exists())

            # With --allow-degraded, verifier succeeds and writes output
            proc_deg = subprocess.run(
                [
                    sys.executable, str(SCRIPTS / "verify_financials.py"),
                    "--input", str(ROOT / "tests/sample_raw_extracted.json"),
                    "--output", str(verified_out),
                    "--market-quotes", str(mq_path),
                    "--allow-degraded",
                ],
                capture_output=True, text=True,
            )
            self.assertEqual(proc_deg.returncode, 0, proc_deg.stderr)
            self.assertTrue(verified_out.exists())

    def test_drill_b_renamed_close_column_and_integer_coerced_code(self):
        import datetime as dt
        from unittest import mock

        # 1. Leading-zero string code contract: reject int 5 and truncated "5" with exit 2
        with self.assertRaises(SystemExit) as ctx_int:
            self.fm.validate_zero_padded_code(5)
        self.assertEqual(ctx_int.exception.code, 2)

        with self.assertRaises(SystemExit) as ctx_str:
            self.fm.validate_zero_padded_code("5")
        self.assertEqual(ctx_str.exception.code, 2)

        self.assertEqual(self.fm.validate_zero_padded_code("00005"), "00005")
        self.assertEqual(self.fm.validate_zero_padded_code("000001"), "000001")

        # 2. Renamed 'close' column ('adjclose' instead of 'close') -> fail fast with exit 2, 0 retries
        ts = int(dt.datetime(2026, 12, 30, 8, 0, tzinfo=dt.timezone.utc).timestamp())
        drifted_bytes = self._chart_payload(
            "0005.HK", ts, 76.0, quote_override={"adjclose": [76.0], "high": [77.0], "low": [75.0]}
        )
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            mq_path = td_path / "out" / "market_quotes.json"
            argv = [
                "fetch_market.py",
                "--symbols", "00005",
                "--fx", "",
                "--rf-symbol", "",
                "--raw-dir", str(td_path / "raw"),
                "--now-utc", "2026-12-30T10:00:00Z",
                "--output", str(mq_path),
            ]
            mock_open = mock.MagicMock(side_effect=lambda *a, **kw: _FakeHTTPResponse(drifted_bytes))
            with mock.patch.object(self.fm, "yf", None), \
                 mock.patch.object(self.fm.urllib.request, "urlopen", mock_open), \
                 mock.patch.object(sys, "argv", argv):
                with self.assertRaises(SystemExit) as ctx:
                    self.fm.main()
            self.assertEqual(ctx.exception.code, 2)
            self.assertEqual(mock_open.call_count, 1)

    def test_drill_c_empty_and_html_payloads_fail_fast_zero_retries(self):
        from unittest import mock

        cases = [
            ("empty_list", b"[]", {"Content-Type": "application/json"}),
            ("html_page", b"<!DOCTYPE html><html><body>Rate Limited</body></html>", {"Content-Type": "text/html"}),
        ]
        for label, body, hdrs in cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as td:
                td_path = Path(td)
                mq_path = td_path / "out" / "market_quotes.json"
                argv = [
                    "fetch_market.py",
                    "--symbols", "00005",
                    "--fx", "",
                    "--rf-symbol", "",
                    "--raw-dir", str(td_path / "raw"),
                    "--now-utc", "2026-12-30T10:00:00Z",
                    "--output", str(mq_path),
                ]
                mock_open = mock.MagicMock(
                    side_effect=lambda *a, **kw: _FakeHTTPResponse(body, status=200, headers=hdrs)
                )
                with mock.patch.object(self.fm, "yf", None), \
                     mock.patch.object(self.fm.urllib.request, "urlopen", mock_open), \
                     mock.patch.object(sys, "argv", argv):
                    with self.assertRaises(SystemExit) as ctx:
                        self.fm.main()
                self.assertEqual(ctx.exception.code, 2)
                self.assertEqual(mock_open.call_count, 1, f"{label} must fail fast with 0 retries")

    def test_drill_d_concurrent_snapshot_reuse_dedup_and_calendar_routing(self):
        import concurrent.futures
        import datetime as dt

        # 1. Concurrent snapshot reuse under lock + secret redaction
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            raw_dir = td_path / "raw"
            lock_path = raw_dir / ".snap.lock"
            payload = b'{"ok":true,"close":[76.5]}'
            secret_url = "https://query1.finance.yahoo.com/v8/finance/chart/0005.HK?api_key=supersecret123"

            def _worker():
                with self.dg.acquire_snapshot_lock(lock_path, timeout_sec=10.0):
                    return self.dg.save_immutable_snapshot(
                        raw_dir=raw_dir,
                        as_of="2026-12-30",
                        source_name="yahoo_v8_0005.HK",
                        raw_bytes=payload,
                        http_status=200,
                        url=secret_url,
                        headers={"Authorization": "Bearer secret-tok", "Content-Type": "application/json"},
                        fetched_utc="2026-12-30T10:00:00Z",
                    )

            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
                f1 = pool.submit(_worker)
                f2 = pool.submit(_worker)
                r1, r2 = f1.result(), f2.result()

            self.assertEqual(r1["sha256"], r2["sha256"])
            self.assertEqual(sorted([r1["reused"], r2["reused"]]), [False, True])
            meta_text = (raw_dir / "2026-12-30" / "yahoo_v8_0005.HK.meta.json").read_text(encoding="utf-8")
            self.assertNotIn("supersecret123", meta_text)
            self.assertNotIn("secret-tok", meta_text)
            self.assertIn("REDACTED", meta_text)

            # 2. Dedup ledger
            ledger = td_path / "dedup.json"
            self.assertTrue(self.dg.check_and_record_dedup(ledger, "cli", "fetch_market", "2026-12-30", "stale"))
            self.assertFalse(self.dg.check_and_record_dedup(ledger, "cli", "fetch_market", "2026-12-30", "stale"))

        # 3. HKEX vs SSE calendar auto-routing
        hk_venue, hk_cal = self.fm.resolve_venue_and_calendar("00005")
        cn_venue, cn_cal = self.fm.resolve_venue_and_calendar("600519")
        sz_venue, sz_cal = self.fm.resolve_venue_and_calendar("000001.SZ")
        self.assertEqual(hk_venue, "HKEX")
        self.assertEqual(cn_venue, "SSE")
        self.assertEqual(sz_venue, "SZSE")
        self.assertTrue(hk_cal is not None and hk_cal.name == "hkex.csv" and hk_cal.exists())
        self.assertTrue(cn_cal is not None and cn_cal.name == "sse_szse_bse.csv" and cn_cal.exists())
        self.assertEqual(cn_cal, sz_cal)

        # On 2026-10-02 10:00 UTC (18:00 HKT/CST): HKEX is open, China A-share is closed for National Day Golden Week
        oct2_utc = dt.datetime(2026, 10, 2, 10, 0, tzinfo=dt.timezone.utc)
        hk_exp, hk_q = self.dg.compute_expected_as_of(oct2_utc, venue=hk_venue, calendar_path=hk_cal)
        cn_exp, cn_q = self.dg.compute_expected_as_of(oct2_utc, venue=cn_venue, calendar_path=cn_cal)
        self.assertEqual((hk_exp, hk_q), ("2026-10-02", "exchange_calendar"))
        self.assertEqual((cn_exp, cn_q), ("2026-09-30", "exchange_calendar"))

        # HKEX half-day check: 2026-12-24 (Christmas Eve) closes at 12:00 HKT (+10m buffer -> 12:10 HKT = 04:10 UTC)
        before_half = dt.datetime(2026, 12, 24, 3, 55, tzinfo=dt.timezone.utc)
        after_half = dt.datetime(2026, 12, 24, 4, 15, tzinfo=dt.timezone.utc)
        self.assertEqual(
            self.dg.compute_expected_as_of(before_half, venue="HKEX", calendar_path=hk_cal)[0],
            "2026-12-23",
        )
        self.assertEqual(
            self.dg.compute_expected_as_of(after_half, venue="HKEX", calendar_path=hk_cal)[0],
            "2026-12-24",
        )


if __name__ == "__main__":
    unittest.main()
