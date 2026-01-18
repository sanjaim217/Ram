def startup_validation_prompt(idea):
    return f"""
Analyze the following startup idea:

Idea: {idea}

Provide:
1. Problem clarity
2. Target market
3. Feasibility
4. Risks
5. Improvement suggestions
6. Overall validation score (1–10)
"""
