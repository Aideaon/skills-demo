# WP06｜品牌活动视频生成

[安装与实操提示词](install-prompt.md) · [集中 Prompt 手册](../prompts/ANTIGRAVITY-PROMPTS.md#wp06品牌活动视频生成) · [Skill](me-conference-brand-video/SKILL.md)

在 Antigravity 中完成品牌活动短片的简报、旁白与分镜、品牌动效、字幕与声音、同源 HTML 预览及 MP4 导出。适用于大会宣传、合作伙伴开场、产品发布与活动循环展示。随包提供本地离线渲染示例，不需要云端 Agent 或付费模型。

## 使用

1. 复制 [WP06-01](install-prompt.md#wp06-01-安装品牌活动视频生成-skill) 安装 Skill，显式指定 Anti 的 Skill 父目录。
2. 复制 [WP06-02](install-prompt.md#wp06-02-品牌活动视频生成)，提供品牌与活动信息、素材，确认分镜后制作短片。
3. 交付实际生成的预览、MP4、可编辑工程与技术 QA（字幕等按实际生成情况交付）。

## 来源与版本

- 展示名称：品牌活动视频生成；技术标识：`me-conference-brand-video`；版本：1.2.1（Antigravity 适配版）。
- 来源：用户提供的 `GCP品牌活动视频skill.zip`（SHA-256：`064146af549e1daaebfd44ad19c532078dcb71e2c84184fd0549bbae90669abd`）。原包版本 1.2.0；保留技术标识、模板、导演方法及渲染流程，调整工作坊展示名称、安装目录参数与浏览器依赖定位，以适配 Antigravity，不依赖固定宿主目录。原大会案例引用的源工程和品牌/语音素材不在此包内，仅用于方法参考，现场独立示例不依赖它们。
- 安装要求：Python 3.10+、Node 22+、FFmpeg、ffprobe、Chrome/Playwright。系统级工具或付费服务需按实际授权使用。
- 验证：ZIP 完整性、Python/JS/JSON 静态检查通过；适配版的显式路径安装、同版本复用、更新备份和依赖查找在隔离测试环境中验证；实际本机缺少符合要求的 Python 与 FFmpeg/ffprobe，完整 Anti 客户端安装和 MP4 渲染仍待实测。

素材、客户资料和第三方依赖遵守仓库安全与发布约定。