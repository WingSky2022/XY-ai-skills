# better-skill · 技能医生

YTruman（楚门）+ WingSky · v1.0.0 · [原版](https://github.com/YTruman/better-skill) · 许可见 [LICENSE](LICENSE)

可以给新技能选结构、给现有技能做体检、按报告修订、比较同类技能。适配版增加了确定性下沉诊断，帮你判断哪些反复执行的文字规则适合写成程序。

## 试一次

> 用 better-skill 检查我提供的 SKILL.md，找一处适合写成脚本的规则。列出原文、运行条件和验收方法。本轮只评估，不改文件。

先提供目标技能及相关文件。诊断和实际修改分开进行。没有实测数据时，报告不会把预期节省的时间或 Token 写成实测结果。

## 安装与使用

将整个 `better-skill` 文件夹放入支持 SKILL.md 的客户端技能目录，保留 references 等子目录。重新加载技能后，在对话中点名 `better-skill` 或直接使用上面的示例。

两个技能可以独立使用。如果同时安装了 obstacle-router 和 better-skill，可以在长任务结束后这样提问。

> 先用 obstacle-router 回看刚才反复需要我判断的地方，再用 better-skill 检查相关技能。哪些问题能合起来问，哪些规则能交给程序，哪些仍需我决定？只做评估，不改文件。

请在能看到任务记录的对话中使用，或补充脱敏后的关键片段。
