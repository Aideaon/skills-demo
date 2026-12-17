# 安装与横屏渲染工程

## 一次安装

下载或解压完整 Skill，在包目录执行以下命令，将路径替换成 Antigravity 实际使用的 Skill 父目录。需要 Python 3.10+、Node 22+、FFmpeg 与 ffprobe 位于 PATH。安装器检查现有 Chrome 和 Playwright；缺少浏览器依赖时用 npm/Playwright 准备到用户缓存，需要网络。保留既有版本备份，不修改系统工具或登录账号。

```sh
python3 install.py --destination "/path/to/workspace/.agents/skills"
```

必须显式通过 `--destination` 指定 Skill 父目录，安装器自动追加 `me-conference-brand-video` 子目录，避免装入错误位置。安装后在 Antigravity 中重载 Skill（必要时新建会话），按 Skill 名调用。Playwright 优先复用 `ME_PLAYWRIGHT` 指定目录、独立用户缓存或 Node 可解析的已有依赖；缺少时安装器自动准备。已经安装的副本也可独立运行，不需要原大会工程或团队共享目录。

## 从配置到交付

以下命令从 Skill 包目录执行。输出选一个尚不存在的新目录。

```sh
node engine/run.cjs demo /path/to/offline-example
node engine/run.cjs new /path/to/my-project
node engine/run.cjs build /path/to/my-project/project.json
```

`demo` 用合成本地动态素材和诊断音，完成 HTML、SRT、MP4 和技术验收报告，不消耗付费额度。新片把所需素材放在项目目录内，修改生成的 `project.json`。在浏览器打开 `build/<id>/preview.html`，点画面或键入空格播放，可用 `?t=3.5` 到时点。锁定版本前更新项目 ID，再导出正式副本：

```sh
node engine/run.cjs render /path/to/my-project/project.json
```

项目提供分镜、静态图、编号视频帧、Logo、双语字幕、可选 48 kHz 混音和自定义绘制模块。预览和导出读取同一份生成物。已有成熟工程按其原构建命令维护。

| 配置 | 要点 |
| --- | --- |
| `id,width,height,fps,frames` | 独立版本、正偶数画幅、整数帧率与总帧数 |
| `scenes` | 按帧递增的 start；通用布局 hero、split、showcase、close；items 为 title/detail 对 |
| `captions` | 按帧定义 start/end；primary、secondary 分语言，入片文案需实测阅读 |
| `audio` | 项目内混音文件，超长会报错；短轨补尾部静音；默认无音轨 |
| `logo` | 项目内已授权标识，尾卡按原比例显示 |
| `media` | image/video 和 file；视频可从 in 秒开始，片段需覆盖镜头 |
| `sceneModule` | 项目内 JS，定义 `window.drawConferenceScene(args)`。返回 true 表示已自绘；args 包含绝对整数 frame、scene、已解码 media、logo 和绘制接口 |

技术 QA 核对能否完整解码及画幅、帧数与音轨，素材顺序仍要抽查真实编码帧。拨回已批准底稿可直接打开其生成目录。提供给他人时复制完整生成目录，MP4 和 SRT 可各自独立使用。
