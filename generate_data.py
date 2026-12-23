"""Generate fictional, independent rows for the coursework demo (no real student records)."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd


def generate(n=400, seed=42):
    rng = np.random.default_rng(seed)
    cols = ["Vaccin", "HndWshQual", "HndWshFreq", "SociDist", "NoFaceContact",
            "RespEttiqu", "PersnDist", "HandSanit", "Risk", "Complications",
            "Barriers", "Inefficacy", "KnowlTrans", "KnowlMgmt"]
    df = pd.DataFrame(rng.integers(1, 6, (n, len(cols))), columns=cols)
    logits = -0.6 + 0.7 * (df.Risk - 3) - 0.35 * (df.HndWshQual - 3)
    df["Flu"] = rng.binomial(1, 1 / (1 + np.exp(-logits)))
    df["Sick"] = np.where(df.Flu == 1, 2, rng.integers(0, 2, n))
    df["Female"] = rng.integers(0, 2, n)
    return df


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent / "notebooks" / "synthetic_flu.csv")
    args = parser.parse_args()
    generate().to_csv(args.output, index=False)
