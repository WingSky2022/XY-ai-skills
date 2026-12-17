"""从项目根目录调用。仅检查结构化输入，不调用生成或导入工具。"""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("achievement")
parser.add_argument("style", choices=[f"m{i:02}" for i in range(1, 11)])
parser.add_argument("--alternatives", type=int, choices=(3, 4, 5))
args = parser.parse_args()
if not args.achievement.strip():
    parser.error("缺口-待用户说明成就或事件")
refs = Path(__file__).resolve().parent.parent / "references"
for source in (refs / "style-router.md", refs / (args.style + ".md")):
    if not source.is_file() or not source.read_text().strip():
        parser.error(f"缺少风格来源 {source}")
print(args.style, args.alternatives or 1)
