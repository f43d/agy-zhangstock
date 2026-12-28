#!/usr/bin/env python3
"""Deterministic banking & forensic derived metrics calculator for 03988.HK (Bank of China)."""

from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def pct(num: float, den: float, digits: int = 2) -> float | None:
    if den == 0 or den is None or num is None:
        return None
    return round(num / den * 100.0, digits)


def yoy(curr: float, prev: float, digits: int = 2) -> float | None:
    if prev == 0 or prev is None or curr is None:
        return None
    return round((curr - prev) / abs(prev) * 100.0, digits)


def r(val: float, digits: int = 2) -> float:
    return round(val, digits)


def main() -> None:
    raw = json.loads((BASE / "raw_extracted.json").read_text(encoding="utf-8"))
    ver = json.loads((BASE / "verified_metrics.json").read_text(encoding="utf-8"))
    mkt = json.loads((BASE / "market_quotes.json").read_text(encoding="utf-8"))

    p_map = {p["period_id"]: p for p in raw["periods"]}
    p24 = p_map["2024FY"]
    p25h1 = p_map["2025H1"]
    p25q3 = p_map["2025Q3"]
    p25 = p_map["2025FY"]
    p26h1 = p_map["2026H1"]
    p26q3 = p_map["2026Q3"]

    # 1. Line-by-line YoY growth rates (2025FY vs 2024FY, 2026H1 vs 2025H1, 2026Q3 9M vs 9M25, Q3 standalone)
    is_keys = [
        "interest_income", "interest_expense", "net_interest_income",
        "fee_income", "fee_expense", "net_fee_income",
        "net_trading_gains", "net_gains_financial_investments",
        "other_operating_income", "non_interest_income", "revenue",
        "operating_expenses", "ecl_charge", "other_asset_impairment",
        "total_impairment_losses", "operating_profit", "investment_income",
        "profit_before_tax", "tax_expense", "net_profit",
        "net_profit_parent", "minority_profit",
    ]

    def compare_is(curr_is: dict, prev_is: dict) -> dict:
        out = {}
        for k in is_keys:
            c = curr_is.get(k)
            p = prev_is.get(k)
            if c is None or p is None:
                continue
            # Use magnitudes for negative expense lines so + means expense grew
            if p < 0 and c <= 0:
                cm, pm = abs(c), abs(p)
                out[k] = {"curr": c, "prev": p, "abs_diff": c - p, "mag_yoy_pct": yoy(cm, pm)}
            else:
                out[k] = {"curr": c, "prev": p, "diff": c - p, "yoy_pct": yoy(c, p)}
        return out

    # Add non_interest_income into q3 standalone dicts
    q3_25 = dict(p25q3["notes"]["q3_standalone_reported"])
    q3_25["non_interest_income"] = q3_25["revenue"] - q3_25["net_interest_income"]
    q3_25["total_impairment_losses"] = q3_25["ecl_charge"] + q3_25["other_asset_impairment"]
    q3_26 = dict(p26q3["notes"]["q3_standalone_reported"])
    q3_26["non_interest_income"] = q3_26["revenue"] - q3_26["net_interest_income"]
    q3_26["total_impairment_losses"] = q3_26["ecl_charge"] + q3_26["other_asset_impairment"]

    yoy_tables = {
        "2025FY_vs_2024FY": compare_is(p25["income_statement"], p24["income_statement"]),
        "2026H1_vs_2025H1": compare_is(p26h1["income_statement"], p25h1["income_statement"]),
        "9M2026_vs_9M2025": compare_is(p26q3["income_statement"], p25q3["income_statement"]),
        "Q3_2026_vs_Q3_2025": compare_is(q3_26, q3_25),
    }

    # 2. Effective Tax Rate (ETR) & Q3 OP vs NP wedge decomposition
    etr = {}
    for label, d in [
        ("2024FY", p24["income_statement"]),
        ("2025FY", p25["income_statement"]),
        ("2025H1", p25h1["income_statement"]),
        ("2026H1", p26h1["income_statement"]),
        ("9M2025", p25q3["income_statement"]),
        ("9M2026", p26q3["income_statement"]),
        ("Q3_2025", q3_25),
        ("Q3_2026", q3_26),
    ]:
        etr[label] = {
            "pbt": d["profit_before_tax"],
            "tax_expense": d["tax_expense"],
            "etr_pct": pct(abs(d["tax_expense"]), d["profit_before_tax"]),
            "minority_share_of_np_pct": pct(d["minority_profit"], d["net_profit"]),
        }
    etr["q3_2026_tax_headwind_rmb_m"] = abs(q3_26["tax_expense"]) - abs(q3_25["tax_expense"])
    etr["q3_2026_etr_change_pp"] = r(etr["Q3_2026"]["etr_pct"] - etr["Q3_2025"]["etr_pct"])
    etr["9m2026_etr_change_pp"] = r(etr["9M2026"]["etr_pct"] - etr["9M2025"]["etr_pct"])

    # Tax reconciliation exempt income share (2025FY Note 10, 2026H1 Note 9)
    tax_recon = {
        "2024FY_exempt_benefit": 35737,
        "2025FY_exempt_benefit": 41395,
        "2025FY_vs_2024FY_exempt_yoy_pct": yoy(41395, 35737),
        "2025H1_exempt_benefit": 24463,
        "2026H1_exempt_benefit": 19779,
        "2026H1_vs_2025H1_exempt_diff": 19779 - 24463,
        "2026H1_vs_2025H1_exempt_yoy_pct": yoy(19779, 24463),
        "2025H1_exempt_pct_of_pbt": pct(24463, 153018),
        "2026H1_exempt_pct_of_pbt": pct(19779, 162919),
    }

    # 3. Revenue Mix & Non-Interest Quality (incl. Pass-through Precious Metals Adjustment!)
    # From 2025FY Notes 3-6 (p.190-191) and 2026H1 Notes 3-6 (p.90-91)
    def rev_mix(d: dict, label: str) -> dict:
        rev = d["revenue"]
        nii = d["net_interest_income"]
        non_ii = d["non_interest_income"]
        fee = d["net_fee_income"]
        trading = d["net_trading_gains"]
        transfer = d["net_gains_financial_investments"]
        other_op = d["other_operating_income"]
        return {
            "revenue": rev,
            "nii_share_pct": pct(nii, rev),
            "non_ii_share_pct": pct(non_ii, rev),
            "net_fee_share_pct": pct(fee, rev),
            "trading_share_pct": pct(trading, rev),
            "transfer_share_pct": pct(transfer, rev),
            "trading_plus_transfer_rmb_m": trading + transfer,
            "trading_plus_transfer_share_pct": pct(trading + transfer, rev),
            "trading_plus_transfer_pct_of_pbt": pct(trading + transfer, d["profit_before_tax"]),
            "other_op_share_pct": pct(other_op, rev),
        }

    revenue_quality = {
        "2024FY": rev_mix(p24["income_statement"], "2024FY"),
        "2025FY": rev_mix(p25["income_statement"], "2025FY"),
        "2025H1": rev_mix(p25h1["income_statement"], "2025H1"),
        "2026H1": rev_mix(p26h1["income_statement"], "2026H1"),
        "9M2025": rev_mix(p25q3["income_statement"], "9M2025"),
        "9M2026": rev_mix(p26q3["income_statement"], "9M2026"),
        "Q3_2025": rev_mix(q3_25, "Q3_2025"),
        "Q3_2026": rev_mix(q3_26, "Q3_2026"),
        "precious_metals_passthrough": {
            "2024FY": {"sales": 20115, "cost": 19739, "net_spread": 20115 - 19739, "margin_pct": pct(20115 - 19739, 20115), "sales_pct_of_rev": pct(20115, 632771)},
            "2025FY": {"sales": 30589, "cost": 30115, "net_spread": 30589 - 30115, "margin_pct": pct(30589 - 30115, 30589), "sales_pct_of_rev": pct(30589, 659866)},
            "2025H1": {"sales": 16118, "cost": 15784, "net_spread": 16118 - 15784, "margin_pct": pct(16118 - 15784, 16118), "sales_pct_of_rev": pct(16118, 329418)},
            "2026H1": {"sales": 22729, "cost": 22303, "net_spread": 22729 - 22303, "margin_pct": pct(22729 - 22303, 22729), "sales_pct_of_rev": pct(22729, 357113)},
        },
        "trading_breakdown_2026H1_vs_2025H1": {
            "fx_products": {"2026H1": 2265, "2025H1": 16259, "yoy_pct": yoy(2265, 16259)},
            "interest_rate_products": {"2026H1": 7329, "2025H1": 7846, "yoy_pct": yoy(7329, 7846)},
            "funds_and_equity": {"2026H1": 4285, "2025H1": 2923, "yoy_pct": yoy(4285, 2923)},
            "commodities": {"2026H1": 2666, "2025H1": 1160, "yoy_pct": yoy(2666, 1160)},
        },
        "transfer_gains_breakdown": {
            "2024FY": {"fvoci": 8771, "ac": 2628, "total": 11399, "ac_share_pct": pct(2628, 11399)},
            "2025FY": {"fvoci": 10002, "ac": 4665, "total": 14667, "ac_share_pct": pct(4665, 14667), "ac_yoy_pct": yoy(4665, 2628)},
            "2025H1": {"fvoci": 3639, "ac": 1202, "total": 4841, "ac_share_pct": pct(1202, 4841)},
            "2026H1": {"fvoci": 7574, "ac": 5976, "total": 13550, "ac_share_pct": pct(5976, 13550), "ac_yoy_pct": yoy(5976, 1202), "fvoci_yoy_pct": yoy(7574, 3639)},
        },
        "insurance_net_result": {
            "2024FY": {"income": 13675, "service_exp": 11015, "finance_exp": 7078, "net_ex_inv": 13675 - 11015 - 7078},
            "2025FY": {"income": 14683, "service_exp": 10861, "finance_exp": 15511, "net_ex_inv": 14683 - 10861 - 15511},
            "2025H1": {"income": 7219, "service_exp": 5069, "finance_exp": 7861, "net_ex_inv": 7219 - 5069 - 7861},
            "2026H1": {"income": 7808, "service_exp": 5426, "finance_exp": 6551, "net_ex_inv": 7808 - 5426 - 6551},
        },
        "hkfrs_ip_fv_ex_underlying_pbt": {
            "2024FY": {"ip_fv": -950, "reported_pbt": 294954, "underlying_pbt": 294954 - (-950)},
            "2025FY": {"ip_fv": -1252, "reported_pbt": 301288, "underlying_pbt": 301288 - (-1252)},
            "2025H1": {"ip_fv": -647, "reported_pbt": 153018, "underlying_pbt": 153018 - (-647)},
            "2026H1": {"ip_fv": -99, "reported_pbt": 162919, "underlying_pbt": 162919 - (-99)},
        },
        "govt_grants_pct_of_pbt": {
            "2024FY": pct(445, 294954, 3),
            "2025FY": pct(815, 301288, 3),
            "2025H1": pct(361, 153018, 3),
            "2026H1": pct(297, 162919, 3),
        },
        "cir_ex_precious_metals_est": {
            "2025FY_adj_rev": 659866 - 30115,
            "2025FY_adj_opex": 256623 - 30115,
            "2026H1_adj_rev": 357113 - 22303,
            "2026H1_adj_opex": 126678 - 22303,
        },
    }

    # 4. Balance Sheet, Funding Structure & Financial Investments (AC / FVOCI / FVTPL)
    bs_structure = {}
    for pid, p in [("2024FY", p24), ("2025FY", p25), ("2026H1", p26h1), ("2026Q3", p26q3)]:
        bs = p["balance_sheet"]
        ta = bs["total_assets"]
        tl = bs["total_liabilities"]
        f_inv = p["notes"]["financial_investments_total"]
        interbank_liab = bs["interbank_deposits"] + bs["interbank_borrowings"]
        wholesale_liab = interbank_liab + bs["due_to_central_banks"] + bs["bonds_payable"]
        bs_structure[pid] = {
            "total_assets": ta,
            "loans_net_pct_of_assets": pct(bs["customer_loans_net"], ta),
            "fin_inv_pct_of_assets": pct(f_inv, ta),
            "fvtpl_pct_of_inv": pct(bs["trading_financial_assets"], f_inv),
            "fvoci_pct_of_inv": pct(bs["other_debt_investments"], f_inv),
            "ac_pct_of_inv": pct(bs["debt_investments"], f_inv),
            "deposits_pct_of_liab": pct(bs["customer_deposits"], tl),
            "interbank_liab_rmb_m": interbank_liab,
            "interbank_liab_pct_of_liab": pct(interbank_liab, tl),
            "due_to_cb_pct_of_liab": pct(bs["due_to_central_banks"], tl),
            "bonds_payable_pct_of_liab": pct(bs["bonds_payable"], tl),
            "wholesale_liab_rmb_m": wholesale_liab,
            "wholesale_liab_pct_of_liab": pct(wholesale_liab, tl),
            "oci_parent_rmb_m": bs["other_comprehensive_income"],
            "oci_parent_pct_of_cet1_or_eq": pct(bs["other_comprehensive_income"], p["notes"]["ordinary_equity_parent"]),
            "dta_rmb_m": bs["deferred_tax_assets"],
            "dta_pct_of_ordinary_equity": pct(bs["deferred_tax_assets"], p["notes"]["ordinary_equity_parent"]),
        }

    # 9M2026 Balance sheet growth drivers
    def bs_ytd(field: str, curr_bs: dict, prev_bs: dict) -> dict:
        return {"2025FY": prev_bs[field], "2026Q3": curr_bs[field], "diff": curr_bs[field] - prev_bs[field], "ytd_pct": yoy(curr_bs[field], prev_bs[field])}

    ytd_9m26_bs = {
        k: bs_ytd(k, p26q3["balance_sheet"], p25["balance_sheet"])
        for k in [
            "total_assets", "customer_loans_net", "trading_financial_assets",
            "other_debt_investments", "debt_investments", "total_liabilities",
            "customer_deposits", "interbank_deposits", "due_to_central_banks",
            "interbank_borrowings", "bonds_payable", "other_equity_instruments",
            "other_comprehensive_income", "equity_parent", "minority_equity", "total_equity",
        ]
    }
    ytd_9m26_bs["financial_investments_total"] = {
        "2025FY": p25["notes"]["financial_investments_total"],
        "2026Q3": p26q3["notes"]["financial_investments_total"],
        "diff": p26q3["notes"]["financial_investments_total"] - p25["notes"]["financial_investments_total"],
        "ytd_pct": yoy(p26q3["notes"]["financial_investments_total"], p25["notes"]["financial_investments_total"]),
    }
    ytd_9m26_bs["gross_loans_incl_accrued"] = {
        "2025FY": p25["notes"]["gross_loans_incl_accrued"],
        "2026Q3": p26q3["notes"]["gross_loans_incl_accrued"],
        "diff": p26q3["notes"]["gross_loans_incl_accrued"] - p25["notes"]["gross_loans_incl_accrued"],
        "ytd_pct": yoy(p26q3["notes"]["gross_loans_incl_accrued"], p25["notes"]["gross_loans_incl_accrued"]),
    }
    ytd_9m26_bs["loan_to_deposit_change_check"] = {
        "2025FY_gross_ldr_pct": pct(p25["notes"]["gross_loans_incl_accrued"], p25["balance_sheet"]["customer_deposits"]),
        "2026Q3_gross_ldr_pct": pct(p26q3["notes"]["gross_loans_incl_accrued"], p26q3["balance_sheet"]["customer_deposits"]),
        "deposit_gap_vs_loan_plus_inv_ytd_rmb_m": (
            (p26q3["notes"]["gross_loans_incl_accrued"] - p25["notes"]["gross_loans_incl_accrued"])
            + (p26q3["notes"]["financial_investments_total"] - p25["notes"]["financial_investments_total"])
            - (p26q3["balance_sheet"]["customer_deposits"] - p25["balance_sheet"]["customer_deposits"])
        ),
    }

    # Hidden AC Bond Fair Value Surplus (2025FY Note 18 p.212, ex-HK listed)
    ac_fv_buffer = {
        "2024FY_carrying": 3046737 + 19035,
        "2024FY_market_value": 3280381 + 18646,
        "2024FY_unrealized_gain": (3280381 + 18646) - (3046737 + 19035),
        "2025FY_carrying": 3915810 + 18869,
        "2025FY_market_value": 4080094 + 18915,
        "2025FY_unrealized_gain": (4080094 + 18915) - (3915810 + 18869),
        "surplus_change_yoy": ((4080094 + 18915) - (3915810 + 18869)) - ((3280381 + 18646) - (3046737 + 19035)),
        "oriental_amc_bond_pct_of_ac": pct(152433, 4271083),
    }

    # 5. Asset Quality 5D & Retail/Mortgage Surge & Provision/Write-off Dynamics
    asset_quality = {
        "npl_and_buffers": {
            "2024FY": {"npl": 268781, "npl_ratio": 1.25, "allowance": 539177, "pcr": 200.60, "llr": 2.50, "sm_ratio": 1.47, "overdue_90_to_npl": 66.34, "stage2": 459510, "stage2_pct": pct(459510, 21543585)},
            "2025FY": {"npl": 288036, "npl_ratio": 1.23, "allowance": 577144, "pcr": 200.37, "llr": 2.47, "sm_ratio": 1.47, "overdue_90_to_npl": 71.78, "stage2": 512762, "stage2_pct": pct(512762, 23407514)},
            "2026H1": {"npl": 301804, "npl_ratio": 1.22, "allowance": 606174, "pcr": 200.85, "llr": 2.45, "sm_ratio": 1.44, "overdue_90_to_npl": 72.16, "stage2": 552207, "stage2_pct": pct(552207, 24695287)},
            "2026Q3": {"npl": 304110, "npl_ratio": 1.22, "allowance_implied": 602758, "pcr": 198.30, "llr_implied_incl_accrued": pct(602758, 25020222)},
        },
        "overdue_1_to_90d": {
            "2024FY": 77785,
            "2025FY": 89183,
            "2026H1": 117169,
            "2025FY_vs_2024FY_pct": yoy(89183, 77785),
            "2026H1_vs_2025FY_6m_pct": yoy(117169, 89183),
        },
        "domestic_personal_npl_surge": {
            "mortgage": {"2024FY": 25141, "2024FY_ratio": 0.61, "2025FY": 23882, "2025FY_ratio": 0.60, "2026H1": 37313, "2026H1_ratio": 0.96, "6m_diff": 37313 - 23882, "6m_pct": yoy(37313, 23882)},
            "consumer": {"2024FY": 6419, "2024FY_ratio": 1.60, "2025FY": 11225, "2025FY_ratio": 2.18, "2026H1": 12247, "2026H1_ratio": 2.11, "6m_pct": yoy(12247, 11225), "18m_pct": yoy(12247, 6419)},
            "personal_operating": {"2024FY": 16863, "2024FY_ratio": 1.78, "2025FY": 20237, "2025FY_ratio": 1.95, "2026H1": 22078, "2026H1_ratio": 2.04, "6m_pct": yoy(22078, 20237), "18m_pct": yoy(22078, 16863)},
            "credit_card": {"2024FY": 10272, "2024FY_ratio": 1.73, "2025FY": 10611, "2025FY_ratio": 2.18, "2026H1": 10636, "2026H1_ratio": 2.37, "6m_pct": yoy(10636, 10611)},
            "personal_total": {"2024FY": 58695, "2024FY_ratio": 0.97, "2025FY": 65955, "2025FY_ratio": 1.10, "2026H1": 82274, "2026H1_ratio": 1.37, "6m_diff": 82274 - 65955, "6m_pct": yoy(82274, 65955), "share_of_group_npl_2025FY_pct": 22.89, "share_of_group_npl_2026H1_pct": 27.26},
        },
        "domestic_corp_re_npl": {
            "2024FY": {"loans": 967297, "npl": 47799, "ratio": 4.94},
            "2025FY": {"loans": 966833, "npl": 60519, "ratio": 6.26},
            "2026H1": {"loans": 948470, "npl": 57866, "ratio": 6.10},
            "npl_2025_vs_2024_pct": yoy(60519, 47799),
            "npl_2026H1_vs_2025FY_pct": yoy(57866, 60519),
            "re_share_of_group_npl_2026H1_pct": 19.17,
            "re_share_of_total_loans_2026H1_pct": 3.84,
        },
        "writeoff_and_recovery_dynamics": {
            "2024FY": {
                "writeoff_transfer_out": 84611,
                "recoveries": 19344,
                "net_writeoff": 84611 - 19344,
                "loan_impairment_loss_is": 120861,
                "ecl_total_is": 102463,
                "writeoff_to_opening_npl_pct": pct(84611, 253205),
                "writeoff_to_loan_impairment_pct": pct(84611, 120861),
                "ending_allowance_ac": 538786,
            },
            "2025FY": {
                "writeoff_transfer_out": 85275,
                "recoveries": 19834,
                "net_writeoff": 85275 - 19834,
                "loan_impairment_loss_is": 107185,
                "ecl_total_is": 102004,
                "writeoff_to_opening_npl_pct": pct(85275, 268781),
                "writeoff_to_loan_impairment_pct": pct(85275, 107185),
                "ending_allowance_ac": 576723,
            },
            "2026H1": {
                "writeoff_transfer_out": 42638,
                "writeoff_annualized": 42638 * 2,
                "recoveries": 7625,
                "net_writeoff": 42638 - 7625,
                "loan_impairment_loss_is": 69702,
                "ecl_total_is": 68107,
                "writeoff_to_loan_impairment_pct": pct(42638, 69702),
                "ending_allowance_ac": 605903,
            },
            "q3_2026_allowance_change_note": {
                "h1_net_loans": 24135224,
                "q3_net_loans": 24417464,
                "q3_implied_allowance_excl_fvoci_note": 25020222 - 24417464,
                "h1_allowance_total_incl_fvoci": 606174,
                "implied_diff_h1_to_q3": (25020222 - 24417464) - 606174,
                "q3_standalone_ecl_is": 27724,
                "q3_standalone_npl_change": 304110 - 301804,
                "estimated_q3_writeoff_and_fx_drain": 27724 - ((25020222 - 24417464) - 606174),
            },
            "npl_stage_coverage_2026H1": {
                "stage1_cov_pct": pct(263362, 23816810, 2),
                "stage2_cov_pct": pct(127913, 552207, 2),
                "stage3_cov_pct": pct(214628, 301441, 2),
                "stage1_cov_2025FY_pct": pct(251069, 22603928, 2),
                "stage2_cov_2025FY_pct": pct(118651, 512762, 2),
                "stage3_cov_2025FY_pct": pct(207003, 288015, 2),
            },
            "note_is_ecl_vs_loan_ecl": {
                "2024FY_non_loan_ecl_reversal_diff": 120861 - 102463,
                "2025FY_non_loan_ecl_reversal_diff": 107185 - 102004,
                "2026H1_non_loan_ecl_reversal_diff": 69702 - 68107,
            },
            "pcr_sensitivity_to_250pct": {
                "required_allowance_at_250pct_q3": r(304110 * 2.50, 0),
                "gap_vs_q3_implied_allowance": r(304110 * 2.50 - 602758, 0),
                "gap_pct_of_2025fy_pbt": pct(304110 * 2.50 - 602758, 301288),
            },
        },
    }

    # 6. Capital Quality Scorecard (8A) & RWA Density & MOF Dilution
    cap = {}
    for pid, p in [("2024FY", p24), ("2025FY", p25), ("2026H1", p26h1)]:
        n = p["notes"]
        ta = p["balance_sheet"]["total_assets"]
        cet1_net = n["cet1_capital_net"]
        t1_net = n["tier1_capital_net"]
        tot_cap = n["total_capital_net"]
        rwa = n["rwa"]
        cap[pid] = {
            "cet1_net": cet1_net,
            "tier1_net": t1_net,
            "total_cap_net": tot_cap,
            "rwa": rwa,
            "rwa_density_pct": pct(rwa, ta),
            "cet1_ratio_pct": n["cet1_ratio_pct"],
            "tier1_ratio_pct": n["tier1_ratio_pct"],
            "total_car_pct": n["total_car_pct"],
            "at1_share_of_total_cap_pct": pct(t1_net - cet1_net, tot_cap),
            "t2_share_of_total_cap_pct": pct(tot_cap - t1_net, tot_cap),
            "at1_plus_t2_share_of_total_cap_pct": pct(tot_cap - cet1_net, tot_cap),
            "cet1_share_of_total_cap_pct": pct(cet1_net, tot_cap),
            "goodwill_plus_intangibles": n["goodwill"] + n["intangible_assets"],
            "goodwill_intang_pct_of_ord_eq": pct(n["goodwill"] + n["intangible_assets"], n["ordinary_equity_parent"]),
            "dta_pct_of_cet1_net": pct(p["balance_sheet"]["deferred_tax_assets"], cet1_net),
            "oci_in_cet1_pct": pct(p["balance_sheet"]["other_comprehensive_income"], cet1_net),
        }
    cap["rwa_growth_2025_vs_2024_pct"] = yoy(p25["notes"]["rwa"], p24["notes"]["rwa"])
    cap["rwa_growth_2026H1_vs_2025_6m_pct"] = yoy(p26h1["notes"]["rwa"], p25["notes"]["rwa"])
    cap["rwa_growth_2026H1_annualized_pct"] = r(yoy(p26h1["notes"]["rwa"], p25["notes"]["rwa"]) * 2)
    cap["assets_growth_2026H1_vs_2025_6m_pct"] = yoy(p26h1["balance_sheet"]["total_assets"], p25["balance_sheet"]["total_assets"])
    cap["cet1_2026Q3_pct"] = 12.04
    cap["tier1_2026Q3_pct"] = 13.86
    cap["total_car_2026Q3_pct"] = 18.45
    cap["oci_drain_2024_to_2026Q3"] = p26q3["balance_sheet"]["other_comprehensive_income"] - p24["balance_sheet"]["other_comprehensive_income"]
    cap["oci_drain_2025_to_2026Q3"] = p26q3["balance_sheet"]["other_comprehensive_income"] - p25["balance_sheet"]["other_comprehensive_income"]
    # Internal capital generation vs RWA growth (payout 30%->31%, ROE 8.70%)
    cap["sustainable_rwa_growth_2025_est_pct"] = r(8.94 * (1 - 0.30))
    cap["sustainable_rwa_growth_9m26_est_pct"] = r(8.70 * (1 - 0.31))
    cap["mof_dilution"] = {
        "old_shares_m": 294387.79,
        "new_shares_m": 27824.62,
        "end_shares_m": 322212.41,
        "share_count_increase_pct": pct(27824.620573, 294387.79),
        "mof_ownership_pct_post": pct(27824.620573, 322212.411814),
        "issue_price_rmb": 5.93,
        "gross_proceeds_rmb_m": 165000,
        "net_proceeds_rmb_m": 164952.66,
        "issue_pb_vs_2024_bvps_8_18": r(5.93 / 8.18, 3),
        "cet1_boost_bps_on_2025_rwa_approx": r(164952.66 / 20932851 * 10000, 1),
        "dps_2024_rmb": 0.2424,
        "dps_2025_rmb": 0.2263,
        "dps_yoy_pct": yoy(0.2263, 0.2424),
        "total_ord_div_2024_rmb_m": 71360,
        "total_ord_div_2025_rmb_m": 72917,
        "total_ord_div_yoy_pct": yoy(72917, 71360),
    }

    # 7. DuPont Decomposition (ROA x Leverage = ROE, Mandatory 8A!) & Ordinary ROE
    def dupont(np_parent: float, np_ord: float | None, avg_assets: float, avg_eq_parent: float, avg_ord_eq: float | None) -> dict:
        roa_parent = pct(np_parent, avg_assets, 3)
        lev = r(avg_assets / avg_eq_parent, 2)
        roe_parent = pct(np_parent, avg_eq_parent, 2)
        out = {
            "avg_assets": r(avg_assets, 0),
            "roa_parent_pct": roa_parent,
            "equity_multiplier_x": lev,
            "roe_parent_implied_pct": roe_parent,
            "check_roa_x_lev": r(roa_parent * lev, 2),
        }
        if np_ord is not None and avg_ord_eq is not None:
            lev_ord = r(avg_assets / avg_ord_eq, 2)
            out["avg_ordinary_equity"] = r(avg_ord_eq, 0)
            out["roa_ordinary_pct"] = pct(np_ord, avg_assets, 3)
            out["ordinary_equity_multiplier_x"] = lev_ord
            out["roe_ordinary_pct"] = pct(np_ord, avg_ord_eq, 2)
        return out

    avg_ta_25 = (p24["balance_sheet"]["total_assets"] + p25["balance_sheet"]["total_assets"]) / 2
    avg_eq_25 = (p24["balance_sheet"]["equity_parent"] + p25["balance_sheet"]["equity_parent"]) / 2
    avg_ord_25 = (p24["notes"]["ordinary_equity_parent"] + p25["notes"]["ordinary_equity_parent"]) / 2
    avg_ta_26h1 = (p25["balance_sheet"]["total_assets"] + p26h1["balance_sheet"]["total_assets"]) / 2
    avg_eq_26h1 = (p25["balance_sheet"]["equity_parent"] + p26h1["balance_sheet"]["equity_parent"]) / 2
    avg_ord_26h1 = (p25["notes"]["ordinary_equity_parent"] + p26h1["notes"]["ordinary_equity_parent"]) / 2

    dupont_summary = {
        "2025FY": dupont(
            p25["income_statement"]["net_profit_parent"],
            p25["income_statement"]["net_profit_ordinary_shareholders"],
            avg_ta_25, avg_eq_25, avg_ord_25,
        ),
        "2026H1_annualized": dupont(
            p26h1["income_statement"]["net_profit_parent"] * 2,
            p26h1["income_statement"]["net_profit_ordinary_shareholders"] * 2,
            avg_ta_26h1, avg_eq_26h1, avg_ord_26h1,
        ),
        "2025FY_reported_roaa": 0.70,
        "2025FY_reported_roe_ord": 8.94,
        "2026H1_reported_roaa": 0.67,
        "2026H1_reported_roe_ord": 8.66,
        "9M2026_reported_roaa": 0.67,
        "9M2026_reported_roe_ord": 8.70,
        "2025FY_at1_div_drag_pct_of_parent_np": pct(13834, 243021),
        "2026H1_at1_div_drag_pct_of_parent_np": pct(8269, 123594),
    }

    # 8. Segment Geography & Parent vs Subsidiaries
    segments = {
        "2025FY": {
            "domestic_pbt": 217380, "domestic_pbt_share_pct": pct(217380, 301288),
            "bochk_pbt": 45686, "bochk_pbt_share_pct": pct(45686, 301288),
            "hkmt_other_pbt": 18104, "hkmt_total_pbt": 63790, "hkmt_pbt_share_pct": pct(63790, 301288),
            "other_overseas_pbt": 20712, "other_overseas_pbt_share_pct": pct(20712, 301288),
            "total_overseas_pbt": 63790 + 20712, "total_overseas_pbt_share_pct": pct(63790 + 20712, 301288),
            "bochk_trading_gains": 27889, "domestic_trading_gains": 15735,
            "bochk_share_of_group_trading_pct": pct(27889, 52054),
            "overseas_assets_gross_pct": pct(5940576 + 2997622, 38358076),
            "elim_pbt": -594,
        },
        "2026H1": {
            "domestic_pbt": 118709, "domestic_pbt_share_pct": pct(118709, 162919),
            "bochk_pbt": 25193, "bochk_pbt_share_pct": pct(25193, 162919),
            "hkmt_other_pbt": 8674, "hkmt_total_pbt": 33867, "hkmt_pbt_share_pct": pct(33867, 162919),
            "other_overseas_pbt": 10500, "other_overseas_pbt_share_pct": pct(10500, 162919),
            "total_overseas_pbt": 33867 + 10500, "total_overseas_pbt_share_pct": pct(33867 + 10500, 162919),
            "bochk_trading_gains": 10164, "domestic_trading_gains": 4236,
            "bochk_share_of_group_trading_pct": pct(10164, 16545),
            "domestic_share_of_transfer_gains_pct": pct(12612, 13550),
            "domestic_share_of_impairment_pct": pct(64009, 68076),
            "elim_pbt": -157,
        },
        "parent_vs_group_2025FY": {
            "parent_assets": 33522122, "group_assets": 38358076, "group_to_parent_assets_x": r(38358076 / 33522122, 2),
            "parent_equity": 2724756, "group_equity_parent": 3064044, "parent_equity_pct_of_group": pct(2724756, 3064044),
            "parent_retained_earnings": 975755, "annual_ord_div_2025": 72917, "parent_re_to_ord_div_x": r(975755 / 72917, 2),
            "parent_net_profit": 215270, "group_net_profit_parent": 243021, "parent_np_pct_of_group_np": pct(215270, 243021),
            "parent_inv_in_subs": 152531, "parent_div_paid_2025": 84882,
            "sub_funding_2026H1_lent": 34433 + 273077, "sub_funding_2026H1_borrowed": 99896 + 152746,
            "sub_funding_2026H1_net_outflow": (34433 + 273077) - (99896 + 152746),
        },
    }

    # 9. Valuation, P/TBV, A/H Premium & Scenario Valuation (HKD & RMB)
    fx_hkd_per_usd = mkt["fx_rates"]["HKD=X"]
    fx_cny_per_usd = mkt["fx_rates"]["CNY=X"]
    cny_per_hkd = fx_cny_per_usd / fx_hkd_per_usd
    hkd_per_cny = fx_hkd_per_usd / fx_cny_per_usd

    shares_m = 322212.411814
    ord_eq_q3 = p26q3["notes"]["ordinary_equity_parent"]
    bvps_q3_rmb = ord_eq_q3 / shares_m
    bvps_q3_hkd = bvps_q3_rmb * hkd_per_cny
    # TBV Q3 estimate: deduct 2026H1 goodwill (2,678) + intangibles (26,868) since Q3 doesn't break them out
    gw_intang_h1 = p26h1["notes"]["goodwill"] + p26h1["notes"]["intangible_assets"]
    tbv_q3_est = ord_eq_q3 - gw_intang_h1
    tbvps_q3_rmb = tbv_q3_est / shares_m
    tbvps_q3_hkd = tbvps_q3_rmb * hkd_per_cny
    price_h = mkt["quotes"][0]["close_price"]

    # Conservative / Base / Optimistic FY2026E & P/B Valuation Scenarios (using Gordon Growth P/B = (ROE - g)/(COE - g) cross-check!)
    def ggm_pb(roe: float, coe: float, g: float) -> float:
        return r((roe - g) / (coe - g), 3)

    # Implied COE at current P/B 0.595x, ROE 8.70%, g = 3.0% -> COE = g + (ROE - g)/PB
    implied_coe_at_curr_pb = r(0.03 + (0.0870 - 0.03) / 0.595 * 100, 2)  # Oops check formula below
    implied_coe_pct = r((0.03 + (0.0870 - 0.03) / 0.595) * 100, 2)

    scenarios = {
        "bear": {
            "label": "悲觀情景（國內降息超預期＋零售按揭不良抬升＋撥備補提）",
            "target_pb": 0.45,
            "target_bvps_rmb": r(bvps_q3_rmb, 2),
            "target_price_hkd": r(0.45 * bvps_q3_hkd, 2),
            "upside_downside_pct": r((0.45 * bvps_q3_hkd / price_h - 1) * 100, 2),
            "ggm_check_pb": ggm_pb(0.075, 0.135, 0.025),
            "assumptions": "COE=13.5%, 永續ROE=7.5%, g=2.5% → GGM合理P/B=0.455x（取0.45x，回歸2024年末估值水平）",
        },
        "base": {
            "label": "基準情景（NIM企穩1.25%–1.27%＋撥備維持~200%＋派息率31%）",
            "target_pb": 0.58,
            "target_bvps_rmb": r(bvps_q3_rmb, 2),
            "target_price_hkd": r(0.58 * bvps_q3_hkd, 2),
            "upside_downside_pct": r((0.58 * bvps_q3_hkd / price_h - 1) * 100, 2),
            "ggm_check_pb": ggm_pb(0.083, 0.121, 0.03),
            "assumptions": "COE=12.1%（反映10Y美債5.03%＋約7.1%風險溢價及撥備偏薄折價），永續ROE=8.3%, g=3.0% → GGM合理P/B=0.582x（取0.58x）",
        },
        "bull": {
            "label": "樂觀情景（境內LPR企穩＋境外高息延續＋紅利估值重塑）",
            "target_pb": 0.70,
            "target_bvps_rmb": r(bvps_q3_rmb, 2),
            "target_price_hkd": r(0.70 * bvps_q3_hkd, 2),
            "upside_downside_pct": r((0.70 * bvps_q3_hkd / price_h - 1) * 100, 2),
            "ggm_check_pb": ggm_pb(0.090, 0.105, 0.03),
            "assumptions": "COE=10.5%, ROE修復至9.0%, g=3.0% → GGM=0.800x，扣除撥備偏薄折讓12.5%後取0.70x（對標農行當前0.705x）",
        },
    }

    valuation = {
        "h_share_price_hkd": price_h,
        "cny_per_hkd": r(cny_per_hkd, 5),
        "hkd_per_cny": r(hkd_per_cny, 5),
        "h_share_price_rmb": r(price_h * cny_per_hkd, 4),
        "bvps_2026Q3_rmb": r(bvps_q3_rmb, 4),
        "bvps_2026Q3_hkd": r(bvps_q3_hkd, 4),
        "pb_2026Q3_calc": r(price_h / bvps_q3_hkd, 3),
        "pb_yahoo": mkt["quotes"][0]["pb"],
        "tbv_2026Q3_est_rmb_m": tbv_q3_est,
        "gw_intang_2026H1_rmb_m": gw_intang_h1,
        "gw_intang_pct_of_ord_eq_q3": pct(gw_intang_h1, ord_eq_q3),
        "tbvps_2026Q3_est_rmb": r(tbvps_q3_rmb, 4),
        "tbvps_2026Q3_est_hkd": r(tbvps_q3_hkd, 4),
        "p_tbv_2026Q3_est": r(price_h / tbvps_q3_hkd, 3),
        "rotce_2025FY_est_pct": pct(229187, (2380894 + 2664917) / 2, 2),
        "rotce_2026H1_ann_est_pct": pct(115325 * 2, (2664917 + 2721145) / 2, 2),
        "pe_ttm_yahoo": mkt["quotes"][0]["pe_ttm"],
        "pe_forward_yahoo": mkt["quotes"][0]["pe_forward"],
        "dividend_yield_pct": mkt["quotes"][0]["dividend_yield_pct"],
        "rf_10y_pct": mkt["benchmark_rf_10y"]["yield_pct"],
        "div_spread_bps": mkt["dividend_yield_spread"]["dividend_yield_spread_bps"],
        "implied_coe_at_pb_0595_roe_870_g_30_pct": implied_coe_pct,
        "ggm_pb_at_roe870_coe11_g3": ggm_pb(0.087, 0.11, 0.03),
        "ggm_pb_at_roe815_coe11_g3": ggm_pb(0.0815, 0.11, 0.03),
        "ggm_pb_at_roe870_coe12_g3": ggm_pb(0.087, 0.12, 0.03),
        "scenarios": scenarios,
    }

    # 10. Verify 9M2026 vs FY2025E simple annualized references (labeled as reference only)
    out = {
        "meta": {
            "stock_code": "03988.HK",
            "company_name": "中國銀行股份有限公司",
            "generated_by": "workspace/03988/compute_report_metrics.py",
            "currency": "RMB (millions unless noted)",
            "as_of_date": "2026-12-28",
        },
        "yoy_income_statement": yoy_tables,
        "effective_tax_rate_and_wedge": etr,
        "tax_reconciliation_exempt": tax_recon,
        "revenue_quality": revenue_quality,
        "balance_sheet_and_funding": bs_structure,
        "ytd_9m2026_bs_changes": ytd_9m26_bs,
        "ac_bond_fair_value_buffer_2025FY": ac_fv_buffer,
        "asset_quality_5d": asset_quality,
        "capital_quality_8a": cap,
        "dupont_roe": dupont_summary,
        "segments_and_parent_sub": segments,
        "valuation_and_scenarios": valuation,
        "peer_comparison_snapshot": mkt["peer_comparison"],
    }

    target = BASE / "report_metrics.json"
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {target} ({target.stat().st_size} bytes)")
    # Print key checks
    print("9M26 NII YoY:", yoy_tables["9M2026_vs_9M2025"]["net_interest_income"]["yoy_pct"], "%")
    print("9M26 ECL YoY:", yoy_tables["9M2026_vs_9M2025"]["ecl_charge"]["mag_yoy_pct"], "%")
    print("9M26 Trading YoY:", yoy_tables["9M2026_vs_9M2025"]["net_trading_gains"]["yoy_pct"], "%")
    print("9M26 Transfer YoY:", yoy_tables["9M2026_vs_9M2025"]["net_gains_financial_investments"]["yoy_pct"], "%")
    print("Q3 2026 Tax YoY:", yoy_tables["Q3_2026_vs_Q3_2025"]["tax_expense"]["mag_yoy_pct"], "% | ETR:", etr["Q3_2025"]["etr_pct"], "->", etr["Q3_2026"]["etr_pct"])
    print("Mortgage NPL 6m:", asset_quality["domestic_personal_npl_surge"]["mortgage"]["6m_pct"], "%")
    print("AC disposal 26H1 YoY:", revenue_quality["transfer_gains_breakdown"]["2026H1"]["ac_yoy_pct"], "%")
    print("2025FY AC unrealized gain:", ac_fv_buffer["2025FY_unrealized_gain"], "vs 2024FY:", ac_fv_buffer["2024FY_unrealized_gain"])
    print("P/TBV Q3 est:", valuation["p_tbv_2026Q3_est"], "| P/B Q3 calc:", valuation["pb_2026Q3_calc"], "| Implied COE:", valuation["implied_coe_at_pb_0595_roe_870_g_30_pct"], "%")
    print("Deposit gap vs Loan+Inv YTD 9M26:", ytd_9m26_bs["loan_to_deposit_change_check"]["deposit_gap_vs_loan_plus_inv_ytd_rmb_m"])
    print("DuPont 25FY ROE parent:", dupont_summary["2025FY"]["roe_parent_implied_pct"], "ROA:", dupont_summary["2025FY"]["roa_parent_pct"], "Lev:", dupont_summary["2025FY"]["equity_multiplier_x"])
    print("DuPont 26H1 ann ROE ord:", dupont_summary["2026H1_annualized"]["roe_ordinary_pct"], "ROA:", dupont_summary["2026H1_annualized"]["roa_ordinary_pct"])
    print("Scenarios:", {k: (v["target_pb"], v["target_price_hkd"], v["upside_downside_pct"]) for k, v in scenarios.items()})


if __name__ == "__main__":
    main()
