#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小米集團－Ｗ (01810.HK) 確定性衍生指標計算腳本（零心算）
讀取:
  - workspace/01810/raw_extracted.json
  - workspace/01810/verified_metrics.json
輸出:
  - workspace/01810/report_metrics.json
所有金額預設後綴：
  - _k: 人民幣千元 (check_numbers.py 自動換算 /100000 轉為億元)
  - _m: 人民幣百萬元 (check_numbers.py 自動換算 /100 轉為億元)
  - _pct: 百分比 (%)
  - _x: 倍數 (x/倍)
  - _days: 天數 (天)
  - shares_m: 百萬股 (check_numbers.py 自動換算 /100 轉為億股)
"""
import json
from pathlib import Path
from typing import Any, Dict, Optional


def r2(v: Optional[float]) -> Optional[float]:
    return round(v, 2) if v is not None else None


def r1(v: Optional[float]) -> Optional[float]:
    return round(v, 1) if v is not None else None


def pct(num: Optional[float], den: Optional[float]) -> Optional[float]:
    if num is None or den is None or abs(den) < 1e-9:
        return None
    return round((num / den) * 100.0, 2)


def yoy(curr: Optional[float], prev: Optional[float]) -> Optional[float]:
    if curr is None or prev is None or abs(prev) < 1e-9:
        return None
    return round((curr / prev - 1.0) * 100.0, 2)


def div_x(num: Optional[float], den: Optional[float]) -> Optional[float]:
    if num is None or den is None or abs(den) < 1e-9:
        return None
    return round(num / den, 2)


# 各期分部原始數據 (源自年報 p.337 / 中報 p.79-80 / Q3公告 p.38-39, 單位: 人民幣千元)
SEGMENT_RAW_K: Dict[str, Dict[str, Dict[str, int]]] = {
    "2024FY": {
        "smartphone": {"rev_k": 191759315, "cost_k": 167505466, "gp_k": 24253849},
        "iot": {"rev_k": 104103874, "cost_k": 83011803, "gp_k": 21092071},
        "internet": {"rev_k": 34115373, "cost_k": 7968553, "gp_k": 26146820},
        "other_aiot": {"rev_k": 3174148, "cost_k": 4157041, "gp_k": -982893},
        "phone_aiot": {"rev_k": 333152710, "cost_k": 262642863, "gp_k": 70509847},
        "ev_ai": {"rev_k": 32753640, "cost_k": 26703293, "gp_k": 6050347},
        "total": {"rev_k": 365906350, "cost_k": 289346156, "gp_k": 76560194},
        "region": {"mainland_k": 212562449, "row_k": 153343901},
    },
    "2025H1": {
        "smartphone": {"rev_k": 96131961, "cost_k": 84629056, "gp_k": 11502905},
        "iot": {"rev_k": 71051387, "cost_k": 54174977, "gp_k": 16876410},
        "internet": {"rev_k": 18173844, "cost_k": 4336235, "gp_k": 13837609},
        "other_aiot": {"rev_k": 2048907, "cost_k": 2685135, "gp_k": -636228},
        "phone_aiot": {"rev_k": 187406099, "cost_k": 145825403, "gp_k": 41580696},
        "ev_ai": {"rev_k": 39843329, "cost_k": 29917157, "gp_k": 9926172},
        "total": {"rev_k": 227249428, "cost_k": 175742560, "gp_k": 51506868},
        "region": {"mainland_k": 152333838, "row_k": 74915590},
    },
    "2025Q2_standalone": {
        "smartphone": {"rev_k": 45520009, "cost_k": 40299755, "gp_k": 5220254},
        "iot": {"rev_k": 38712153, "cost_k": 29990611, "gp_k": 8721542},
        "internet": {"rev_k": 9097747, "cost_k": 2241978, "gp_k": 6855769},
        "other_aiot": {"rev_k": 1362918, "cost_k": 1680364, "gp_k": -317446},
        "phone_aiot": {"rev_k": 94692827, "cost_k": 74212708, "gp_k": 20480119},
        "ev_ai": {"rev_k": 21263264, "cost_k": 15642425, "gp_k": 5620839},
        "total": {"rev_k": 115956091, "cost_k": 89855133, "gp_k": 26100958},
        "region": {"mainland_k": 79265167, "row_k": 36690924},
    },
    "2025Q3_standalone": {
        "smartphone": {"rev_k": 45969027, "cost_k": 40873540, "gp_k": 5095487},
        "iot": {"rev_k": 27552155, "cost_k": 20957026, "gp_k": 6595129},
        "internet": {"rev_k": 9380464, "cost_k": 2169832, "gp_k": 7210632},
        "other_aiot": {"rev_k": 1209000, "cost_k": 1558088, "gp_k": -349088},
        "phone_aiot": {"rev_k": 84110646, "cost_k": 65558486, "gp_k": 18552160},
        "ev_ai": {"rev_k": 29010088, "cost_k": 21626082, "gp_k": 7384006},
        "total": {"rev_k": 113120734, "cost_k": 87184568, "gp_k": 25936166},
        "region": {"mainland_k": 73058359, "row_k": 40062375},
    },
    "2025_9M": {
        "smartphone": {"rev_k": 142100988, "cost_k": 125502596, "gp_k": 16598392},
        "iot": {"rev_k": 98603542, "cost_k": 75132003, "gp_k": 23471539},
        "internet": {"rev_k": 27554308, "cost_k": 6506067, "gp_k": 21048241},
        "other_aiot": {"rev_k": 3257907, "cost_k": 4243223, "gp_k": -985316},
        "phone_aiot": {"rev_k": 271516745, "cost_k": 211383889, "gp_k": 60132856},
        "ev_ai": {"rev_k": 68853417, "cost_k": 51543239, "gp_k": 17310178},
        "total": {"rev_k": 340370162, "cost_k": 262927128, "gp_k": 77443034},
        "region": {"mainland_k": 225392197, "row_k": 114977965},
    },
    "2025FY": {
        "smartphone": {"rev_k": 186439777, "cost_k": 166173621, "gp_k": 20266156},
        "iot": {"rev_k": 123200191, "cost_k": 94776809, "gp_k": 28423382},
        "internet": {"rev_k": 37440346, "cost_k": 8800069, "gp_k": 28640277},
        "other_aiot": {"rev_k": 4136860, "cost_k": 5424289, "gp_k": -1287429},
        "phone_aiot": {"rev_k": 351217174, "cost_k": 275174788, "gp_k": 76042386},
        "ev_ai": {"rev_k": 106069513, "cost_k": 80306052, "gp_k": 25763461},
        "total": {"rev_k": 457286687, "cost_k": 355480840, "gp_k": 101805847},
        "region": {"mainland_k": 306223141, "row_k": 151063546},
    },
    "2026H1": {
        "smartphone": {"rev_k": 86392014, "cost_k": 78316143, "gp_k": 8075871},
        "iot": {"rev_k": 55959160, "cost_k": 43471306, "gp_k": 12487854},
        "internet": {"rev_k": 18512009, "cost_k": 4363694, "gp_k": 14148315},
        "other_aiot": {"rev_k": 2439791, "cost_k": 2518646, "gp_k": -78855},
        "phone_aiot": {"rev_k": 163302974, "cost_k": 128669789, "gp_k": 34633185},
        "ev_ai": {"rev_k": 44760253, "cost_k": 35974400, "gp_k": 8785853},
        "total": {"rev_k": 208063227, "cost_k": 164644189, "gp_k": 43419038},
        "region": {"mainland_k": 129238750, "row_k": 78824477},
    },
    "2026Q2_standalone": {
        "smartphone": {"rev_k": 42118683, "cost_k": 38519459, "gp_k": 3599224},
        "iot": {"rev_k": 31278003, "cost_k": 25005885, "gp_k": 6272118},
        "internet": {"rev_k": 9043663, "cost_k": 2101452, "gp_k": 6942211},
        "other_aiot": {"rev_k": 1585424, "cost_k": 1582037, "gp_k": 3387},
        "phone_aiot": {"rev_k": 84025773, "cost_k": 67208833, "gp_k": 16816940},
        "ev_ai": {"rev_k": 24895836, "cost_k": 20103858, "gp_k": 4791978},
        "total": {"rev_k": 108921609, "cost_k": 87312691, "gp_k": 21608918},
        "region": {"mainland_k": 69667799, "row_k": 39253810},
    },
    "2026Q3_standalone": {
        "smartphone": {"rev_k": 45578632, "cost_k": 41396735, "gp_k": 4181897},
        "iot": {"rev_k": 27153274, "cost_k": 21263171, "gp_k": 5890103},
        "internet": {"rev_k": 9450235, "cost_k": 2477836, "gp_k": 6972399},
        "other_aiot": {"rev_k": 1173819, "cost_k": 1188765, "gp_k": -14946},
        "phone_aiot": {"rev_k": 83355960, "cost_k": 66326507, "gp_k": 17029453},
        "ev_ai": {"rev_k": 23883565, "cost_k": 19298511, "gp_k": 4585054},
        "total": {"rev_k": 107239525, "cost_k": 85625018, "gp_k": 21614507},
        "region": {"mainland_k": 66316853, "row_k": 40922672},
    },
    "2026_9M": {
        "smartphone": {"rev_k": 131970646, "cost_k": 119712878, "gp_k": 12257768},
        "iot": {"rev_k": 83112434, "cost_k": 64734477, "gp_k": 18377957},
        "internet": {"rev_k": 27962244, "cost_k": 6841530, "gp_k": 21120714},
        "other_aiot": {"rev_k": 3613610, "cost_k": 3707411, "gp_k": -93801},
        "phone_aiot": {"rev_k": 246658934, "cost_k": 194996296, "gp_k": 51662638},
        "ev_ai": {"rev_k": 68643818, "cost_k": 55272911, "gp_k": 13370907},
        "total": {"rev_k": 315302752, "cost_k": 250269207, "gp_k": 65033545},
        "region": {"mainland_k": 195555603, "row_k": 119747149},
    },
}

# 2025Q2 & 2026Q2 單季完整損益表 (源自 2026 中期報告 p.59，單位：人民幣千元)
REPORTED_Q2_IS_K = {
    "2025Q2_standalone": {
        "revenue_k": 115956091,
        "operating_cost_k": 89855133,
        "gross_profit_k": 26100958,
        "rd_expenses_k": 7763377,
        "selling_expenses_k": 7777971,
        "admin_expenses_k": 1627144,
        "fv_change_fvtpl_k": 3363497,
        "share_of_associates_k": 86864,
        "other_income_k": 299446,
        "other_gains_net_k": 754446,
        "operating_profit_k": 13436719,
        "finance_income_k": 1478526,
        "finance_cost_k": 512462,
        "profit_before_tax_k": 14402783,
        "income_tax_k": 2529620,
        "net_profit_k": 11873163,
        "net_profit_parent_k": 11904405,
        "minority_profit_k": -31242,
    },
    "2026Q2_standalone": {
        "revenue_k": 108921609,
        "operating_cost_k": 87312691,
        "gross_profit_k": 21608918,
        "rd_expenses_k": 9231284,
        "selling_expenses_k": 8648495,
        "admin_expenses_k": 1481686,
        "fv_change_fvtpl_k": 6457659,
        "share_of_associates_k": 42431,
        "other_income_k": 2159635,
        "other_gains_net_k": -37010,
        "operating_profit_k": 10870168,
        "finance_income_k": 1288098,
        "finance_cost_k": 592935,
        "profit_before_tax_k": 11565331,
        "income_tax_k": 2101955,
        "net_profit_k": 9463376,
        "net_profit_parent_k": 9462405,
        "minority_profit_k": 971,
        "non_ifrs_adjusted_net_profit_k": 6219073,  # Q3公告 p.25
        "sbc_expense_k": 910359,                    # Q3公告 p.25
        "ocf_m": 3842.2,                            # Q3公告 p.28
        "icf_m": 9895.8,
        "fcf_m": -2645.2,
        "capex_mda_m": 3620.5,                      # Q3公告 p.29
    },
}

# 2025Q3 & 2026Q3 單季完整損益表 (源自 2026Q3 業績公告 p.32 / p.25 / p.28，單位：人民幣千元)
REPORTED_Q3_IS_K = {
    "2025Q3_standalone": {
        "revenue_k": 113120734,
        "operating_cost_k": 87184568,
        "gross_profit_k": 25936166,
        "rd_expenses_k": 9059373,
        "selling_expenses_k": 8309653,
        "admin_expenses_k": 1848197,
        "fv_change_fvtpl_k": 5483157,
        "share_of_associates_k": 25144,
        "other_income_k": 1686642,
        "other_gains_net_k": 1196243,
        "operating_profit_k": 15110129,
        "finance_income_k": 1489776,
        "finance_cost_k": 1644260,
        "profit_before_tax_k": 14955645,
        "income_tax_k": 2698904,
        "net_profit_k": 12256741,
        "net_profit_parent_k": 12270874,
        "minority_profit_k": -14133,
        "non_ifrs_adjusted_net_profit_k": 11310900,  # p.8 摘要表 11,310.9 百萬元
    },
    "2026Q3_standalone": {
        "revenue_k": 107239525,
        "operating_cost_k": 85625018,
        "gross_profit_k": 21614507,
        "rd_expenses_k": 9242571,
        "selling_expenses_k": 8582310,
        "admin_expenses_k": 1653276,
        "fv_change_fvtpl_k": 3675238,
        "share_of_associates_k": 81357,
        "other_income_k": 589547,
        "other_gains_net_k": 89458,
        "operating_profit_k": 6571950,
        "finance_income_k": 1198601,
        "finance_cost_k": 3171198,
        "profit_before_tax_k": 4599353,
        "income_tax_k": 723097,
        "net_profit_k": 3876256,
        "net_profit_parent_k": 3875581,
        "minority_profit_k": 675,
        "non_ifrs_adjusted_net_profit_k": 4883851,   # p.25 Non-IFRS 調節表
        "sbc_expense_k": 918056,                     # p.25 Non-IFRS 調節表
        "fund_investor_fv_change_k": 3076554,        # p.25 Non-IFRS 調節表
        "ocf_m": -23034.4,                           # p.28 簡明現金流量表
        "icf_m": 21053.0,
        "fcf_m": 3260.3,
        "capex_mda_m": 3580.7,                       # p.29
    },
}


def enrich_segment(seg: Dict[str, Any]) -> Dict[str, Any]:
    total_rev = seg["total"]["rev_k"]
    out: Dict[str, Any] = {}
    for k in ("smartphone", "iot", "internet", "other_aiot", "phone_aiot", "ev_ai", "total"):
        d = seg[k]
        out[k] = {
            "rev_k": d["rev_k"],
            "cost_k": d["cost_k"],
            "gp_k": d["gp_k"],
            "gm_pct": pct(d["gp_k"], d["rev_k"]),
            "rev_share_pct": pct(d["rev_k"], total_rev),
        }
    reg = seg["region"]
    out["region"] = {
        "mainland_k": reg["mainland_k"],
        "row_k": reg["row_k"],
        "mainland_share_pct": pct(reg["mainland_k"], total_rev),
        "row_share_pct": pct(reg["row_k"], total_rev),
    }
    return out


def main() -> None:
    raw = json.loads(Path("workspace/01810/raw_extracted.json").read_text(encoding="utf-8"))
    ver = json.loads(Path("workspace/01810/verified_metrics.json").read_text(encoding="utf-8"))
    by_pid_raw = {p["period_id"]: p for p in raw["periods"]}

    # 1. 補齊衍生分部 (2025Q4_standalone = FY - 9M; 2025Q1/2026Q1 = H1 - Q2; 2026Q3_TTM = 2025FY - 2025_9M + 2026_9M)
    seg_all = dict(SEGMENT_RAW_K)

    def sub_seg(a: str, b: str) -> Dict[str, Any]:
        out: Dict[str, Any] = {}
        for k in ("smartphone", "iot", "internet", "other_aiot", "phone_aiot", "ev_ai", "total"):
            out[k] = {m: seg_all[a][k][m] - seg_all[b][k][m] for m in ("rev_k", "cost_k", "gp_k")}
        out["region"] = {m: seg_all[a]["region"][m] - seg_all[b]["region"][m] for m in ("mainland_k", "row_k")}
        return out

    def add_seg(a: str, b: str) -> Dict[str, Any]:
        out: Dict[str, Any] = {}
        for k in ("smartphone", "iot", "internet", "other_aiot", "phone_aiot", "ev_ai", "total"):
            out[k] = {m: seg_all[a][k][m] + seg_all[b][k][m] for m in ("rev_k", "cost_k", "gp_k")}
        out["region"] = {m: seg_all[a]["region"][m] + seg_all[b]["region"][m] for m in ("mainland_k", "row_k")}
        return out

    seg_all["2025Q1_standalone"] = sub_seg("2025H1", "2025Q2_standalone")
    seg_all["2025Q4_standalone"] = sub_seg("2025FY", "2025_9M")
    seg_all["2026Q1_standalone"] = sub_seg("2026H1", "2026Q2_standalone")
    seg_all["2026Q3_TTM"] = add_seg("2025Q4_standalone", "2026_9M")

    segments_enriched = {pid: enrich_segment(d) for pid, d in seg_all.items()}

    # 分部同比變動 (2026Q3 vs 2025Q3, 2026_9M vs 2025_9M, 2026H1 vs 2025H1, 2025FY vs 2024FY, 2026Q3 vs 2026Q2 環比)
    segment_deltas = {}
    for label, curr_id, prev_id in [
        ("2025FY_vs_2024FY_yoy", "2025FY", "2024FY"),
        ("2026H1_vs_2025H1_yoy", "2026H1", "2025H1"),
        ("2026Q2_vs_2025Q2_yoy", "2026Q2_standalone", "2025Q2_standalone"),
        ("2026Q3_vs_2025Q3_yoy", "2026Q3_standalone", "2025Q3_standalone"),
        ("2026_9M_vs_2025_9M_yoy", "2026_9M", "2025_9M"),
        ("2026Q3_vs_2026Q2_qoq", "2026Q3_standalone", "2026Q2_standalone"),
    ]:
        c, p = segments_enriched[curr_id], segments_enriched[prev_id]
        segment_deltas[label] = {
            k: {
                "rev_chg_pct": yoy(c[k]["rev_k"], p[k]["rev_k"]),
                "gm_chg_pp": r2(c[k]["gm_pct"] - p[k]["gm_pct"]) if (c[k]["gm_pct"] is not None and p[k]["gm_pct"] is not None) else None,
            }
            for k in ("smartphone", "iot", "internet", "phone_aiot", "ev_ai", "total")
        }

    # 2. 純經營核心利潤 (GP - R&D - S&M - G&A，不含財務收支與公允價值損益) 與單季完整損益表
    def build_is_summary(inc_k: Dict[str, Any], sbc_k: Optional[int] = None, non_ifrs_k: Optional[int] = None) -> Dict[str, Any]:
        rev = inc_k["revenue_k"]
        cost = inc_k["operating_cost_k"]
        gp = inc_k["gross_profit_k"]
        rd = inc_k["rd_expenses_k"]
        sell = inc_k["selling_expenses_k"]
        admin = inc_k["admin_expenses_k"]
        total_opex = rd + sell + admin
        pure_core = gp - total_opex
        net_fin_inc = inc_k["finance_income_k"] - inc_k["finance_cost_k"]
        core_incl_net_fin = pure_core + net_fin_inc
        op = inc_k["operating_profit_k"]
        pbt = inc_k["profit_before_tax_k"]
        np = inc_k["net_profit_k"]
        npp = inc_k["net_profit_parent_k"]
        return {
            "revenue_k": rev,
            "gross_profit_k": gp,
            "gross_margin_pct": pct(gp, rev),
            "rd_expenses_k": rd,
            "rd_ratio_pct": pct(rd, rev),
            "selling_expenses_k": sell,
            "selling_ratio_pct": pct(sell, rev),
            "admin_expenses_k": admin,
            "admin_ratio_pct": pct(admin, rev),
            "total_opex_k": total_opex,
            "opex_ratio_pct": pct(total_opex, rev),
            "pure_operating_core_profit_k": pure_core,
            "pure_operating_core_margin_pct": pct(pure_core, rev),
            "core_profit_incl_net_fin_k": core_incl_net_fin,
            "fv_change_fvtpl_k": inc_k["fv_change_fvtpl_k"],
            "share_of_associates_k": inc_k["share_of_associates_k"],
            "other_income_k": inc_k["other_income_k"],
            "other_gains_net_k": inc_k["other_gains_net_k"],
            "operating_profit_k": op,
            "operating_margin_pct": pct(op, rev),
            "pure_core_share_of_op_pct": pct(pure_core, op),
            "fv_change_share_of_op_pct": pct(inc_k["fv_change_fvtpl_k"], op),
            "finance_income_k": inc_k["finance_income_k"],
            "finance_cost_k": inc_k["finance_cost_k"],
            "net_finance_income_k": net_fin_inc,
            "profit_before_tax_k": pbt,
            "effective_tax_rate_pct": pct(inc_k["income_tax_k"], pbt),
            "net_profit_k": np,
            "net_profit_parent_k": npp,
            "net_margin_parent_pct": pct(npp, rev),
            "non_ifrs_adjusted_net_profit_k": non_ifrs_k,
            "non_ifrs_net_margin_pct": pct(non_ifrs_k, rev),
            "sbc_expense_k": sbc_k,
            "sbc_share_of_rev_pct": pct(sbc_k, rev),
            "sbc_share_of_opex_pct": pct(sbc_k, total_opex),
            "sbc_share_of_npp_pct": pct(sbc_k, npp),
        }

    def raw_to_inc_k(pid: str) -> Dict[str, Any]:
        p = by_pid_raw[pid]
        inc = p["income_statement"]
        n = p["notes"]
        return {
            "revenue_k": inc["revenue"],
            "operating_cost_k": inc["operating_cost"],
            "gross_profit_k": inc["revenue"] - inc["operating_cost"],
            "rd_expenses_k": inc["rd_expenses"],
            "selling_expenses_k": inc["selling_expenses"],
            "admin_expenses_k": inc["admin_expenses"],
            "fv_change_fvtpl_k": n["fv_change_fvtpl_k"],
            "share_of_associates_k": n["share_of_associates_k"],
            "other_income_k": inc["other_income"],
            "other_gains_net_k": n["other_gains_net_k"],
            "operating_profit_k": inc["operating_profit"],
            "finance_income_k": n["finance_income_k"],
            "finance_cost_k": n["finance_cost_total_k"],
            "profit_before_tax_k": inc["profit_before_tax"],
            "income_tax_k": inc["income_tax"],
            "net_profit_k": inc["net_profit"],
            "net_profit_parent_k": inc["net_profit_parent"],
        }

    def diff_inc_k(a: Dict[str, Any], b: Dict[str, Any]) -> Dict[str, Any]:
        return {k: a[k] - b[k] for k in a}

    def add_inc_k(a: Dict[str, Any], b: Dict[str, Any]) -> Dict[str, Any]:
        return {k: a[k] + b[k] for k in a}

    inc_2024fy = raw_to_inc_k("2024FY")
    inc_2025h1 = raw_to_inc_k("2025H1")
    inc_2025_9m = raw_to_inc_k("2025Q3")
    inc_2025fy = raw_to_inc_k("2025FY")
    inc_2026h1 = raw_to_inc_k("2026H1")
    inc_2026_9m = raw_to_inc_k("2026Q3")

    inc_2025q2 = REPORTED_Q2_IS_K["2025Q2_standalone"]
    inc_2025q1 = diff_inc_k(inc_2025h1, inc_2025q2)
    inc_2025q3 = REPORTED_Q3_IS_K["2025Q3_standalone"]
    inc_2025q4 = diff_inc_k(inc_2025fy, inc_2025_9m)

    inc_2026q2 = {k: REPORTED_Q2_IS_K["2026Q2_standalone"][k] for k in inc_2024fy}
    inc_2026q1 = diff_inc_k(inc_2026h1, inc_2026q2)
    inc_2026q3 = {k: REPORTED_Q3_IS_K["2026Q3_standalone"][k] for k in inc_2024fy}
    inc_2026q3_ttm = add_inc_k(inc_2025q4, inc_2026_9m)

    sbc_2026q1 = by_pid_raw["2026H1"]["notes"]["sbc_expense_k"] - REPORTED_Q2_IS_K["2026Q2_standalone"]["sbc_expense_k"]
    non_ifrs_2026q1 = by_pid_raw["2026H1"]["notes"]["non_ifrs_adjusted_net_profit_k"] - REPORTED_Q2_IS_K["2026Q2_standalone"]["non_ifrs_adjusted_net_profit_k"]
    non_ifrs_2025q4 = by_pid_raw["2025FY"]["notes"]["non_ifrs_adjusted_net_profit_k"] - by_pid_raw["2025Q3"]["notes"]["non_ifrs_adjusted_net_profit_k"]
    sbc_2025q4 = by_pid_raw["2025FY"]["notes"]["sbc_expense_k"] - by_pid_raw["2025Q3"]["notes"]["sbc_expense_k"]
    non_ifrs_2026q3_ttm = non_ifrs_2025q4 + by_pid_raw["2026Q3"]["notes"]["non_ifrs_adjusted_net_profit_k"]
    sbc_2026q3_ttm = sbc_2025q4 + by_pid_raw["2026Q3"]["notes"]["sbc_expense_k"]

    income_quality = {
        "2024FY": build_is_summary(inc_2024fy, by_pid_raw["2024FY"]["notes"]["sbc_expense_k"], by_pid_raw["2024FY"]["notes"]["non_ifrs_adjusted_net_profit_k"]),
        "2025H1": build_is_summary(inc_2025h1, by_pid_raw["2025H1"]["notes"]["sbc_expense_k"], by_pid_raw["2025H1"]["notes"]["non_ifrs_adjusted_net_profit_k"]),
        "2025_9M": build_is_summary(inc_2025_9m, by_pid_raw["2025Q3"]["notes"]["sbc_expense_k"], by_pid_raw["2025Q3"]["notes"]["non_ifrs_adjusted_net_profit_k"]),
        "2025FY": build_is_summary(inc_2025fy, by_pid_raw["2025FY"]["notes"]["sbc_expense_k"], by_pid_raw["2025FY"]["notes"]["non_ifrs_adjusted_net_profit_k"]),
        "2026H1": build_is_summary(inc_2026h1, by_pid_raw["2026H1"]["notes"]["sbc_expense_k"], by_pid_raw["2026H1"]["notes"]["non_ifrs_adjusted_net_profit_k"]),
        "2026_9M": build_is_summary(inc_2026_9m, by_pid_raw["2026Q3"]["notes"]["sbc_expense_k"], by_pid_raw["2026Q3"]["notes"]["non_ifrs_adjusted_net_profit_k"]),
        "2025Q1_standalone": build_is_summary(inc_2025q1, None, None),
        "2025Q2_standalone": build_is_summary(inc_2025q2, None, None),
        "2025Q3_standalone": build_is_summary(inc_2025q3, None, REPORTED_Q3_IS_K["2025Q3_standalone"]["non_ifrs_adjusted_net_profit_k"]),
        "2025Q4_standalone": build_is_summary(inc_2025q4, sbc_2025q4, non_ifrs_2025q4),
        "2026Q1_standalone": build_is_summary(inc_2026q1, sbc_2026q1, non_ifrs_2026q1),
        "2026Q2_standalone": build_is_summary(inc_2026q2, REPORTED_Q2_IS_K["2026Q2_standalone"]["sbc_expense_k"], REPORTED_Q2_IS_K["2026Q2_standalone"]["non_ifrs_adjusted_net_profit_k"]),
        "2026Q3_standalone": build_is_summary(inc_2026q3, REPORTED_Q3_IS_K["2026Q3_standalone"]["sbc_expense_k"], REPORTED_Q3_IS_K["2026Q3_standalone"]["non_ifrs_adjusted_net_profit_k"]),
        "2026Q3_TTM": build_is_summary(inc_2026q3_ttm, sbc_2026q3_ttm, non_ifrs_2026q3_ttm),
    }

    # 3. 總現金儲備拆解 vs 總有息負債與淨現金 (2024FY, 2025FY, 2026H1, 2026Q3)
    cash_and_debt = {}
    for pid in ("2024FY", "2025FY", "2026H1", "2026Q3"):
        p = by_pid_raw[pid]
        bs = p["balance_sheet"]
        n = p["notes"]
        cce_k = bs["monetary_funds"] - bs["restricted_cash"]
        restr_k = bs["restricted_cash"]
        td_curr_k = bs["term_bank_deposits_current"]
        td_nc_k = bs["term_bank_deposits_non_current"]
        st_fvtpl_k = bs["trading_financial_assets"]  # 2024FY 含短期FVOCI
        # 注意 bs.debt_investments 已包含定存 + 攤餘成本，所以拆出純攤餘成本投資
        amort_k = bs["debt_investments"] - td_curr_k - td_nc_k
        lt_wm_k = n["fvtpl_lt_breakdown_k"]["wealth_management"] if "fvtpl_lt_breakdown_k" in n else 0
        # 小米官方「現金儲備」口徑：CCE + 受限現金 + 定存(流+非流) + 短期FVTPL/FVOCI + 攤餘成本(流+非流) + 長期理財投資
        # 注：2024FY 長期理財投資為 10,339,549 千元 (年報 p.368 Note 19)
        if pid == "2024FY":
            lt_wm_k = 10339549
        bs_broad_cash_and_wm_k = cce_k + restr_k + td_curr_k + td_nc_k + st_fvtpl_k + amort_k + lt_wm_k
        mda_reported_yi = n.get("cash_reserve_reported_yi")
        mda_reported_k = int(round(mda_reported_yi * 100000)) if mda_reported_yi is not None else None

        # 有息負債 (不含租賃 vs 含租賃 vs 含基金投資者負債)
        borrowings_st_k = bs["short_term_borrowings"]
        borrowings_lt_k = bs["long_term_borrowings"] + bs["bonds_payable"]
        borrowings_total_k = borrowings_st_k + borrowings_lt_k
        lease_curr_k = bs.get("non_current_liab_due_1y")
        lease_nc_k = bs.get("lease_liabilities")
        lease_total_k = (lease_curr_k + lease_nc_k) if (lease_curr_k is not None and lease_nc_k is not None) else None
        ibd_incl_lease_k = (borrowings_total_k + lease_total_k) if lease_total_k is not None else None
        investor_liab_k = n.get("investor_liabilities_k")  # 僅年報完整披露流+非流

        cash_and_debt[pid] = {
            "cash_and_equivalents_k": cce_k,
            "restricted_cash_k": restr_k,
            "term_deposits_current_k": td_curr_k,
            "term_deposits_non_current_k": td_nc_k,
            "short_term_investments_fvtpl_fvoci_k": st_fvtpl_k,
            "amortized_cost_investments_k": amort_k,
            "long_term_wealth_management_k": lt_wm_k,
            "bs_broad_cash_and_wm_k": bs_broad_cash_and_wm_k,
            "bs_broad_cash_to_assets_pct": pct(bs_broad_cash_and_wm_k, bs["total_assets"]),
            "mda_reported_cash_reserve_k": mda_reported_k,
            "mda_reported_cash_reserve_to_assets_pct": pct(mda_reported_k, bs["total_assets"]),
            "cash_reserve_caliber_diff_k": (bs_broad_cash_and_wm_k - mda_reported_k) if mda_reported_k is not None else None,
            "borrowings_st_k": borrowings_st_k,
            "borrowings_lt_k": borrowings_lt_k,
            "borrowings_total_k": borrowings_total_k,
            "lease_liabilities_total_k": lease_total_k,
            "ibd_incl_lease_k": ibd_incl_lease_k,
            "investor_liabilities_k": investor_liab_k,
            "net_cash_bs_broad_ex_lease_k": bs_broad_cash_and_wm_k - borrowings_total_k,
            "net_cash_bs_broad_incl_lease_k": (bs_broad_cash_and_wm_k - ibd_incl_lease_k) if ibd_incl_lease_k is not None else None,
            "net_cash_mda_ex_lease_k": (mda_reported_k - borrowings_total_k) if mda_reported_k is not None else None,
            "narrow_net_cash_ex_lease_k": cce_k - borrowings_total_k,
            "india_restricted_cash_k": n["india_restricted_cash_k"],
            "india_share_of_restricted_pct": pct(n["india_restricted_cash_k"], restr_k),
        }

    # 4. 資產負債表張氏戰略重構 (四大模組佔總資產%)
    bs_restructure = {}
    for pid in ("2024FY", "2025FY", "2026H1", "2026Q3"):
        p = by_pid_raw[pid]
        bs = p["balance_sheet"]
        n = p["notes"]
        ta = bs["total_assets"]
        cash_res_k = cash_and_debt[pid]["bs_broad_cash_and_wm_k"]
        # 戰略股權與基金投資 = 長期FVTPL(不含理財) + 按權益法入賬之聯營投資
        lt_wm_k = cash_and_debt[pid]["long_term_wealth_management_k"]
        strat_inv_k = (bs["other_non_current_financial_assets"] - lt_wm_k) + bs["long_term_equity_investments"]
        goodwill_k = bs["goodwill"]
        # 純經營性資產 = 總資產 - 小米現金儲備 - 戰略股權及基金投資 - 商譽
        pure_op_assets_k = ta - cash_res_k - strat_inv_k - goodwill_k
        working_cap_assets_k = bs["inventory"] + bs["accounts_receivable"] + bs.get("receivables_financing", 0) + bs["other_receivables"] + bs["loan_receivables"]
        lt_op_assets_k = pure_op_assets_k - working_cap_assets_k

        # 負債端重構：上下游經營性負債 (貿易應付 + 客戶預付款) vs 有息負債 vs 其他經營/應計/撥備
        op_liab_upstream_k = bs["accounts_payable"] + bs["contract_liabilities"]
        eq_parent_k = bs["equity_parent"]

        bs_restructure[pid] = {
            "total_assets_k": ta,
            "cash_reserve_k": cash_res_k,
            "cash_reserve_pct": pct(cash_res_k, ta),
            "strategic_investments_k": strat_inv_k,
            "strategic_investments_pct": pct(strat_inv_k, ta),
            "pure_operating_assets_k": pure_op_assets_k,
            "pure_operating_assets_pct": pct(pure_op_assets_k, ta),
            "working_capital_assets_k": working_cap_assets_k,
            "long_term_operating_assets_k": lt_op_assets_k,
            "goodwill_k": goodwill_k,
            "goodwill_pct": pct(goodwill_k, ta),
            "inventory_pct": pct(bs["inventory"], ta),
            "accounts_receivable_pct": pct(bs["accounts_receivable"], ta),
            "other_receivables_pct": pct(bs["other_receivables"], ta),
            "accounts_payable_k": bs["accounts_payable"],
            "contract_liabilities_k": bs["contract_liabilities"],
            "op_liab_upstream_k": op_liab_upstream_k,
            "op_liab_upstream_pct": pct(op_liab_upstream_k, ta),
            "net_working_capital_trade_k": bs["accounts_payable"] + bs["contract_liabilities"] - bs["inventory"] - bs["accounts_receivable"],
            "equity_parent_k": eq_parent_k,
            "equity_to_assets_pct": pct(bs["total_equity"], ta),
        }

    # 5. 營運資金週轉天數 (存貨/應收/應付周轉天數與 CCC)
    def calc_turnover(days_in_period: int, avg_inv_k: float, avg_ar_k: float, avg_ap_k: float, rev_k: float, cogs_k: float) -> Dict[str, float]:
        dio = round(avg_inv_k / cogs_k * days_in_period, 1)
        dso = round(avg_ar_k / rev_k * days_in_period, 1)
        dpo = round(avg_ap_k / cogs_k * days_in_period, 1)
        ccc = round(dio + dso - dpo, 1)
        return {"dio_days": dio, "dso_days": dso, "dpo_days": dpo, "ccc_days": ccc}

    bs_24 = by_pid_raw["2024FY"]["balance_sheet"]
    bs_25 = by_pid_raw["2025FY"]["balance_sheet"]
    bs_26h1 = by_pid_raw["2026H1"]["balance_sheet"]
    bs_26q3 = by_pid_raw["2026Q3"]["balance_sheet"]

    working_capital_days = {
        "2024FY_ending": calc_turnover(365, bs_24["inventory"], bs_24["accounts_receivable"], bs_24["accounts_payable"], inc_2024fy["revenue_k"], inc_2024fy["operating_cost_k"]),
        "2025FY_avg": calc_turnover(
            365,
            (bs_24["inventory"] + bs_25["inventory"]) / 2.0,
            (bs_24["accounts_receivable"] + bs_25["accounts_receivable"]) / 2.0,
            (bs_24["accounts_payable"] + bs_25["accounts_payable"]) / 2.0,
            inc_2025fy["revenue_k"],
            inc_2025fy["operating_cost_k"],
        ),
        "2026H1_avg": calc_turnover(
            181,
            (bs_25["inventory"] + bs_26h1["inventory"]) / 2.0,
            (bs_25["accounts_receivable"] + bs_26h1["accounts_receivable"]) / 2.0,
            (bs_25["accounts_payable"] + bs_26h1["accounts_payable"]) / 2.0,
            inc_2026h1["revenue_k"],
            inc_2026h1["operating_cost_k"],
        ),
        "2026_9M_avg": calc_turnover(
            273,
            (bs_25["inventory"] + bs_26q3["inventory"]) / 2.0,
            (bs_25["accounts_receivable"] + bs_26q3["accounts_receivable"]) / 2.0,
            (bs_25["accounts_payable"] + bs_26q3["accounts_payable"]) / 2.0,
            inc_2026_9m["revenue_k"],
            inc_2026_9m["operating_cost_k"],
        ),
        "2026Q3_standalone_avg": calc_turnover(
            92,
            (bs_26h1["inventory"] + bs_26q3["inventory"]) / 2.0,
            (bs_26h1["accounts_receivable"] + bs_26q3["accounts_receivable"]) / 2.0,
            (bs_26h1["accounts_payable"] + bs_26q3["accounts_payable"]) / 2.0,
            inc_2026q3["revenue_k"],
            inc_2026q3["operating_cost_k"],
        ),
    }

    # 6. 存貨結構與安全墊計算 (原材料 vs 製成品比例，以及產成品佔比變化)
    inventory_analysis = {}
    for pid in ("2024FY", "2025FY", "2026H1", "2026Q3"):
        p = by_pid_raw[pid]
        br = p["notes"]["inventory_breakdown"]
        gross_inv = sum(v for k, v in br.items() if k != "減值撥備")
        prov = abs(br["減值撥備"])
        net_inv = p["balance_sheet"]["inventory"]
        seg_inv = p["notes"].get("inventory_by_segment_k", {})
        inventory_analysis[pid] = {
            "raw_materials_k": br["原材料"],
            "raw_materials_share_pct": pct(br["原材料"], gross_inv),
            "finished_goods_k": br["製成品"],
            "finished_goods_share_pct": pct(br["製成品"], gross_inv),
            "wip_k": br["在製品"],
            "spare_parts_k": br["備品備件"],
            "gross_inventory_k": gross_inv,
            "impairment_provision_k": prov,
            "impairment_coverage_pct": pct(prov, gross_inv),
            "net_inventory_k": net_inv,
            "ev_segment_inventory_k": seg_inv.get("新能源汽車及AI等創新業務") or seg_inv.get("智能電動汽車及AI等創新業務"),
            "phone_aiot_inventory_k": seg_inv.get("手機×AIoT"),
        }

    # 7. 汽車業務營運與盈利追蹤
    ev_metrics = {
        "2024FY": {
            "deliveries": 136854,
            "ev_vehicle_rev_m": 32100.0,
            "ev_asp_yuan": 234479,
            "segment_rev_k": seg_all["2024FY"]["ev_ai"]["rev_k"],
            "segment_gm_pct": segments_enriched["2024FY"]["ev_ai"]["gm_pct"],
            "segment_opex_m": 13200.0,  # FY2025年報 p.26
        },
        "2025H1": {
            "deliveries": 157171,
            "ev_vehicle_rev_m": 38700.0,
            "ev_asp_yuan": 246247,
            "segment_rev_k": seg_all["2025H1"]["ev_ai"]["rev_k"],
            "segment_gm_pct": segments_enriched["2025H1"]["ev_ai"]["gm_pct"],
            "segment_opex_m": 10700.0,  # 2026中報 p.25
        },
        "2025Q3_standalone": {
            "ev_vehicle_rev_m": 28300.0,  # 2026Q3公告 p.10
            "segment_rev_k": seg_all["2025Q3_standalone"]["ev_ai"]["rev_k"],
            "segment_gm_pct": segments_enriched["2025Q3_standalone"]["ev_ai"]["gm_pct"],
            "segment_opex_m": 6700.0,  # 2026Q3公告 p.14
        },
        "2025FY": {
            "deliveries": 411082,
            "ev_vehicle_rev_m": 103300.0,  # FY2025年報 p.22
            "ev_asp_yuan": 251171,
            "segment_rev_k": seg_all["2025FY"]["ev_ai"]["rev_k"],
            "segment_gm_pct": segments_enriched["2025FY"]["ev_ai"]["gm_pct"],
            "segment_opex_m": 24800.0,  # FY2025年報 p.26 (含SBC 16億)
        },
        "2026H1": {
            "deliveries": 185055,
            "ev_vehicle_rev_m": 42900.0,  # 2026中報 p.15/21
            "ev_asp_yuan": 231848,
            "segment_rev_k": seg_all["2026H1"]["ev_ai"]["rev_k"],
            "segment_gm_pct": segments_enriched["2026H1"]["ev_ai"]["gm_pct"],
            "segment_opex_m": 14500.0,  # 2026中報 p.25
            "segment_op_loss_m": -5700.0,  # 2026中報 p.15
        },
        "2026Q2_standalone": {
            "ev_vehicle_rev_m": 23900.0,  # 2026Q3公告 p.19
            "segment_rev_k": seg_all["2026Q2_standalone"]["ev_ai"]["rev_k"],
            "segment_gm_pct": segments_enriched["2026Q2_standalone"]["ev_ai"]["gm_pct"],
            "segment_opex_m": 7400.0,  # 2026Q3公告 p.23
        },
        "2026Q3_standalone": {
            "deliveries": 100975,       # 2026Q3公告 p.2/6
            "ev_vehicle_rev_m": 22700.0,  # 2026Q3公告 p.6/10/19
            "ev_asp_implied_yuan": round(22700000000 / 100975),
            "segment_rev_k": seg_all["2026Q3_standalone"]["ev_ai"]["rev_k"],
            "segment_gm_pct": segments_enriched["2026Q3_standalone"]["ev_ai"]["gm_pct"],
            "segment_opex_m": 8000.0,   # 2026Q3公告 p.14/23
            "segment_op_loss_m": -3400.0,  # 2026Q3公告 p.6
        },
        "2026_9M": {
            "deliveries": 185055 + 100975,
            "ev_vehicle_rev_m": 42900.0 + 22700.0,
            "segment_rev_k": seg_all["2026_9M"]["ev_ai"]["rev_k"],
            "segment_gm_pct": segments_enriched["2026_9M"]["ev_ai"]["gm_pct"],
            "segment_opex_m": 14500.0 + 8000.0,
            "segment_op_loss_m": -5700.0 + (-3400.0),
        },
    }

    # 8. 股份回購、SBC 與稀釋股本追蹤 (8K-A14 所需)
    sbc_and_buyback = {
        "2025FY_shares_end_m": round(26047235 / 1000.0, 2),
        "2025FY_class_a_m": round(4511553144 / 1e6, 2),
        "2025FY_class_b_m": round(21535682134 / 1e6, 2),
        "2025FY_class_a_voting_pct": round((4511553144 * 10) / (4511553144 * 10 + 21535682134) * 100.0, 2),
        "2026H1_shares_end_m": round(25785369 / 1000.0, 2),
        "2026H1_class_a_m": round(4443616133 / 1e6, 2),
        "2026H1_class_b_m": round(21341753161 / 1e6, 2),
        "2026H1_class_a_voting_pct": round((4443616133 * 10) / (4443616133 * 10 + 21341753161) * 100.0, 2),
        "2026Q3_weighted_basic_shares_m": round(25637408 / 1000.0, 2),
        "2026Q3_weighted_diluted_shares_m": round(26178124 / 1000.0, 2),
        "2026_9M_to_lpd_buyback_shares_m": round(431540000 / 1e6, 2),  # Q3公告 p.45 截至2026.11.19
        "2026_9M_to_lpd_buyback_hkd_m": round(13106128202 / 1e6, 2),
        "2026H1_buyback_cash_paid_k": 9685177,                         # 中報 p.66
        "2025FY_buyback_cash_paid_k": 6172545,                         # 年報 p.279
        "2025FY_placing_proceeds_k": 39225991,                         # 年報 p.279
        "2026H1_unvested_rsu_options_m": round((129502497 + 115700000 + 131910593 + 422764187) / 1e6, 2),
        "2026H1_hk_plan_options_m": round(461178340 / 1e6, 2),
    }

    # 9. 單季/跨期現金流與自由現金流補充 (含 Q3 公告 p.28 單季CF 與 9M/H1/FY)
    cash_flow_detail = {
        "2024FY": {
            "ocf_k": 39295499, "icf_k": -35386391, "fcf_k": -3998976,
            "capex_cash_k": 7297307, "free_cash_flow_k": 39295499 - 7297307,
            "capex_mda_m": 10480.2,
        },
        "2025H1": {
            "ocf_k": 28054740, "icf_k": -60128639, "fcf_k": 34434304,
            "capex_cash_k": 5085940, "free_cash_flow_k": 28054740 - 5085940,
            "capex_mda_m": 7597.5,
        },
        "2025_9M": {
            "ocf_k": 33528360, "icf_k": -62221104, "fcf_k": 30518153,
        },
        "2025Q3_standalone": {
            "ocf_k": 33528360 - 28054740,
            "icf_k": -62221104 - (-60128639),
            "fcf_k": 30518153 - 34434304,
        },
        "2025Q4_standalone": {
            "ocf_k": 34142377 - 33528360,
            "icf_k": -71678727 - (-62221104),
            "fcf_k": 30765864 - 30518153,
        },
        "2025FY": {
            "ocf_k": 34142377, "icf_k": -71678727, "fcf_k": 30765864,
            "capex_cash_k": 12769155, "free_cash_flow_k": 34142377 - 12769155,
            "capex_mda_m": 18157.0,
        },
        "2026H1": {
            "ocf_k": 2050234, "icf_k": 18222664, "fcf_k": -9704493,
            "capex_cash_k": 3773539, "free_cash_flow_k": 2050234 - 3773539,
            "capex_mda_m": 6894.6,
        },
        "2026Q2_standalone": {
            "ocf_m": 3842.2, "icf_m": 9895.8, "fcf_m": -2645.2,
            "capex_mda_m": 3620.5,
        },
        "2026Q1_standalone_implied_from_h1_minus_q2_m": {
            "ocf_m": round(2050.234 - 3842.2, 1),
            "icf_m": round(18222.664 - 9895.8, 1),
            "fcf_m": round(-9704.493 - (-2645.2), 1),
            "capex_mda_m": round(6894.6 - 3620.5, 1),
        },
        "2026Q3_standalone": {
            "ocf_k": -20984274 - 2050234,
            "icf_k": 39275688 - 18222664,
            "fcf_k": -6444157 - (-9704493),
            "ocf_reported_m": -23034.4, "icf_reported_m": 21053.0, "fcf_reported_m": 3260.3,
            "capex_mda_m": 3580.7,
        },
        "2026_9M": {
            "ocf_k": -20984274, "icf_k": 39275688, "fcf_k": -6444157,
            "capex_mda_m": round(6894.6 + 3580.7, 1),
        },
        "2026Q3_TTM": {
            "ocf_k": 34142377 - 33528360 + (-20984274),
            "icf_k": -71678727 - (-62221104) + 39275688,
            "fcf_k": 30765864 - 30518153 + (-6444157),
        },
    }

    # 10. 五年財務摘要 (2021-2025, 源自 2025 年報 p.8)
    five_year = {
        "2021": {"revenue_k": 328309145, "gp_k": 58260941, "op_k": 26028664, "npp_k": 19339321, "non_ifrs_np_k": 22039474, "ta_k": 292891870, "eq_parent_k": 137212906},
        "2022": {"revenue_k": 280044016, "gp_k": 47577190, "op_k": 2816498, "npp_k": 2474030, "non_ifrs_np_k": 8518007, "ta_k": 273507211, "eq_parent_k": 143658458},
        "2023": {"revenue_k": 270970141, "gp_k": 57476239, "op_k": 20008670, "npp_k": 17475173, "non_ifrs_np_k": 19272754, "ta_k": 324247439, "eq_parent_k": 163995489},
        "2024": {"revenue_k": 365906350, "gp_k": 76560194, "op_k": 24502896, "npp_k": 23658126, "non_ifrs_np_k": 27234531, "ta_k": 403155289, "eq_parent_k": 188737777},
        "2025": {"revenue_k": 457286687, "gp_k": 101805847, "op_k": 47900920, "npp_k": 41643389, "non_ifrs_np_k": 39166303, "ta_k": 508095967, "eq_parent_k": 266218661},
    }
    for yr, d in five_year.items():
        d["gm_pct"] = pct(d["gp_k"], d["revenue_k"])
        d["op_margin_pct"] = pct(d["op_k"], d["revenue_k"])
        d["net_margin_parent_pct"] = pct(d["npp_k"], d["revenue_k"])
        d["non_ifrs_margin_pct"] = pct(d["non_ifrs_np_k"], d["revenue_k"])

    # 11. 母公司 vs 合併對比指標
    p24 = by_pid_raw["2024FY"]["parent_balance_sheet"]
    p25 = by_pid_raw["2025FY"]["parent_balance_sheet"]
    parent_analysis = {
        "2024FY": {
            "parent_total_assets_k": p24["total_assets"],
            "parent_cash_k": p24["monetary_funds"],
            "parent_prepay_other_rec_k": p24["prepayments_and_other_receivables"],
            "parent_subsidiaries_inv_k": p24["investments_in_subsidiaries"],
            "parent_equity_k": p24["total_equity"],
            "parent_liabilities_k": p24["total_liabilities"],
            "parent_net_profit_k": -298913,
            "cons_to_parent_assets_x": div_x(bs_24["total_assets"], p24["total_assets"]),
            "parent_cash_share_pct": pct(p24["monetary_funds"], bs_24["monetary_funds"]),
            "control_leverage_x": div_x(bs_24["total_assets"] - p24["total_assets"] + p24["investments_in_subsidiaries"], p24["investments_in_subsidiaries"]),
        },
        "2025FY": {
            "parent_total_assets_k": p25["total_assets"],
            "parent_cash_k": p25["monetary_funds"],
            "parent_prepay_other_rec_k": p25["prepayments_and_other_receivables"],
            "parent_subsidiaries_inv_k": p25["investments_in_subsidiaries"],
            "parent_equity_k": p25["total_equity"],
            "parent_liabilities_k": p25["total_liabilities"],
            "parent_net_profit_k": 340432,
            "cons_to_parent_assets_x": div_x(bs_25["total_assets"], p25["total_assets"]),
            "parent_cash_share_pct": pct(p25["monetary_funds"], bs_25["monetary_funds"]),
            "control_leverage_x": div_x(bs_25["total_assets"] - p25["total_assets"] + p25["investments_in_subsidiaries"], p25["investments_in_subsidiaries"]),
        },
    }

    report_metrics = {
        "meta": raw["meta"],
        "verification_summary": ver["verification_summary"],
        "five_year": five_year,
        "segments": segments_enriched,
        "segment_deltas": segment_deltas,
        "income_quality": income_quality,
        "cash_and_debt": cash_and_debt,
        "balance_sheet_restructure": bs_restructure,
        "working_capital_days": working_capital_days,
        "inventory_analysis": inventory_analysis,
        "ev_metrics": ev_metrics,
        "sbc_and_buyback": sbc_and_buyback,
        "cash_flow_detail": cash_flow_detail,
        "parent_analysis": parent_analysis,
    }

    out_path = Path("workspace/01810/report_metrics.json")
    out_path.write_text(json.dumps(report_metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[OK] 已生成 {out_path}")


if __name__ == "__main__":
    main()
