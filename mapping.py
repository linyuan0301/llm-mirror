FEATURES = {
    "context_window": {
        "keywords": ["长文档", "总结", "粘贴全文", "上下文", "记住", "整篇", "全文", "这篇", "摘要",
                     "long document", "summarize", "context", "remember", "full text"],
        "label": "context_window",
        "color": "cyan",
    },
    "ICL": {
        "keywords": ["例子", "示例", "few-shot", "模板", "格式", "仿照", "参考这个", "按照这个",
                     "example", "template", "format", "imitate", "follow this"],
        "label": "ICL",
        "color": "magenta",
    },
    "tool_use": {
        "keywords": ["搜索", "执行", "代码", "运行", "调用", "api", "工具", "联网", "查找", "爬",
                     "search", "execute", "code", "run", "call", "tool", "browse", "fetch"],
        "label": "tool_use",
        "color": "yellow",
    },
    "CoT": {
        "keywords": ["推理", "分析", "步骤", "为什么", "解释", "思考", "评估", "判断", "对比", "论证",
                     "reasoning", "analyze", "steps", "why", "explain", "think", "evaluate", "compare"],
        "label": "CoT",
        "color": "blue",
    },
}

COGNITIVE_OPS = {
    "amplify": {
        "keywords": ["帮我写", "草稿", "润色", "翻译", "整理", "列出", "格式化", "转换", "汇总",
                     "write for me", "draft", "polish", "translate", "organize", "list", "format", "convert"],
        "label": "放大",
        "symbol": "🔼",
        "color": "green",
    },
    "delegate": {
        "keywords": ["你觉得", "帮我决定", "给个建议", "应该怎么", "推荐", "你认为", "怎么看",
                     "你来", "替我", "what do you think", "help me decide", "recommend", "should i",
                     "what should", "advise"],
        "label": "委托",
        "symbol": "🔁",
        "color": "yellow",
    },
}

HCDR_RULES = {
    "positive": {
        "label": "正",
        "symbol": "✅",
        "color": "green",
        "default_reason": "用户保留判断，LLM处理信息压缩，降低重复劳动",
    },
    "negative": {
        "label": "负",
        "symbol": "⚠️",
        "color": "red",
        "default_reason": "将判断权外包给LLM，存在认知依赖风险",
    },
    "neutral": {
        "label": "中性",
        "symbol": "➖",
        "color": "bright_black",
        "default_reason": "工具性任务，认知影响有限",
    },
}

JUDGMENT_KEYWORDS = ["决定", "选择", "判断", "建议", "推荐", "应该", "值不值", "好不好",
                     "decide", "choose", "judge", "advise", "recommend", "should", "worth"]
