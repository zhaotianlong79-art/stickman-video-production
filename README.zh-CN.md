# 火柴人竖屏动画制作

[English](README.md) · 简体中文

本仓库包含配音、角色部件生成、Blender 动画和字幕合成代码，以及第一集《为什么耶稣被称为拿撒勒人？》所用的英文旁白稿、角色定义与第三版分镜源码。

## 从源码制作第一集

安装 Python 3.10+ 和 Blender 4.2+。在仓库根目录运行：

    python3 kit/setup.py

Windows 上可用 py -3 替换 python3。配置脚本会寻找本机 Blender，准备 Python 依赖及语音资源，并生成 kit/env.json。首次准备模型需要网络。后续命令中的 PY 和 BLENDER 请分别替换成该文件记录的 Python 和 Blender 路径，路径含空格时加引号。

    PY kit/voice.py examples/jesus-origins
    PY kit/chars.py examples/jesus-origins
    BLENDER -b --factory-startup --python kit/render.py -- examples/jesus-origins --stills auto
    BLENDER -b --factory-startup --python kit/render.py -- examples/jesus-origins --preview --save
    PY kit/finish.py examples/jesus-origins --out episode.mp4

画格、旁白和成片均在故事目录下生成。第三版成片首次制作时约 34 秒。重新生成时，模型与运行环境可能改变配音的实际时长。初次检查可用 --preview 降低渲染开销。正式渲染时去掉该参数，并将旧画格移到其他目录。

## 代码怎么配合

| 环节 | 输入及实现 | 输出 |
|---|---|---|
| 合成声音 | 编辑 script.json 的英文台词、音色、语速和停顿。voice.py 调用 Kokoro 生成语音，并用 faster-whisper 获取词级时间。 | voice.wav 和 timing.json |
| 制作角色 | 编辑 cast.json 的服装、头饰、头发、配色和身高。chars.py 按角色绘制透明头部、表情、身体和四肢。 | cast/ 下的透明 PNG 和角色队列图 |
| 控制 Blender | render.py 加载 scene.py。studio.py 通过 Blender Python 接口搭建布景、摆放角色贴图、写入动作和相机关键帧。修改 scene.py 中的 walk、gesture、expr 或 shot 可改变表演和分镜。 | 每帧画格、镜头预览和可选 scene.blend |
| 合成视频 | finish.py 根据 timing.json 绘制同步字幕，再用 FFmpeg 编码画面并混入旁白。故事目录有可用授权的音乐时，可按脚本支持的格式加进去。 | episode.mp4 |

## Blender 桌面渲染

如果命令行启动 Blender 时发生 GPU 初始化崩溃，先打开 Blender 桌面版并保存当前工程。场景脚本会重置当前工作区，适合在新会话中运行。在 Blender 的 Python 控制台执行下列命令，将路径改成仓库的绝对路径：

    import runpy; runpy.run_path("/absolute/path/stickman-video-production/kit/render_desktop.py")["render"]("/absolute/path/stickman-video-production/examples/jesus-origins", "--preview", "--save")

渲染结束后在终端运行同一条 finish.py 合成命令。

分镜与画面检查方法见 [中文制作指南](references/workflow.zh-CN.md)。工具代码来自 [stickman-whatif-studio 上游项目](https://github.com/erickinorganico/what-if-stick-animation)，保留其 MIT 许可证。仓库附带可重建的源码，Blender 安装包、模型权重、缓存和渲染产物由各自环境生成或获取。
