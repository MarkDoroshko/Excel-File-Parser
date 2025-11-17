import pandas as pd
from pathlib import Path
from typing import List
from src.domain.models import RawRow


def read_excel(path: Path) -> tuple[List[str], List[RawRow]]:
    df = pd.read_excel(path, usecols="A:H", dtype=str, skiprows=1, header=0)
    headers = df.columns.tolist()
    df = df.fillna("")

    rows = []
    for _, r in df.iterrows():
        cols = r.tolist()
        cols += [""] * (8 - len(cols))
        a, b, c, d, e, f, g, h = cols[:8]

        def to_opt_str(x):
            return str(x) if x != "" else None

        rows.append(RawRow(
            A=to_opt_str(a),
            B=to_opt_str(b),
            C=to_opt_str(c),
            D=to_opt_str(d),
            E=to_opt_str(e),
            F=to_opt_str(f),
            G=to_opt_str(g),
            H=to_opt_str(h),
        ))
    return headers, rows
