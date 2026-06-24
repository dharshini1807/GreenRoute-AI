import pandas as pd
def get_recommendation(mode):

    df = pd.read_csv(
        "greenroute_transport_dataset.csv"
    )

    result = df[
        df["Mode"] == mode
    ]

    if result.empty:
        return (
            0,
            "No Recommendation",
            0,
            0
        )

    co2 = int(
        result["CO2"]
        .values[0]
    )

    recommendation = (
        result[
            "Recommended_Alternative"
        ]
        .values[0]
    )

    score = int(
        result[
            "Sustainability_Score"
        ]
        .values[0]
    )

    reduction = round(
        ((co2 - 20) / co2) * 100,
        1
    ) if co2 > 0 else 0

    return (
        co2,
        recommendation,
        score,
        reduction
    )