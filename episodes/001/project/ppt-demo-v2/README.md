# No.001 · PPT式视频 Demo v2 记录

日期：2026-12-16  
状态：**出品人认可页面式视觉形式，可作为当前视频制作基准。** 仅确认本样片的视觉组织和低复杂度制作方式，不代表文章事实、最终配音、完整视频或公开发布已经通过验收。

## 样片结构

- 来源文章：`episodes/001/04-article.md`；本次读取到的 Git blob SHA：`2f6bdc4654e9dc3b85a8d973198585d7259ce569`。
- 8页、16:9；页数是本样片的内容选择，不是后续固定规格。
- 三幅原创生成的情境图分别用于不同页面；知识图表、数字、标签由程序独立排版。
- 每页有两个主要呈现状态；第二层信息通过短淡化过渡出现。
- 旁白和字幕与页面同步；页面结构先于动画。
- 使用生活情境图、数据对照、资产负债表、流程说明和行动页等不同视觉形式。

## 实测技术信息

由 `ffprobe` 检查实际MP4：

| 项目 | 实测值 |
|---|---|
| 时长 | 98.753424 秒 |
| 分辨率 | 1280×720 |
| 帧率 | 24fps |
| 视频 | H.264 |
| 音频 | AAC，22050Hz，单声道 |

旁白为本地 eSpeak 中文合成音，仅作技术占位；不作为正式配音标准。样片的720p/24fps参数不覆盖项目正式成片目标（1920×1080、30fps、AAC 48kHz）。

## 可复核附件指纹

以下 SHA-256 对应本次对话交付的附件：

| 文件 | SHA-256 |
|---|---|
| `life_lab_ppt_demo_v2.mp4` | `76a7a2a2759f91aaee7fa25a00c5ffb5789ddab9f786a4d99a724217d296723c` |
| `life_lab_storyboard_v2.jpg` | `9abab4a2cc7db496ae8d15d34649cc622919168a67e40f8c3c80d40d826f8cda` |
| `life_lab_ppt_source_v2.zip` | `95451004cd1e7758e1457e83e77ab7597d766d08eac5481988057966a46844ea` |

源码包包含样片专用的 `render.py`、`storyboard.json`、页面图和生成素材。该渲染脚本按No.001内容手工编写，不是通用数据驱动渲染器；本轮不把它冒称为可直接套用到任意文章的通用引擎，也不因此开发新平台。通用生产规格和页级数据合同见 [视频生产模板](../../../../templates/video-production-template.md) 与 [机器可读分镜模板](../../../../templates/video-storyboard.template.json)。

## 验收边界与后续

- 已确认：页面式组织、视觉方向、页面静态设计后再加动画的方式可接受。
- 未确认：正式旁白音色、正式成片技术质量、独立事实审查、整片内容审查、平台发布效果、留存或商业价值。
- 不固定8页、每页两阶段或每页都用照片；后续按当期文章的问题链设计。
- 全片制作仍遵守项目当前文字优先与用户授权门禁。该Demo的认可不自动恢复正式视频制作，也不授权发布或付费。
- 样片二进制与源码ZIP目前通过本次对话附件交付；本记录只保存其指纹和规格，不声称这些二进制已进入Git仓库。


## R23 · 共享内容源与视觉资产

2026-12-16，已完成No.001共享资产的源级整合：

- 两张照片母资产已进入 `episodes/001/visual-assets/masters/`，并作为WebP规范化母图：`IMG-001-01-HERO-REVIEW`用于文章开篇/P01，`IMG-001-02-COUPLE-BUDGET`用于文章第二节/P04。
- 视频源码已更新到 [source/render.py](source/render.py)，依赖见 [source/requirements.txt](source/requirements.txt)。renderer以本页映射JSON和canonical manifest为唯一资产路径来源，不再在Python中重复维护asset ID/路径；渲染前校验文章与content-map Git blob SHA、每项资产的Git blob SHA及有记录的SHA-256。它读取两张照片母图和FIG-12/08/09/06/11；P07不再使用desk_reflection，而使用与文章相同的FIG-06。
- 8页目标映射见 [shared-assets-page-map.json](shared-assets-page-map.json)，其中每页都有content_unit_ids、asset_ids与asset_refs。
- 文章与视频的图表数据不再各自手工维护；目标视频页从同一份SVG母源渲染。

**重要边界：本轮没有执行render.py，没有生成新MP4。** 原Demo v2 MP4仍是旧版本，继续使用原始PNG和程序手绘图表；新的renderer和page map只是已提交的可复现源更新。脚本有双重防误触门禁：page map中的 `render_gate.execute_render` 必须显式设为true，且运行环境必须设置 `LIFELAB_ALLOW_VIDEO_RENDER=1`。全片/样片重渲染仍需出品人另行授权。正式配音、独立内容审查、视觉审查和发布均未通过。
