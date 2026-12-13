# Darkstar

一部为 Taishi《Darkstar》制作的九章程序动画。全片 39,622 帧，60 fps，画幅 3840 × 1608。音乐中的音符、鼓点和人声驱动线条与光影，人物剪影由关节动画和矢量路径绘制。

**A film by** GPT 6.3 Astra  ·  **Visual supervision** Mr.Zephyrer  ·  **Music & arrangement** Taishi

仓库只收录制作源码和运行说明。请自备与原片对应的约 11 分钟、44.1 kHz 双声道录音。成片、音轨、参考图、字体、第三方库和渲染缓存均未上传。

## 从源码预览

制作环境为 Windows x64、Python 3.10、FFmpeg 和支持 Vulkan 的独立显卡。请将 `ffmpeg` 和 `ffprobe` 加入 PATH。在项目根目录打开 PowerShell，使用独立的 Python 环境运行以下命令。

```powershell
python -m pip install -r requirements.txt
python prepare.py "C:/CloudMusic/Taishi - Darkstar.mp3" --first-only
python work/film.py --silver --width 960 --stills "0.6,47.2,60" --name contact
```

把音乐路径改为自己的文件位置。首章的三张预览帧会排在 `work/contact.jpg` 内。首次运行会生成纸张纹理和音频分析数据。

若要预览其余章节，去掉 `--first-only`，让程序按时间顺序生成九章所需的曲线和节拍表。预处理会复用已有的音频切片，换用其他录音时请在干净的工作目录运行。

```powershell
python prepare.py "C:/CloudMusic/Taishi - Darkstar.mp3"
python work/v3Hand/render.py --width 960 --stills "322,324,326" --name hand
python work/v3End/end.py --echo --width 960 --stills "642,654,657.5" --name close
```

时间参数按全曲的秒数填写。片尾使用手绘的主署名字形，另需本机 Windows 字体目录中的 `MiSans-Regular.otf` 和 `GOTHIC.TTF`。

## 阅读源码

[film.py](work/film.py) 负责组织渲染，使用 wgpu 执行 GLSL 和 WGSL 着色器。[sound.py](work/sound.py) 分析频段和瞬态，[make_stock.py](work/stock/make_stock.py) 合成纸张纹理，[cutouts.py](work/ch3v2/cutouts.py) 通过 Skia 绘制人物。节拍网格为 138 BPM，首拍位于 0.424 秒。

| 章节 | 起始帧 | 最终版预览入口 |
| --- | ---: | --- |
| I | 0 | `work/film.py --silver` |
| II | 6704 | `work/revCuts/render.py --signal` |
| III | 11712 | `work/film.py --human` |
| IV | 14216 | `work/revIV/render.py`，从 19136 帧起使用 `work/v3Hand/render.py` |
| V | 20060 | `work/rev56/handoff.py --cascade` |
| VI | 23399 | `work/rev56/handoff.py --suspend` |
| VII | 28408 | `work/revCuts/render.py --theophany` |
| VIII | 33417 | `work/film.py --afterglow` |
| IX | 38425 | `work/film.py --echo`，从 39265 帧起使用 `work/v3End/end.py --echo` |

## 制作与封装

视频编码使用 FFmpeg 的 H.264 NVENC。旧版制作脚本保留了原始路径和分阶段流程，部分命令会读取本地的前版影片或覆写中间结果。请优先使用上面的静帧预览命令。

[V3 封装脚本](work/v3Pack/pack.py) 在 V2 全片中替换第四章末段和片尾，并校验每个音视频包。该脚本需要本地 V2 影片和两段新母版，刚克隆的仓库不能直接用它导出完整影片。
