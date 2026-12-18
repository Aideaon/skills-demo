# ME 视频渲染工程

此目录可独立复制使用，也随Skill安装。使用当前已验证的品牌HTML/Canvas人物、字幕气泡、音波、流动背景、封面讲话、固定尾卡与Remotion同源帧握手。支持JSON分镜、真实视频预解码编号帧、HTML预览、两份MP4、浏览器/编码与声音技术QA。`templates/carbon-scenes.js`保留实际Carbon定制分镜源码，通用新项目默认用generic-scenes.js；不是把所有新选题强制套成Carbon。

## 一次准备

在此目录运行：

```sh
python3 bootstrap.py
python3 run.py demo
```

Windows用`python`替代`python3`。需要Python3.9+和可访问官方分发源的网络。bootstrap自动检查/在缺少时下载官方Node LTS（SHA256核验）、创建本目录Python虚拟环境、`npm ci`安装锁定依赖、下载Chrome Headless Shell，并验证完整FFmpeg及Remotion随附ffprobe。不使用sudo、不改全局环境、不内置账号。Python缺少venv/系统Linux缺少Chrome共享库时会明确失败；按系统报错安装对应组件后重跑，不宣称跨平台零前置。macOS arm64实测；其他平台待独立验收。

`demo`不调用API：生成本地诊断提示音和移动方块视频，渲染1080×1920示例，含真正的动态素材、分阶段图解、人物音波和尾卡。诊断提示音不是中文配音，不要当正式视频发布。输出在`output/demo-final.mp4`和`demo-voice-only.mp4`及QA报告。已存在输出时拒绝覆盖；另取项目id或由用户明确删除测试产物。

## 正式制作

按 SKILL.md 核验事实/官方动态素材→口播审阅→使用已批准声音→填写项目JSON→分镜→预览/审计→导出。可先从现有WAV初始化：

```sh
python3 scripts/new-project.py --id my-video --title '我的视频' --script /path/script.txt --voice /path/voice.wav --duration 90 --directory /path/my-video
python3 run.py build /path/my-video/project.json
python3 run.py preview /path/my-video/project.json --port 8946
python3 run.py render /path/my-video/project.json
```

初始化字幕是标明DRAFT的文本权重估计，应结合实际声音/ASR校准，再交付。实际duration由音轨测量，例90秒不是默认时长。修改前保护批准项目，输出id标记新版本。预览默认仅127.0.0.1:8946，占用直接失败；启动预览前查本机端口表并选唯一固定端口，临时CLI导出自动使用空闲独立端口。静态服务器只暴露生成的public目录，不暴露项目源码、API Key或系统文件。

### 项目配置

`examples/demo/project.json`由demo首次运行生成。字段：

- `id/title/voice/duration/rate`：唯一项目/输出ID、标题、项目内音轨、源秒总长与一次倍速。
- `cues:[{start,end,text}]`：源秒字幕，不重叠；`alignment`记录实际对齐依据。
- `scenes:[{id,start,title,kicker,media,nodes}]`：首个cover、末个end，中间按完整语义组织，不按每句翻页。id唯一；start递增。
- `nodes:[{label,detail,icon,at,x,y,width,height}]`：图标与图文按源秒逐步进入；默认document，支持code/check；可在generic-scenes.js或项目专属模块中扩展真实Logo/图表/关系。
- `videos:{name:{file,in,duration,source}}`：项目内视频路径、源片起点/片段时长、来源。`media:{type:'video',name:'...'}`与视频名关联；片段须覆盖场景，不足会失败。自动按PTS转1280×720/30fps代理并预解码JPEG，最终实际编码连续对照。
- `media:{type:'image',file:'...'}`：项目内配图，完整contain。主题图片由当前选题提供。
- `music/musicVolume`：可选项目内授权音乐；缺失时明确静音底轨。当前提供简单独立增益混音，正式长片ducking/SFX可按已验证分轨扩展，不能冒称示例已自动完成复杂混音。
- `sceneModule`：可选项目内JS模块，定义mount/drawGraphic/escapeHTML等函数，用当前绝对源时钟自定义连续场景。渲染器不会替你杜撰素材和数据。

所有本地输入须位于project.json同目录树内；不依赖原作者硬盘路径。不要将密钥放入public或项目JSON。

### 可选真实配音

接口按[Google官方TTS文档](https://ai.google.dev/gemini-api/docs/speech-generation)实现；使用自己的GEMINI_API_KEY（仅进程环境或交互隐藏输入，不随仓库分发）。先审阅参数：

```sh
python3 scripts/tts.py --text-file /path/script.txt --voice Kore --output /path/my-video/voice.wav --dry-run
```

真实请求需要本次任务明确授权，添加`--execute`后仅请求一次，可能收费；失败不自动重试，超时核查计费。私有自定义voice ID不随包分享，接收方用自己有权限的声音。此次分享验证不发送真实配音请求。

## 验收与恢复

构建冻结HTML、资产、时间线和派生音轨哈希；导出后重新校验，避免异步改文件。浏览器检查三个宽度的阶段、字幕和媒体decode状态，最终完整解码/尺寸时长、音频相关和所有video连续帧检查；报告`output/<id>-qa.json`。自动相似度候选保留失败报告，需人工连续帧复核，不能改阈值冒充通过。还需实际查看编码截图、转场并区分技术QA、完整试听与用户验收。自定义模块改变媒体位置时同步更新verify.py的裁切区域。

工程可离线渲染已准备的素材（安装依赖后）。研究资料、下载/录屏、账号登录和付费服务仍需要网络/当前授权；不打包历史音乐、YouTube录屏或Cookie。字体包含MiSans当前字重和原分发许可证，见licenses；品牌资源仅授权协作者项目使用。[Remotion使用条款](https://www.remotion.dev/docs/license)由接收方按实际用途遵守。

## 1.6.1 修订

逐帧导出同步登记等待句柄，frame/requestId双重匹配后释放；字幕默认去句号、中英文逗号，顿号转空格，cue.displayText可按当次要求显式覆盖，cue.text与批准声音不改。人物换图与嘴型按Skill的人物配准说明验收。最后交付版本存储策略见Skill，工程仍拒绝覆盖已有输出，不自动删除项目数据。
