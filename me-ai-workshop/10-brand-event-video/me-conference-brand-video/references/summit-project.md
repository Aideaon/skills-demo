# Google Cloud 大会 30 秒品牌片

## 入口与资产

从 `~/Documents/ChatGPT/短视频skill` 工作区运行命令。该版项目在 `exports/google-cloud-summit-motion-v8/`，横屏 1920×1080，30 fps，900 帧。打开 ME Studio 项目页 `http://127.0.0.1:8896/#project=google-cloud-summit-motion-v8`。

| 入口 | 用途 |
| --- | --- |
| `preview.html?en&geo&full-voice&sfx&motion-detail` | 同源有声预览，保留字体、素材和脚本相对路径 |
| `motion.js` | Canvas 绘制、场景锚点映射及播放交互 |
| `voice/en/geo-full-orus-brand.wav`、`voice/en/geo-narration.txt` | Gemini 3.8 Flash TTS Orus 的整段英语原声和定稿 |
| `voice/en/geo-full-bilingual.srt`、`geo-full-timing.js` | 独立双语字幕和播放器时间数据 |
| `voice/en/geo-full-sfx-effects.json` | 21 个动作落点、音效来源及分轨变化 |
| `brand-assets/provenance.json`、`image-script-map.md`、`ui-audit.md` | 标识出处、配图关系和已验证范围 |
| `me-google-cloud-v8-mg-english-geo-motion-detail.mp4` | 本次登记的完整成片 |

开场以工具卡和设问进入合作品牌，随后展示 Aideaon 开箱即用平台与 ME 定制实施。Muse 作图卡用 Nano Banana 2.1，视频卡用 Omni 1.2 Flash。已有卧室图及本地 Canvas 镜头预演用于解释首帧交接。GEO 镜头用「家居品牌Brand A」和 `brand-a.example/bedroom` 区分示意与真实结果。定制段由团队合影交接到权限文档，经 Gemini 架构进入企业知识助手。尾卡口号保持一行，`further` 的延伸线随旁白出现。

## 重新构建与检查

仅在已有原声需要恢复混音、字幕或时间轴时运行：

```sh
python3 exports/google-cloud-summit-motion-v8/voice/en/build-geo-full-version.py
```

从同源 HTML 重新导出：

```sh
node scripts/render-summit-motion.cjs --v8 --mg --seo --color --muse --sound \
  --beat --rhythm --english --clean-captions --english-room --opening-sync \
  --title-alignment --outro-flow --ai-tools --subtitle-space --outro-type \
  --logo-focus --single-line-outro --team-scene --tool-spacing --geo \
  --full-voice --sfx --motion-detail
```

早期的 `--seo` 是到达 GEO 组合的历史参数。当前版音轨从 `me-google-cloud-v8-mg-english-geo-full-sfx.mp4` 读取 AAC 并逐流复制；重建前确认该依赖存在。脚本会替换同名输出，发新版时先按用户选定的版本路径保留底稿。如果仅换混音，用 FFmpeg 复制已有 H.264 画面并替换 AAC。

在命令末尾加 `--check`，通过 `SUMMIT_CHECK_TIME` 指定目标镜头的动态时点，检查桌面与 390px。三个优先抽样点为 11–13 秒作图至视频、16–19 秒团队至权限接入、27–30 秒片尾动效及停留。FFmpeg 完整解码与 ffprobe 参数都通过后，对旧版和成片比较应复用音轨或视频流的哈希。全片听感与会场投影需要实际试听和场地复核。

## ME Studio

复用固定 8896 本地服务。按 `/api/health` 和监听进程确认服务身份，从项目根运行 `python3 scripts/build-console-catalog.py`，再在页面刷新目录。由项目展示配置确定这支片登记的 MP4 和 HTML 入口，校验卡片详情的播放、下载、Skill 链接及参考文档。
