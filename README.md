# Understand LLM Output

一组受 Andrej Karpathy 关于理解大模型输出的四种形式启发的 Codex skills：清晰文字、图解、交互式网页和讲解视频。

总控 skill 会遵循用户指定的形式；未指定时，按内容的理解难点选择一种主要形式。四种形式不是必须逐级执行的流程。

## Skills

| Skill | 用途 |
|---|---|
| `understand-llm-output` | 自动选择并生成合适的理解形式 |
| `clear-writing` | 用清晰直接的语言改写或解释内容 |
| `explain-diagram` | 用准确图解表达结构、顺序或关系 |
| `explain-webpage` | 创建可探索主题或过程的交互式 HTML 页面 |
| `explainer-video` | 创建带旁白的定制讲解视频 |

总控 skill 会读取对应的专项 skill。若只安装总控，建议同时安装四个专项 skill；每个专项 skill 也可以独立使用。

## Install

在 PowerShell 中运行：

```powershell
git clone https://github.com/virtualstarsmith/understand-llm-output.git
$repo = Join-Path (Get-Location) "understand-llm-output"
$skillsRoot = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME "skills" } else { Join-Path $HOME ".codex\skills" }
New-Item -ItemType Directory -Force -Path $skillsRoot | Out-Null
@("understand-llm-output", "clear-writing", "explain-diagram", "explain-webpage", "explainer-video") | ForEach-Object {
  Copy-Item -LiteralPath (Join-Path $repo $_) -Destination $skillsRoot -Recurse
}
```

若已存在同名 skill 目录，请先备份或移走它们，再安装。安装后重新启动 Codex 会话以刷新 skill 列表。

## Video Rendering

`explainer-video` includes a local Windows renderer using Playwright, Windows System.Speech, and FFmpeg. See its [skill instructions](explainer-video/SKILL.md), [HTML renderer template](explainer-video/assets/renderer-template.html), and [example project](explainer-video/assets/video-project.example.json). The renderer does not call paid services. External paid narration or rendering requires the user's explicit authorization.

## Source

Inspired by Andrej Karpathy's [post on understanding language-model outputs](https://x.com/karpathy/status/2105819303471976479). The routing policy and production workflows in these skills are practical adaptations; they are not presented as rules from the original post. This repository is an independent project and is not affiliated with Andrej Karpathy.
