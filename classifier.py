from mapping import FEATURES, COGNITIVE_OPS, HCDR_RULES, JUDGMENT_KEYWORDS


def _count_matches(text: str, keywords: list[str]) -> int:
    text_lower = text.lower()
    return sum(1 for kw in keywords if kw.lower() in text_lower)


def classify(text: str) -> dict:
    # --- Feature detection ---
    feature_scores: dict[str, int] = {}
    for feat_id, feat in FEATURES.items():
        score = _count_matches(text, feat["keywords"])
        if score > 0:
            feature_scores[feat_id] = score

    matched_features = list(feature_scores.keys())
    primary_feature = max(feature_scores, key=feature_scores.__getitem__) if feature_scores else None

    total_keyword_hits = sum(feature_scores.values())

    # --- Cognitive op detection ---
    amplify_score = _count_matches(text, COGNITIVE_OPS["amplify"]["keywords"])
    delegate_score = _count_matches(text, COGNITIVE_OPS["delegate"]["keywords"])

    if amplify_score > 0 and delegate_score > 0:
        cognitive_op = "hybrid"
        cognitive_label = "混合"
        cognitive_symbol = "⚡"
        cognitive_color = "blue"
    elif delegate_score > amplify_score:
        cognitive_op = "delegate"
        cognitive_label = COGNITIVE_OPS["delegate"]["label"]
        cognitive_symbol = COGNITIVE_OPS["delegate"]["symbol"]
        cognitive_color = COGNITIVE_OPS["delegate"]["color"]
    elif amplify_score > 0:
        cognitive_op = "amplify"
        cognitive_label = COGNITIVE_OPS["amplify"]["label"]
        cognitive_symbol = COGNITIVE_OPS["amplify"]["symbol"]
        cognitive_color = COGNITIVE_OPS["amplify"]["color"]
    else:
        cognitive_op = "amplify"
        cognitive_label = COGNITIVE_OPS["amplify"]["label"]
        cognitive_symbol = COGNITIVE_OPS["amplify"]["symbol"]
        cognitive_color = COGNITIVE_OPS["amplify"]["color"]

    # --- HCDR ---
    involves_judgment = _count_matches(text, JUDGMENT_KEYWORDS) > 0
    is_tool_task = "tool_use" in matched_features

    if cognitive_op == "delegate" and involves_judgment:
        hcdr_key = "negative"
        hcdr_reason = "判断权委托给LLM + 涉及个人决策，存在认知外包风险"
    elif cognitive_op == "delegate":
        hcdr_key = "negative"
        hcdr_reason = HCDR_RULES["negative"]["default_reason"]
    elif cognitive_op == "amplify" and is_tool_task:
        hcdr_key = "positive"
        hcdr_reason = "用户主导目标，LLM执行工具性操作，保留判断力"
    elif cognitive_op == "amplify":
        hcdr_key = "positive"
        hcdr_reason = HCDR_RULES["positive"]["default_reason"]
    else:
        hcdr_key = "neutral"
        hcdr_reason = HCDR_RULES["neutral"]["default_reason"]

    hcdr_info = HCDR_RULES[hcdr_key]

    # --- Confidence ---
    if total_keyword_hits >= 4:
        confidence = "高"
    elif total_keyword_hits >= 2:
        confidence = "中"
    else:
        confidence = "低"

    return {
        "features": matched_features,
        "primary_feature": primary_feature,
        "cognitive_op": cognitive_op,
        "cognitive_label": cognitive_label,
        "cognitive_symbol": cognitive_symbol,
        "cognitive_color": cognitive_color,
        "hcdr": hcdr_key,
        "hcdr_label": hcdr_info["label"],
        "hcdr_symbol": hcdr_info["symbol"],
        "hcdr_color": hcdr_info["color"],
        "hcdr_reason": hcdr_reason,
        "confidence": confidence,
    }
