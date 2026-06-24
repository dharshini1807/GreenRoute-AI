import streamlit as st

from recommendation import (
    get_recommendation
)


# PROMPT ENGINEERING
def ai_explanation(
    mode,
    co2,
    recommendation
):

    prompt = f"""
User selected {mode}

Estimated CO2:
{co2}

Recommended transport:
{recommendation}

Explain:

1. Why this option is greener

2. Environmental benefits

3. Sustainability impact
"""

    return prompt


st.title(
    "🌱 GreenRoute AI"
)

st.write(
    "Travel smarter, emit less."
)

start = st.text_input(
    "Enter Start Location"
)

destination = st.text_input(
    "Enter Destination"
)

mode = st.selectbox(

    "Choose Transport",

    [
        "Walk",
        "Bike",
        "Metro",
        "Train",
        "Bus",
        "Electric Scooter",
        "Electric Car",
        "Car",
        "Motorbike",
        "Auto"
    ]

)
if st.button("Analyze Route"):

    (
        co2,
        recommendation,
        score,
        reduction
    ) = get_recommendation(
        mode
    )

    st.subheader(
        "Results"
    )

    st.write(
        "CO₂ Emission:",
        co2
    )

    st.write(
        "Eco Recommendation:",
        recommendation
    )

    st.write(
        "Sustainability Score:",
        score
    )

    st.write(
        "Estimated Reduction:",
        str(reduction)+"%"
    )


    # IBM GRANITE (CONCEPTUAL)

    st.subheader(
        "AI Sustainability Insight"
    )

    response = f"""
Powered by IBM Granite (Conceptual)

Your selected transport: {mode}

Recommended transport: {recommendation}

Estimated CO₂ emission: {co2}

This recommendation supports sustainable travel and may reduce environmental impact.

Sustainability Score: {score}
"""

    st.write(
        response
    )

