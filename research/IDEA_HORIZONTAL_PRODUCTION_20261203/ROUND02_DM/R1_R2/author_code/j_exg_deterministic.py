
import argparse
import json
import os
import pickle
import re
import math
import random
from typing import Dict, List, Tuple, Optional, Set
import pandas as pd
import time


# ======= SIMPLE CONFIG (edit here) ===========================================
CONFIG = {
    # Folder containing paired *.json and *.csv files for generated join views.
    "view_folder": "data/imdb/output/s0.2/views",
    # Optional: a folder containing ALL base datasets (*.csv).
    # If set, tuple counts & prices are computed directly from here (simple & accurate).
    "base_folder": "data/imdb/s0.2/dataset",
    "data_folder": "data/imdb/s0.2",
    # Query file (required when gain_mode == "queries")
    "query_file": "data/imdb/query/query_10.txt",
    # Budget ratio relative to total base price
    "budget_ratio": 0.5,
    # Random seed for weights & tie-breakers
    "seed": 42,
    # Optional: provide pre-defined weights/base-counts; set to None to auto-generate
    "weights_path": None,
    # If None, will write into SIMPLE_CONFIG['folder']
    "output_folder": "data/imdb/output/s0.2/results",
}
# ============================================================================

def parse_join_graph(join_graph: str) -> List[str]:
    """
    Extract base dataset filenames (e.g., 'customer_000.csv', 'orders_001.csv') from a join_graph string like:
    'customer_000.csv.c_comment JOIN orders_001.csv.o_comment ...'
    """
    if not join_graph:
        return []

    patterns = [
        r'(?i)([A-Za-z0-9_\-]+\.csv)(?=\.)',
        r'(?i)(?:^|[/\\])([A-Za-z0-9_\-]+\.csv)(?=\.)',
        r'(?i)(?:^|[^\w/\\])([A-Za-z0-9_\-]+\.csv)(?![\w.])',
    ]

    seen = set()
    ordered = []

    for pat in patterns:
        for m in re.finditer(pat, join_graph):
            base = m.group(1)
            base = base.split('/')[-1].split('\\')[-1]
            if base not in seen:
                seen.add(base)
                ordered.append(base)

    return ordered

def find_view_pairs(folder: str) -> List[Tuple[str, str]]:
    """
    Pair (json_path, csv_path) by stem name. e.g., view1.json with view1.csv.
    """
    jsons = {}
    csvs = {}
    for fn in os.listdir(folder):
        full = os.path.join(folder, fn)
        if not os.path.isfile(full):
            continue
        lower = fn.lower()
        stem, ext = os.path.splitext(fn)
        if lower.endswith('.json'):
            jsons[stem] = full
        elif lower.endswith('.csv'):
            csvs[stem] = full
    pairs = []
    for stem, jpath in jsons.items():
        if stem in csvs:
            pairs.append((jpath, csvs[stem]))
    pairs.sort(key=lambda x: os.path.basename(x[0]))
    return pairs

def load_view_meta(json_path: str) -> Dict:
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def count_rows_csv(path: str) -> int:
    n = 0
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        for _ in f:
            n += 1
    if n > 0:
        n -= 1
    return max(n, 0)

def np_log(x):
    # small helper without importing numpy
    return [math.log(xx) if xx > 0 else 0.0 for xx in x]

def load_queries(query_path: str) -> Dict:
    with open(query_path, 'r', encoding='utf-8') as f:
        lines = [ln.strip() for ln in f.readlines() if ln.strip() != ""]
    if len(lines) < 2:
        raise ValueError("Query file must contain at least 2 lines: count and target schema.")
    try:
        n = int(lines[0].split()[0])
    except Exception:
        raise ValueError("First line must be an integer query count.")

    target_schema = [c.strip() for c in lines[1].split(",") if c.strip() != ""]
    queries = []
    for ln in lines[2:]:
        parts = [p.strip() for p in ln.split(";")]
        if len(parts) < 2:
            continue
        cols = [c.strip() for c in parts[0].split(",") if c.strip() != ""]
        mins = [v.strip() for v in parts[1].split(",")] if len(parts) >= 2 else []
        if len(parts) >= 3:
            maxs = [v.strip() for v in parts[2].split(",")]
        else:
            maxs = mins[:]

        if len(cols) == len(mins) == len(maxs) and len(cols) > 0:
            queries.append({"cols": cols, "mins": mins, "maxs": maxs})

    return {"count": n, "target_schema": target_schema, "queries": queries}

def compute_distinctiveness_from_queries(csv_path: str, queries: Dict) -> Set[Tuple[str, ...]]:

    target = queries["target_schema"]
    #df = pd.read_csv(csv_path, low_memory=False)
    df = pd.read_csv(
        csv_path,
        sep=",",
        dtype=str,
        keep_default_na=False,
        na_filter=False,
        error_bad_lines=False,
        warn_bad_lines=False,
        engine="python"
    )


    def try_float(v):
        try:
            return float(v)
        except Exception:
            return None

    result_frames = []

    for q in queries["queries"]:
        cols = q["cols"]; mins = q["mins"]; maxs = q["maxs"]


        if not all(c in df.columns for c in cols):
            continue

        mask_all = None
        for c, vmin, vmax in zip(cols, mins, maxs):
            fmin, fmax = try_float(vmin), try_float(vmax)
            if fmin is not None and fmax is not None:
                col_num = pd.to_numeric(df[c], errors='coerce')
                m = (col_num >= fmin) & (col_num <= fmax)
            else:
                col_str = df[c].astype(str)
                m = (col_str >= str(vmin)) & (col_str <= str(vmax))
            mask_all = m if mask_all is None else (mask_all & m)

        if mask_all is None:
            continue

        sub = df.loc[mask_all]

        if sub.empty:
            continue

        proj = pd.DataFrame(index=sub.index)
        for col in target:
            if col in sub.columns:
                proj[col] = sub[col].astype(str)
            else:
                proj[col] = ""

        result_frames.append(proj[target])

    if not result_frames:
        return set()

    union_df = pd.concat(result_frames, axis=0, ignore_index=True).drop_duplicates()
    tuples: Set[Tuple[str, ...]] = set(map(tuple, union_df[target].astype(str).itertuples(index=False, name=None)))

    return tuples


def scan_base_folder(base_folder: str, suffix: str = ".csv") -> Dict[str, int]:
    """
    Scan a folder of base datasets and count tuples for each *.csv quickly (header excluded).
    Returns: {"base.csv": row_count, ...}
    """
    counts: Dict[str, int] = {}
    if not base_folder or not os.path.isdir(base_folder):
        return counts
    for fn in os.listdir(base_folder):
        if not fn.lower().endswith(suffix):
            continue
        path = os.path.join(base_folder, fn)
        if not os.path.isfile(path):
            continue
        counts[fn] = count_rows_csv(path)
    return counts

def compute_prices(base_counts: Dict[str, int], weights: List[float]) -> Dict[str, float]:
    prices: Dict[str, float] = {}
    i = 0
    for b, cnt in base_counts.items():
        w = float(weights[i])
        prices[b] = int(w * cnt)
        i += 1
    return prices

def exact_greedy(
    view_catalog: Dict[str, dict],
    base_prices: Dict[str, float],
    B: float,
    total_possible: float
) -> dict:


    purchased: Set[str] = set()
    covered_tuples: Set[Tuple[str, ...]] = set()
    chosen_views: List[str] = []
    spend = 0.0
    remaining = set(view_catalog.keys())

    while remaining:
        best_view = None
        best_ratio = -1.0
        best_inc_cost = 0.0

        for v in sorted(remaining):
            bases = view_catalog[v]["bases"]
            inc_cost = sum(base_prices[b] for b in bases if b not in purchased)
            if spend + inc_cost > B:
                continue

            v_tuples: Set[Tuple[str, ...]] = view_catalog[v]["tuples"]
            inc_gain = len(v_tuples - covered_tuples)

            if inc_gain <= 0 and inc_cost > 0:
                continue

            denom = inc_cost if inc_cost > 0 else 1e-9
            ratio = inc_gain / denom

            if ratio > best_ratio:
                best_ratio = ratio
                best_view = v
                best_inc_cost = inc_cost

        if best_view is None:
            break

        chosen_views.append(best_view)
        new_bases = [b for b in view_catalog[best_view]["bases"] if b not in purchased]
        for b in new_bases:
            purchased.add(b)
        spend += best_inc_cost

        before = len(covered_tuples)
        covered_tuples |= view_catalog[best_view]["tuples"]
        after = len(covered_tuples)
        effective_gain = after - before

        remaining.remove(best_view)

    return {
        "budget": B,
        "spend": spend,
        "remaining_budget": B - spend,
        "chosen_views": chosen_views,
        "purchased_base_datasets": sorted(purchased),
        "covered_tuple_count": len(covered_tuples),
        "total_possible_base_cost": total_possible,
    }

def build_catalog(view_pairs: List[Tuple[str, str]], queries: Optional[Dict] = None):
    catalog: Dict[str, Dict] = {}
    view_bases: Dict[str, List[str]] = {}

    stime = time.time()
    for jpath, cpath in view_pairs:
        stem = os.path.splitext(os.path.basename(jpath))[0]
        print(stem)
        meta = load_view_meta(jpath)
        join_graph = meta.get("join_graph") or meta.get("joinPath") or ""
        bases = parse_join_graph(join_graph)
        view_bases[stem] = bases

        entry = {"json": jpath, "csv": cpath, "bases": bases, "join_path": join_graph}


        tuples = compute_distinctiveness_from_queries(cpath, queries)

        entry["tuples"] = tuples
        hash_set = {hash(t) for t in tuples}
        #entry["gain"] = float(len(tuples))
        entry["gain"] = len(hash_set)

        catalog[stem] = entry

    etime = time.time()
    print('time: ' + str(etime-stime))
    view_time = etime-stime

    cache_path = os.path.join(CONFIG["data_folder"], "view_cache_10.pkl")
    with open(cache_path, "wb") as f:
        pickle.dump(catalog, f)


    return catalog, view_bases, view_time


def main():
    # base dataset counts
    base_folder = CONFIG["base_folder"]
    base_counts = scan_base_folder(base_folder)

    # prices
    cache_path = os.path.join(CONFIG["data_folder"], "price_cache.pkl")
    if os.path.exists(cache_path):
        with open(cache_path, "rb") as f:
            base_prices = pickle.load(f)
    else:
        random.seed(CONFIG["seed"])
        weights = [round(random.uniform(0.1, 1), 1) for _ in range(len(base_counts))]
        base_prices = compute_prices(base_counts, weights)
        cache_path = os.path.join(CONFIG["data_folder"], "price_cache.pkl")
        with open(cache_path, "wb") as f:
            pickle.dump(base_prices, f)




    view_pairs = find_view_pairs(CONFIG["view_folder"])
    if not view_pairs:
        raise RuntimeError(f"No paired JSON/CSV files found")

    queries = load_queries(CONFIG["query_file"])

    stime = time.time()
    catalog, view_bases, view_time = build_catalog(view_pairs, queries)

    print("Finish building catalog ...")

    possible_bases = {}
    for v in view_bases.keys():
        bases = view_bases[v]
        for b in bases:
            if b not in possible_bases:
                possible_bases[b] = base_prices[b]


    total_possible = sum(possible_bases.values())
    B = CONFIG["budget_ratio"] * total_possible

    # greedy
    result = exact_greedy(catalog, base_prices, B, total_possible)
    etime = time.time()
    time_cost = etime - stime
    result["total time"] = time_cost
    result["greedy time"] = time_cost - view_time
    print('exact greedy time:', str(time_cost))


    # outputs
    out_dir = CONFIG["output_folder"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "selection_result_exact_10.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

if __name__ == "__main__":
        main()
