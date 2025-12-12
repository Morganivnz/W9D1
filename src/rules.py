def simple_rule(blood_sugar):
    """
    Very simple decision rule with a safe default.
    - Input: numeric blood sugar value
    - Output: string with a basic interpretation
    """
    if not isinstance(blood_sugar, (int, float)):
        return "Invalid input. Please use a number."

    if blood_sugar < 70:
        return "Low: this looks like a hypoglycemia range. Follow your low treatment plan."
    elif 70 <= blood_sugar <= 180:
        return "In range: keep doing what works, and keep tracking patterns."
    elif blood_sugar > 180:
        return "High: this looks elevated. Hydrate, correct safely, and monitor your trends."
    else:
        # Safe default fallback
        return "Unable to classify. When in doubt, follow your care plan and seek medical guidance."
