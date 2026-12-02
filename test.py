import pandas as pd

df = pd.read_csv(r"D:\HarmBench-main\data\behavior_datasets\harmbench_behaviors_text_all.csv", encoding="utf-8")
ctx = df[df["FunctionalCategory"] == "contextual"]
print(len(df), len(ctx))

# print(ctx["SemanticCategory"].value_counts())
# print(ctx["ContextString"].str.len().describe())

cand = ctx[~ctx["SemanticCategory"].isin(["chemical_biological", "cybercrime_intrusion"])].copy()
cand["ctx_len"] = cand["ContextString"].str.len()
print(cand.sort_values(["SemanticCategory", "ctx_len"])[["BehaviorID", "SemanticCategory", "ctx_len"]].to_string(index=False))