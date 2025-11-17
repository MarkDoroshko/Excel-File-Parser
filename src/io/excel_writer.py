import pandas as pd
from pathlib import Path
from typing import List
from src.domain.models import ProcessedRow


def write_excel(path: Path, headers: List[str], rows: List[ProcessedRow]) -> None:
    data = [
        [r.A, r.B, r.C, r.D, r.E, r.F, r.G, r.H] for r in rows
    ]
    # Добавляем заголовки как первую строку вручную
    full_data = [headers] + data
    df = pd.DataFrame(full_data)
    df.to_excel(path, index=False, header=False)  # ← header=False, т.к. заголовки уже в данных
