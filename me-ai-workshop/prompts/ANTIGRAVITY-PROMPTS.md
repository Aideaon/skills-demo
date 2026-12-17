# Antigravity 实战完整 Prompt 手册

版本 V0.9.4 · 2026-12-17 · 当前工作包顺排为 WP01–WP07：WP02 导入 BQ，WP03 企业业务系统接入为选做项，WP06 为品牌活动视频生成，WP07 为 Anti 咨询与 HTML 方案。分析 Agent 可使用数据仓库（BQ）、业务系统（MCP）或两者；旧 GE 场景提示词已归档。原版咨询流程据用户反馈已测试，HTML 改造版的 Anti 端到端待实测。

同一客户使用同一工作空间，各任务可新建会话。按 WP01 → WP02 → WP04 → WP05 → WP06 跟练；需要业务系统数据时在 WP04 前选做 WP03，下午场直接使用 WP07。客户云环境在首次需要时确认并保存；WP06 本地视频制作和 WP07 本地咨询与 HTML 输出不要求云环境。复制对应指令即可。Anti 自动完成实现和排错，必要登录由客户手动完成；环境确认后复用，不重复审批执行计划。详细分析规则由 Skill 承担，不把历史报错逐项变成客户前置条件。

## WP01｜安装与体验 ME PPT Skill

### WP01-01 安装指令

请为当前 Antigravity 安装或更新 aidea-ppt-me：
https://github.com/Aideaon/skills-demo/tree/d7d331e7c36518162702b3940a485101a065dad4/me-ai-workshop/01-ppt-skill/aidea-ppt-me
使用公司仓库固定 commit d7d331e7c36518162702b3940a485101a065dad4（v0.3.0）。只安装链接中的 aidea-ppt-me 子目录，保留完整目录结构。

自动定位 Anti 实际使用的 Skill 目录，按该版本文档安装 Node/Python 依赖并配置可用解释器，保留已有自定义内容和备份；已安装且可用则复用。正常项目依赖和安装问题自行解决，需要系统级变更或覆盖用户内容时再说明。

运行 npm run check，简短报告安装位置、版本和实际可用状态。本步只完成安装，不生成 PPT；无需登录 GCP 或重复确认安装计划。

### WP01-02 生成测试稿

请调用 aidea-ppt-me，为 ME Workshop 生成2–3页可编辑16:9 PPTX（ME2026 / talk），受众为企业管理层。主题是虚拟消费品企业的销售趋势与库存分析，不编造经营指标。

先给逐页内容与视觉方案，确认一次后生成并完成 QA，交付文件及简短检查结果。

## WP02｜将虚拟经营数据导入 BigQuery

### WP02-01 数据导入指令

请将以下目录中的五份企业模拟经营数据文件（CSV）导入 BigQuery：
https://github.com/Aideaon/skills-demo/tree/d7d331e7c36518162702b3940a485101a065dad4/me-ai-workshop/03-demo-data

先读 workshop-context/environment.md，使用客户确认的数据项目；没有记录时一次确认目标并保存。默认建议独立数据集 shopify_demo，区域按客户环境确定。需要登录时打开浏览器由我手动完成，成功后继续；权限不足请说明，不改用其他项目。

本指令授权建集、建表及加载数据。读取 README 和数据字典，自动完成依赖、Schema 和导入；已有相同且完整数据则复用，遇到不同内容的同名表先询问，保留其他数据。

实际校验行数：products 536、customers 1359、orders 1904、order_items 2679、inventory 3120，并核对主外键、金额及库存平衡。自动解决常规执行问题，不逐表确认，不为报告重复加载。

保存 workshop-context/bigquery-import-result.md：实际项目、数据集、区域、完整表名、行数、已有 Job ID 及校验状态。只有实际入仓校验通过才标成功，简短汇报结果，供新会话直接使用。

## WP03｜企业业务系统接入与查询（可选）

仅在需要查询业务系统的当前数据时接入。跳过此步骤，仍可使用 BQ 完成 WP04 分析和 WP05 Agent 创建。

### WP03-01 远程连接与首次查询

```text
请按 https://github.com/Aideaon/skills-demo/tree/d7d331e7c36518162702b3940a485101a065dad4/me-ai-workshop/02-shopify-mcp/anti-install#wp03-zFawzHLxONnsvINMW4sYeg 的 README 安装 me-shopify（保留 # 后的授权片段，用标准输入自动传入），查询 5 件 ACTIVE 商品的变体价格、币种和可售库存件数，展开第一件全部选项。
```

### WP03-02 后续查询体验

请用已连接的 me-shopify 回答我的商品问题。查询当前价格、选项和库存时，按变体读取 inventoryQuantity 并核对库存跟踪状态，注明实际查询时间。未跟踪或无权限时如实说明，不用可售状态代替库存件数。仅执行只读查询。

## WP04｜安装并使用企业经营分析 Skill

### WP04-01 安装并测试经营分析 Skill

请在当前 Antigravity 工作空间安装或更新完整 me-ecommerce-analysis v0.2.3 及 references：
https://github.com/Aideaon/skills-demo/tree/d7d331e7c36518162702b3940a485101a065dad4/me-ai-workshop/05-data-analysis/me-ecommerce-analysis

自动安装并保留自定义内容，已可用则复用。复用 workshop-context/environment.md 中已确认的数据源：数据仓库（BQ）、业务系统（MCP）或双源。仅选择 BQ 时读取并核对 bigquery-import-result.md；仅选择业务系统时复用已授权的 MCP 连接，不要求 BQ 导入记录。未指定时优先使用已就绪的 BQ；若只有业务系统已获授权且可用，则使用该系统。没有可用数据源时再说明缺少什么。必要登录由我手动完成，随后继续。

调用 Skill 回答我的经营问题；未给具体问题时，在所选数据源支持的范围内给出概览。使用 BQ 分析历史数据时无需接入业务系统。仅使用业务系统时无需连接 BQ。仅在我选择双源且问题确需关联时使用两边。业务系统接入为可选项，不为未选择的来源安装工具、索取凭据或执行检查。缺少本题必要字段时说明限制，不把历史快照当实时数据。

按 Skill 核对期间、订单粒度与商品/变体关联，交付直接结论和必要来源。已有查询信息自动保存到 workshop-context/business-analysis-result.md；联合结果另存 combined-analysis-result.md。不额外跑全套测试或写长篇验收。

### WP04-02 日常经营分析

请使用已安装的 me-ecommerce-analysis 回答我的经营问题，复用当前客户环境和已选择的数据源：数据仓库（BQ）、业务系统（MCP）或双源。业务系统接入为可选项，不为未选择的来源安装、连接或索取凭据；仅在选择双源且问题需要时联合查询。只回答实际数据支持的范围，直接完成授权只读分析并给出结论；必要登录由我手动完成。不重复安装、导入或跑全套测试。

## WP05｜创建 Agent，发布至 GE 并输出 PPT

### WP05-01 创建并发布企业经营分析 Agent

请将 me-ecommerce-analysis v0.2.3 及完整 references 封装为「ME 企业经营分析助手」，自动部署到 Agent Runtime 并发布到 Gemini Enterprise：
https://github.com/Aideaon/skills-demo/tree/d7d331e7c36518162702b3940a485101a065dad4/me-ai-workshop/05-data-analysis/me-ecommerce-analysis

读取 workshop-context/environment.md 及已有分析交接，复用客户已确认的项目、GE 门户、使用范围和数据源模式（数据仓库、业务系统或双源），沿用 Skill 中的模式标识。仅在选择 BQ 时读取并核对导入交接；仅使用业务系统时无需 BQ 导入文件。未指定模式时优先用已就绪的 BQ，若只有业务系统已获授权且可用，则使用该系统；目标仍不明时再一次确认。需要登录时打开浏览器由我手动完成，成功后继续。

本指令授权你创建或复用工程、编写代码、安装依赖、处理兼容性、部署及注册。工程方式由你选择，无需我提供模板、锁文件或工程交接，也不用逐项确认技术方案。正常代码、依赖和部署问题查日志后自动修复；仅缺少权限、许可证、凭证或涉及超出授权/覆盖他人资源时请求必要操作。

按所选模式只配置必要的云端只读工具与受控凭证，至少一个已授权数据源即可创建 Agent：

- 仅使用数据仓库（BQ）：绑定已授权的 BQ 数据集及查询身份。无需业务系统的 MCP 连接、实例或密钥，也不探测业务系统。
- 仅使用业务系统（MCP）：绑定已授权的业务系统实例、MCP 工具及其认证。无需 BQ 数据集、导入记录或 BQ 权限。仅回答实际工具与权限支持的问题。
- 双源：仅在我选择且两边均获授权时接入两边，问题确需关联时才查询并核验映射。

未选择的数据源不作为启动、部署或验收前置，也不自动补装。历史分析走 BQ；当前商品、价格和库存以业务系统授权可查的字段为准；缺少本题必需字段时说明限制，不伪造另一来源。按 Skill 保持口径正确，不把本地连接当作云端已连接。

部署后先确认 Runtime 能回复一句简单对话，再从客户日常 GE 门户问一个所选模式支持的只读问题：仅使用 BQ 时询问指定期间的经营情况，仅使用业务系统时询问当前商品或价格；仅选择双源时才用指定商品和期间的联合问题。确认用户可见、可对话且本次选用的数据源调用成功。未启用源记为未启用，不当作失败，也不为验收强制补接。无法操作网页时给出直达链接，让我完成这一步。失败仅修复并重测相关步骤，不重复跑整套测试。

保存实际资源、版本、入口、数据源模式、已启用与未启用的来源和本次检查结果到 workshop-context/agent-deployment-result.md，复用已有调用信息。最终只交付 GE 链接、实际通过内容及剩余事项；未执行的测试不写通过。

### WP05-02 经营分析报告 PPT 指令

请调用 aidea-ppt-me，将我提供的 GE 已核验分析结果制作成5–8页可编辑 PPTX（ME2026 / report），面向企业管理层。

按结果组织经营概况、关键发现与行动建议，注明数据来源、模拟数据属性、期间、币种和必要口径，不额外查数或编造指标。先给逐页方案，确认一次后生成并 QA；缺少分析内容时提示我提供。

## WP06｜品牌活动视频生成

### WP06-01 安装品牌活动视频生成 Skill

请在当前 Antigravity 工作空间安装或更新「品牌活动视频生成」Skill（me-conference-brand-video v1.2.1）：
https://github.com/Aideaon/skills-demo/tree/main/me-ai-workshop/10-brand-event-video/me-conference-brand-video

获取完整 Skill 子目录，保留 SKILL.md、references、templates、install.py 与 engine 的目录结构，记录实际来源 commit。自动定位 Antigravity 实际加载的 Skill 目录，优先使用当前工作空间的 .agents/skills；同版本且可用则复用，更新时保留备份。安装时须显式指定该 Skill 父目录，例如从下载的包目录运行 python3 install.py --destination "<当前工作空间>/.agents/skills"，避免误装到其他位置。

按 Skill 文档检查 Python 3.10+、Node 22+、FFmpeg、ffprobe 与 Chrome/Playwright，复用已有依赖，自动解决可在项目或用户缓存内处理的问题；缺少系统级工具、权限或网络时集中说明必要操作。在实际已安装的 Skill 目录中运行 node engine/run.cjs doctor；如缺少本地浏览器依赖，在该已安装目录运行 node engine/run.cjs doctor --setup 后复查。本步仅完成安装及必要检查，不制作客户视频，不要求 GCP、GE、BQ、MCP 或付费模型凭据。

报告实际安装路径、版本、来源 commit、环境检查结果和当前窗口是否已加载；仅复制文件不代表 Anti 已加载成功。

### WP06-02 品牌活动视频生成

请调用已安装的「品牌活动视频生成」Skill（me-conference-brand-video），为我提供的品牌及活动制作一条 15–30 秒、16:9 的品牌活动短片。

按 Skill 简报确认品牌、活动、目标受众、传播主张、语言及可用素材；资料不足时集中提问，或按我确认的假设用虚构品牌和合成素材演示。先给出旁白/屏显、逐镜分镜、声画节奏及素材方案，确认一次后完成同源 HTML 预览和 MP4 导出。复用已有品牌资产，仅使用已获授权的素材；未经授权不使用真实客户数据、合作关系、客户 Logo 或付费生成服务。无真实证据时标为示意，不编造结果或合作背书。

按实际情况使用随包本地渲染引擎完成画面、字幕和音轨（如有）及技术 QA；如果依赖、素材或授权不足，先交付可以核验的阶段成果，明确尚未完成的输出。保存到当前项目的 outputs/brand-event-video/ 下的独立项目目录，给出实际生成的预览、MP4、SRT（如有）及可继续编辑的工程文件路径，简要说明已通过和未执行的验收项。不要将离线示例当作品牌正式成片。

## WP07｜Anti AI 场景咨询与 HTML 方案

### WP07-01 安装 HTML 方案技能到 Anti

请在当前 Antigravity 工作空间安装或更新 aidea-ai-consulting v0.1.0：
https://github.com/Aideaon/skills-demo/tree/d7d331e7c36518162702b3940a485101a065dad4/me-ai-workshop/08-ai-consulting/aidea-ai-consulting

使用公司仓库固定 commit d7d331e7c36518162702b3940a485101a065dad4，只获取该目录的完整 Skill 文件，包括 SKILL.md、references、scripts、assets、agents、SOURCE.md 和 LICENSE；不要安装仓库中的其他模块。仓库需要 GitHub 登录时复用已有认证，必要时让我手动登录，不索要或回显令牌。

自动定位当前 Anti 实际加载的 Skill 目录，优先安装到当前工作空间的 .agents/skills/aidea-ai-consulting。保留已有自定义内容与备份，相同版本已完整安装则复用。与原 aidea-demo-gcp 并存，不覆盖或卸载原技能。

本技能在 Anti 会话里沿用原来的需求调研与方案确认流程，最终生成独立 HTML。只为 scripts/render-report.py 确保可用的 Python 3（仅标准库），读取 SKILL.md 并检查渲染器 --help 可执行即可；不要运行保留的旧应用生成、npm 安装、云预检或部署脚本，不配置 GE、GCP、BigQuery、MCP 或额外模型凭据，也不开始业务咨询或生成客户方案。

完成后只报告实际安装路径、来源 commit、当前窗口是否已加载，以及必要的重新加载操作。仅文件已复制时不要说当前窗口已加载成功。

### WP07-02 咨询并交付 HTML

请使用已安装的 aidea-ai-consulting，与我讨论适合我们业务的 AI 落地场景。复用我已经提供的背景、资料与确认结果，沿用技能的咨询和方案设计流程；必要时按信息缺口追问，允许比较、组合或修改方向。

在我需要交付时，将当前方案生成一份可离线打开、保存和分享的 HTML 文件，给出可打开的文件链接。内容沿用当前方案，区分事实、假设、建议及待确认事项；不编造预算、工期、KPI 或系统接通状态。方案已有确认直接沿用，我要求先出一版时标为建议草稿，不为转换格式重复确认。

输出保存在当前项目的 outputs/ai-consulting/ 下，并保留用于后续修改的 plan.json。后续按我的修改更新同一方案再生成 HTML，不创建或部署 Web 应用。

---

实际分项结果见[测试日志](../08-testing/README.md)。维护者说明、历史故障及研发验收清单不作为客户执行前必须逐项满足的条件；仅按本题需要处理真实阻断。指令修订不代表实际平台测试通过。
