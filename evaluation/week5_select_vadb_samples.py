
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    ROOT / "data/pipeline_v1/tabular/prepared_table.csv"
)

# Normalise labels for selection only
df["category"] = df["label"].str.strip()

attributes = [
    "composition",
    "shotsize",
    "lighting",
    "visualtone",
    "color",
    "depthoffield",
    "expression",
    "movement",
    "costume",
    "makeup"
]

complete = df.dropna(subset=attributes)
missing = df[df[attributes].isna().any(axis=1)]

# Select records reproducibly
samples = {
    "E01": complete[
        complete["category"] ==
        "Characters (Film and Television)"
    ].sample(1, random_state=42),

    "E02": complete[
        complete["category"] ==
        "Character(Variety)"
    ].sample(1, random_state=42),

    "E03": df[
        df["category"] == "food"
    ].sample(1, random_state=42),

    "E04": missing.sample(
        1, random_state=42
    ),

    "E05": df[
        df["category"] == "architecture"
    ].sample(1, random_state=42)
}

for item_id, sample in samples.items():
    print("\n" + "=" * 60)
    print(item_id)
    print("=" * 60)
    print(sample.to_string(index=False))

    ratings = sample.iloc[0][attributes].dropna()

    print("Highest:", ratings.idxmax(), ratings.max())
    print("Lowest:", ratings.idxmin(), ratings.min())
    print(
        "Missing:",
        sample[attributes].columns[
            sample[attributes].isna().any()
        ].tolist()
    )
