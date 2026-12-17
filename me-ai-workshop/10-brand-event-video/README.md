# WP06｜品牌活动视频生成

[安装与实操提示词](install-prompt.md) · [集中 Prompt 手册](../prompts/ANTIGRAVITY-PROMPTS.md#wp06品牌活动视频生成) · [Skill](me-conference-brand-video/SKILL.md)

在 Antigravity 中完成品牌活动短片的简报、旁白与分镜、品牌动效、字幕与声音、同源 HTML 预览及 MP4 导出。适用于大会宣传、合作伙伴开场、产品发布与活动循环展示。随包提供本地离线渲染示例，不需要云端 Agent 或付费模型。

## 使用

1. 复制 [WP06-01](install-prompt.md#wp06-01-安装品牌活动视频生成-skill) 安装 Skill，显式指定 Anti 的 Skill 父目录。
2. 复制 [WP06-02](install-prompt.md#wp06-02-品牌活动视频生成)，提供品牌与活动信息、素材，确认分镜后制作短片。
3. 交付实际生成的预览、MP4、可编辑工程与技术 QA（字幕等按实际生成情况交付）。

## 来源与版本

- 展示名称：品牌活动视频生成；技术标识：`me-conference-brand-video`；版本：1.2.0。
- 来源：用户提供的 `GCP品牌活动视频skill.zip`（SHA-256：`064146af549e1daaebfd44ad19c532078dcb71e2c84184fd0549bbae90669abd`）。保留原技术标识、脚本、模板及参考文件；仅将 SKILL.md 主标题改为工作坊展示名称。原大会案例引用的源工程和品牌/语音素材不在此包内，仅用于方法参考，现场独立示例不依赖它们。
- 安装要求：Python 3.10+、Node 22+、FFmpeg、ffprobe、Chrome/Playwright。系统级工具或付费服务需按实际授权使用。
- 验证：ZIP 完整性、Python 语法、JS/CJS 语法及 JSON 静态检查通过；当前环境 Python 版本低于要求且没有 FFmpeg/ffprobe，未进行实际安装或成片渲染，Anti 端到端待实测。

素材、客户资料和第三方依赖遵守仓库安全与发布约定。