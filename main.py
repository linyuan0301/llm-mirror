from collections import Counter

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

from classifier import classify
from mapping import FEATURES

console = Console()

FEATURE_COLORS = {feat_id: info["color"] for feat_id, info in FEATURES.items()}
CONFIDENCE_COLORS = {"高": "green", "中": "yellow", "低": "red"}


def print_header():
    console.print(
        Panel(
            "[bold white]🪞 LLM Mirror — 审视你的AI使用习惯[/bold white]",
            style="bright_blue",
            padding=(0, 2),
        )
    )


def get_multiline_input() -> str:
    console.print("\n[dim]输入任务描述（多行请直接换行，输入 [bold]END[/bold] 结束，输入 [bold]summary[/bold] 查看统计）[/dim]")
    lines = []
    while True:
        try:
            line = input("> ")
        except (EOFError, KeyboardInterrupt):
            raise KeyboardInterrupt
        stripped = line.strip()
        if stripped.upper() == "END":
            break
        if stripped.lower() == "summary":
            return "SUMMARY"
        lines.append(line)
        if not lines:
            continue
        # single-line fast path: if user hits Enter on a non-empty line and next is empty, treat as done
    return "\n".join(lines).strip()


def render_result(result: dict, text: str):
    # --- Feature tags ---
    features_text = Text()
    if result["features"]:
        for i, feat in enumerate(result["features"]):
            color = FEATURE_COLORS.get(feat, "white")
            features_text.append(f" {feat} ", style=f"bold {color} on grey23")
            if i < len(result["features"]) - 1:
                features_text.append("  ")
    else:
        features_text.append("（未识别到特定特性）", style="dim")

    # --- Build table ---
    table = Table(box=box.SIMPLE, show_header=False, padding=(0, 1))
    table.add_column("key", style="dim", width=12)
    table.add_column("value")

    table.add_row("LLM特性", features_text)
    table.add_row(
        "认知操作",
        Text(
            f"{result['cognitive_symbol']} {result['cognitive_label']}",
            style=f"bold {result['cognitive_color']}",
        ),
    )

    hcdr_display = Text(
        f"{result['hcdr_symbol']} {result['hcdr_label']}  ",
        style=f"bold {result['hcdr_color']}",
    )
    hcdr_display.append(f"— {result['hcdr_reason']}", style=f"{result['hcdr_color']}")
    table.add_row("HCDR", hcdr_display)

    conf_color = CONFIDENCE_COLORS.get(result["confidence"], "white")
    table.add_row("置信度", Text(result["confidence"], style=f"bold {conf_color}"))

    console.print(Panel(table, title="[bold]分析结果[/bold]", border_style="bright_blue", padding=(0, 1)))


def render_summary(history: list[dict]):
    if not history:
        console.print("[dim]暂无分析记录。[/dim]")
        return

    total = len(history)
    feature_counter: Counter = Counter()
    op_counter: Counter = Counter()
    hcdr_counter: Counter = Counter()

    for r in history:
        for f in r["features"]:
            feature_counter[f] += 1
        op_counter[r["cognitive_label"]] += 1
        hcdr_counter[r["hcdr_label"]] += 1

    table = Table(title=f"Session 统计（共 {total} 条）", box=box.ROUNDED, border_style="bright_blue")
    table.add_column("维度", style="dim")
    table.add_column("分布")

    # Features
    feat_parts = "  ".join(
        f"[bold]{feat}[/bold]×{cnt}" for feat, cnt in feature_counter.most_common()
    ) or "无"
    table.add_row("最常用特性", feat_parts)

    # Cognitive ops
    op_parts = "  ".join(f"[bold]{op}[/bold]×{cnt}" for op, cnt in op_counter.most_common()) or "无"
    table.add_row("认知操作分布", op_parts)

    # HCDR
    hcdr_map = {"正": "green", "负": "red", "中性": "bright_black"}
    hcdr_parts = "  ".join(
        f"[bold {hcdr_map.get(h, 'white')}]{h}[/bold {hcdr_map.get(h, 'white')}]×{cnt}"
        for h, cnt in hcdr_counter.most_common()
    ) or "无"
    table.add_row("HCDR分布", hcdr_parts)

    console.print(table)


def main():
    print_header()
    history: list[dict] = []

    while True:
        text = get_multiline_input()

        if not text:
            console.print("[dim]未输入内容，请重试。[/dim]")
            continue

        if text == "SUMMARY":
            render_summary(history)
            continue

        result = classify(text)
        history.append(result)
        render_result(result, text)

        console.print("\n[dim]再分析一条？([bold]y[/bold]/[bold]n[/bold]，或输入 [bold]summary[/bold])[/dim] ", end="")
        try:
            answer = input().strip().lower()
        except (EOFError, KeyboardInterrupt):
            break

        if answer == "summary":
            render_summary(history)
            console.print("\n[dim]继续？([bold]y[/bold]/[bold]n[/bold])[/dim] ", end="")
            try:
                answer = input().strip().lower()
            except (EOFError, KeyboardInterrupt):
                break

        if answer != "y":
            break

    console.print("\n[dim]再见 👋[/dim]")


if __name__ == "__main__":
    main()
