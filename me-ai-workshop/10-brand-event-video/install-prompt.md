# 品牌活动视频生成｜Anti 安装与实操提示词

## WP06-01 安装品牌活动视频生成 Skill

请在当前 Antigravity 工作空间安装或更新「品牌活动视频生成」Skill（aidea-ipvideo-me v1.7.1）。

https://github.com/Aideaon/skills-demo/tree/main/me-ai-workshop/10-brand-event-video/aidea-ipvideo-me

只获取链接中的完整子目录，保留 SKILL.md、assets、references、scripts、engine、requirements.txt 和 LICENSE，记录来源 commit。确认当前工作空间实际加载的 Skill 路径，优先使用 .agents/skills/aidea-ipvideo-me。同版且文件完整时复用，更新前备份自定义内容及已有项目，不改动其他技能。

按 engine/README.md 检查 Python 3.10+，在安装后的 engine 目录运行 python3 bootstrap.py 和 python3 run.py doctor，再用该目录 .venv 内的 Python 运行 ../scripts/validate.py。Windows 可用 python 启动。首次准备依赖需联网，遇到系统权限或网络限制时说明具体缺口。无需云账号，不调用付费服务，不制作正式视频。

简要报告安装路径、版本、来源 commit、检查结果及当前窗口的加载状态。未验证加载时请明确说明。

## WP06-02 品牌活动视频生成

请调用 aidea-ipvideo-me，用我提供的活动资料制作一条 15–30 秒、9:16 的中文竖屏 IP 解说视频（1080×1920，30 fps）。先确认客户品牌、活动主题、受众和希望观众采取的行动。根据客户提供的素材或核实的官网，在 project.json 的 brand 中填写 name、logo、accent、slogan 和 website。Logo 使用项目内文件，缺图用客户名称，缺少口号或官网就省略。沿用 IP 人物，封面、正文、配色、口播和尾卡统一使用客户品牌，禁止套用模板方的标识和关注话术。

以一个观众关心的问题开场，用真实演示或活动素材讲清一个亮点，最后给出活动信息和品牌收尾。

先给我口播稿、分镜和对应素材，确认后再制作。保留品牌角色、动态字幕和音波，同一场景随讲解逐步展开。只用获授权的素材，缺少资料时集中询问。优先使用已确认的配音，按实测人声校准字幕和动效。没有人声时先交付分镜或静音预演，另行授权后才能调用付费配音。不要把示例音或测试画面用作正式素材。

使用随包引擎预览和导出，在 outputs/brand-event-video/ 下独立保存项目。检查手机画幅、字幕遮挡、音画同步和转场连续帧，核验封面、正文及最后一帧的客户标识，听查旁白有无其他品牌残留。给出实际生成的 HTML 预览、MP4、可编辑工程与检查结果，说明未完成项。
