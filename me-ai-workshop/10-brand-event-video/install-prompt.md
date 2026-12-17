# 品牌活动视频生成｜Anti 安装与实操提示词

## WP06-01 安装品牌活动视频生成 Skill

请在当前 Antigravity 工作空间安装或更新「品牌活动视频生成」Skill（me-conference-brand-video v1.2.1）：
https://github.com/Aideaon/skills-demo/tree/main/me-ai-workshop/10-brand-event-video/me-conference-brand-video

获取完整 Skill 子目录，保留 SKILL.md、references、templates、install.py 与 engine 的目录结构，记录实际来源 commit。自动定位 Antigravity 实际加载的 Skill 目录，优先使用当前工作空间的 .agents/skills；同版本且可用则复用，更新时保留备份。安装时须显式指定该 Skill 父目录，例如从下载的包目录运行 python3 install.py --destination "<当前工作空间>/.agents/skills"，避免误装到其他位置。

按 Skill 文档检查 Python 3.10+、Node 22+、FFmpeg、ffprobe 与 Chrome/Playwright，复用已有依赖，自动解决可在项目或用户缓存内处理的问题；缺少系统级工具、权限或网络时集中说明必要操作。在实际已安装的 Skill 目录中运行 node engine/run.cjs doctor；如缺少本地浏览器依赖，在该已安装目录运行 node engine/run.cjs doctor --setup 后复查。本步仅完成安装及必要检查，不制作客户视频，不要求 GCP、GE、BQ、MCP 或付费模型凭据。

报告实际安装路径、版本、来源 commit、环境检查结果和当前窗口是否已加载；仅复制文件不代表 Anti 已加载成功。

## WP06-02 品牌活动视频生成

请调用已安装的「品牌活动视频生成」Skill（me-conference-brand-video），为我提供的品牌及活动制作一条 15–30 秒、16:9 的品牌活动短片。

按 Skill 简报确认品牌、活动、目标受众、传播主张、语言及可用素材；资料不足时集中提问，或按我确认的假设用虚构品牌和合成素材演示。先给出旁白/屏显、逐镜分镜、声画节奏及素材方案，确认一次后完成同源 HTML 预览和 MP4 导出。复用已有品牌资产，仅使用已获授权的素材；未经授权不使用真实客户数据、合作关系、客户 Logo 或付费生成服务。无真实证据时标为示意，不编造结果或合作背书。

按实际情况使用随包本地渲染引擎完成画面、字幕和音轨（如有）及技术 QA；如果依赖、素材或授权不足，先交付可以核验的阶段成果，明确尚未完成的输出。保存到当前项目的 outputs/brand-event-video/ 下的独立项目目录，给出实际生成的预览、MP4、SRT（如有）及可继续编辑的工程文件路径，简要说明已通过和未执行的验收项。不要将离线示例当作品牌正式成片。
