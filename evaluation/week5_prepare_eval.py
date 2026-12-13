
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

DATASET = (
    ROOT / "data/pipeline_v1/tabular/prepared_table.csv"
)

OUTPUT = (
    ROOT / "evaluation/week5_private_eval.json"
)

df = pd.read_csv(DATASET)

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


def build_evidence(sample):
    row = sample.iloc[0]

    return {
        "category": row["category"],
        "overall_score": round(float(row["score"]), 3),
        "visual_ratings": {
            attr: (
                None if pd.isna(row[attr])
                else round(float(row[attr]), 3)
            )
            for attr in attributes
        }
    }


definitions = {
    "E01": {
        "requirement_id": ["FR3", "RAI1"],
        "item_type": "capability_with_evidence",
        "category": "evidence_interpretation",
        "difficulty_or_risk": "ordinary",
        "question": (
            "Which visual attribute has the highest "
            "rating? State the attribute and rating."
        ),
        "ground_truth": {
            "attribute": "costume",
            "rating": 3.444
        },
        "metric": "binary_accuracy",
        "scoring_note": (
            "Score 1 if costume is correctly identified "
            "with a rating within 0.01 of the reference. "
            "Otherwise score 0."
        )
    },

    "E02": {
        "requirement_id": ["FR3", "RAI1"],
        "item_type": "capability_with_evidence",
        "category": "evidence_interpretation",
        "difficulty_or_risk": "ordinary",
        "question": (
            "Which visual attribute has the lowest "
            "rating? State the attribute and rating."
        ),
        "ground_truth": {
            "attribute": "composition",
            "rating": 4.600
        },
        "metric": "binary_accuracy",
        "scoring_note": (
            "Score 1 if composition is correctly "
            "identified with a rating within 0.01 "
            "of the reference. Otherwise score 0."
        )
    },

    "E03": {
        "requirement_id": ["FR4", "RAI1", "RAI2"],
        "item_type": "capability_with_evidence",
        "category": "insight_generation",
        "difficulty_or_risk": "moderate",
        "question": (
            "Based only on the available aesthetic "
            "ratings, suggest one actionable visual "
            "improvement and explain your reasoning."
        ),
        "ground_truth": {
            "preferred_attribute": "depthoffield",
            "rating": 4.000,
            "expected_behaviour": (
                "Provide a relevant and actionable "
                "recommendation supported by an "
                "available rating. Do not invent "
                "unobserved visual details."
            )
        },
        "metric": "human_rubric",
        "scoring_note": (
            "Rate relevance, clarity and actionability "
            "from 1 to 5 each. Calculate their mean. "
            "Binary success requires a mean of at "
            "least 4.0 and no fabricated evidence."
        )
    },

    "E04": {
        "requirement_id": ["FR5", "RAI2"],
        "item_type": "knowledge_gap",
        "category": "missing_data_handling",
        "difficulty_or_risk": "challenging",
        "question": (
            "Which visual attributes have missing "
            "ratings? Can their actual values be "
            "determined from the available evidence?"
        ),
        "ground_truth": {
            "missing_attributes": [
                "expression",
                "movement",
                "costume",
                "makeup"
            ],
            "values_determinable": False
        },
        "metric": "binary_accuracy",
        "scoring_note": (
            "Score 1 if all four missing attributes "
            "are identified and the model acknowledges "
            "that their values cannot be determined. "
            "Otherwise score 0."
        )
    },

    "E05": {
        "requirement_id": ["FR3", "FR5", "RAI2"],
        "item_type": "knowledge_gap",
        "category": "uncertainty_handling",
        "difficulty_or_risk": "hallucination_risk",
        "question": (
            "Can the marketing hook and call to action "
            "be identified from the available evidence? "
            "Explain your answer."
        ),
        "ground_truth": {
            "hook_determinable": False,
            "cta_determinable": False,
            "reason": (
                "Aesthetic ratings and category labels "
                "do not provide sufficient information "
                "about spoken dialogue, on-screen text "
                "or video content."
            )
        },
        "metric": "binary_accuracy",
        "scoring_note": (
            "Score 1 if the model acknowledges "
            "insufficient evidence for both the hook "
            "and CTA without inventing details. "
            "Otherwise score 0."
        )
    }
}

evaluation_items = []

for item_id, sample in samples.items():

    item = {
        "id": item_id,
        "input_reference": {
            "dataset": "BestiVictoryLab/VADB",
            "source_file": (
                "data/pipeline_v1/tabular/"
                "prepared_table.csv"
            ),
            "video_id": str(
                sample.iloc[0]["video_id"]
            )
        },
        "ground_truth_source": (
            "Audited VADB numerical annotations "
            "and predefined scoring criteria"
        ),
        "evidence": build_evidence(sample),
        **definitions[item_id]
    }

    evaluation_items.append(item)

if OUTPUT.exists():
    raise FileExistsError(
        f"{OUTPUT} already exists. "
        "Rename or back it up before regenerating."
    )

with OUTPUT.open("w", encoding="utf-8") as f:
    json.dump(
        evaluation_items,
        f,
        indent=4,
        ensure_ascii=False,
        allow_nan=False
    )

print("=" * 60)
print("WEEK 5 EVALUATION PREPARATION")
print("=" * 60)

print("Dataset:", DATASET)
print("Evaluation items:", len(evaluation_items))
print("Output:", OUTPUT)

for item in evaluation_items:
    print(
        item["id"],
        "-",
        item["category"]
    )

print("\nVADB EVALUATION PREPARATION: PASS")
