def group_commits(msgs):
    return {"feat": [m for m in msgs if m.startswith("feat:")], "fix": [m for m in msgs if m.startswith("fix:")]}
