import pandas as pd
import re

df = pd.read_excel("interns.xlsx")


def score_clarity(answer):
    jargon_terms = ["dereference", "pointer", "character array", "template", "BST", "variance", "heap"]
    explained_jargon_count = 0
    unexplained_jargon_count = 0

    for term in jargon_terms:
        if term in answer:
            pattern = rf"{term}.*?\((.*?)\)|i\.e\.|which means|which is"
            if re.search(pattern, answer, re.IGNORECASE):
                explained_jargon_count += 1
            else:
                unexplained_jargon_count += 1

    if unexplained_jargon_count >= 2:
        return 1
    elif unexplained_jargon_count == 1:
        return 2
    elif explained_jargon_count >= 1:
        return 4
    else:
        return 5

def score_critical_thinking(answer):
    prompts = ["why", "what if", "how", "could", "can you think", "consider"]
    open_qs = sum(answer.lower().count(p) for p in prompts)
    alternatives = sum(answer.lower().count(a) for a in ["another way", "alternatively", "compare","one approach is"])

    if open_qs >= 2 and "explore" in answer.lower():
        return 5
    elif open_qs >= 2 or (open_qs and alternatives):
        return 4
    elif open_qs >= 1 or alternatives >= 1:
        return 3
    elif "worth thinking" in answer.lower():
        return 2
    return 1

def score_pedagogy(answer):
    answer_lower = answer.lower()
    has_example = "example" in answer_lower or "e.g." in answer_lower
    has_steps = any(word in answer_lower for word in ["step", "first", "then", "finally", "next"])
    has_analogy = any(phrase in answer_lower for phrase in ["i.e.", "similar to", "like", "which is like"])
    has_visual = "diagram" in answer_lower or "see figure" in answer_lower

    techniques = sum([has_example, has_steps, has_analogy, has_visual])

    if techniques >= 3:
        return 5
    elif techniques == 2:
        return 4
    elif techniques == 1:
        return 3
    elif "i.e." in answer_lower:
        return 2
    return 1


df["clarity"] = df["answer"].apply(score_clarity)
df["critical_thinking"] = df["answer"].apply(score_critical_thinking)
df["pedagogy"] = df["answer"].apply(score_pedagogy)


df.to_excel("annotated5.xlsx", index=False)
print("Annotation complete")
