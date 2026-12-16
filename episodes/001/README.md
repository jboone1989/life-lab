# 人生研究所 · No.001 制作交接包

先打开 `04-article.html` 审阅深度文章，再打开 `06-storyboard.html` 查看13场分镜与静态关键帧。`worksheet.html` 是观众可打印练习表。

制作智能体从 `10-production-spec.md` 开始，读取 `timeline.json`、`05-narration.md`、`08-assets.json` 和 `07-visual-design.md`。研究依据、限定条件和审查状态见 `01-research.md`、`02-sources.md`、`03-argument.md`、`11-review.md`。

本包为内容和视觉预制作候选稿，不包含配音、最终封面、动画或MP4。未独立审阅、未发布。先制作三段样片验证，再完成全片。

## 最新进度（v1.1）
六场旁白与诊断图已修订，13场认知任务已写入时间轴。独立审阅待补。三段可播放技术样片已生成，实际源码、元数据、复现和私有媒体存储见 [samples/QA.md](samples/QA.md)。临时配音及静态分段画面未通过正式制作门禁。原始29文件的SHA保留在历史交付清单中；修改后的文件以最新Git版本为准。

## 当前优先级（文字 v1.3）
先审阅 [文章Markdown](04-article.md)、[图文HTML源码](04-article.html) 和 [行动工作表](worksheet.html)，真实案例及反证见S12/S13，发布文字见 [12-publish.md](12-publish.md)。视频暂缓，恢复时同步最新版母稿；不要求本轮制作或重渲染。独立审查尚未完成。

## 最新文字候选 v1.4（R02）
完整文章已按叙述研究重排，先读[正文](04-article.md)、[图文HTML](04-article.html)。对照基线f6bbdb8；[R02研究](../../research/dan-koe-narrative-r02.md)。待独立审查，未正式发表，视频暂停。

## 最新文字候选 v1.5（R03）
[正文](04-article.md)与[图文HTML](04-article.html)已完成语言编辑，保留证据与方案；[R03](../../research/dan-koe-narrative-r03.md)记录语言、共鸣与传播研究。历史v1.4基线a034785可比较，独立冷读与用户发布审核未完成。视频仍暂停。

## 最新文字候选 v1.6（R04）
[正文](04-article.md)、[图文HTML](04-article.html)及[工作表](worksheet.html)增加决策信息价值及正反例；[R04研究](../../research/dan-koe-idea-r04.md)。保留v1.5历史基线75d1208；待独立与出品人审核，视频不动。

## 最新文字候选 v1.7（R06）
[正文](04-article.md)、[图文HTML](04-article.html)及[工作表](worksheet.html)完成中文语言编辑。原引文与图解保留。对照和实际改写见 [R06](../../research/chinese-editing-r06.md)，项目编辑规则见 [.agents/skills/chinese-editor/SKILL.md](../../.agents/skills/chinese-editor/SKILL.md)。未独立验收或发表；视频暂停。

## 当前图文审阅入口（R09）
[GitHub完整图文审阅](04-article-preview.md) · [新版HTML](04-article.html) · [真实电脑/手机截图、插画位置和QA](layout/README.md)。实际艺术图已进入封面及正文，母稿v1.7未改；目前仍是裁切艺术候选，待美术审核。发布智能体使用 [Baoyu包](publish/baoyu/README.md)，不把HTML当作平台稿。


## R12 共用视觉资产试验
[可编辑A02插画、独立图层导出与实际动效复现](project/visual-assets-r12/README.md)。保留原发行包及正式视频暂停状态。


## R16 全片预制作候选
[与v1.7母稿同步的13场旁白、分镜和未锁时码时间轴](project/full-video-r16/README.md)。独立候选，旧版保留。R15仍只用原四段试音文稿；正式制作须审查后切换输入。


## R17 当前全片预制作输入
[原文逐段保真的旁白与分镜](project/full-video-r17/README.md)，以04-article.md v1.7为唯一母稿。R16历史候选不用于全片旁白；旧05/06/timeline及R15保留原用途。待独立审查及实配音后锁时码。


## R18 全文阅读整改
[最新图文版v1.8](04-article.html) 与 [母稿](04-article.md)，[编辑记录](R18-edit-review.md)。R17依据旧稿，不再作现行全片旁白；等正文阅读通过再做原文适配。R15试音保持原文。


## R19 开头候选
[开头与第一节衔接试写](R19-opening-candidate.md)，[五篇原文开篇对照](../../research/dan-koe-opening-r19.md)。不替换v1.8正文，待实际阅读反馈。


## v1.9 最新全文
[图文阅读版](04-article.html)、[母稿](04-article.md)、[GitHub图文版](04-article-preview.md)、[编辑核对](R20-article-review.md)。旧发布输入、R17视频及工作表尚待同步，不得使用旧稿发布。视频暂停。


## R21 最新 v2.0
[HTML阅读版](04-article.html)、[母稿](04-article.md)、[工作表](worksheet.html)、[整改核对](R21-review.md)。[复用骨架](../../templates/article-skeleton.md)作为后续文章默认规格。旧发布包仍冻结，视频暂缓。


## R22 · PPT式视频 Demo v2

出品人已认可 [Demo v2页面式视觉形式及实测记录](project/ppt-demo-v2/README.md)。后续获授权的视频制作使用 [通用生产模板](../../templates/video-production-template.md) 和 [机器可读分镜模板](../../templates/video-storyboard.template.json)。本次仅冻结页面式制作方法与视觉方向；全片制作仍暂缓，临时合成配音不作为正式音色。


## R23 · 单一内容源与共享视觉资产回溯审计

[共享内容与视觉资产盘点](project/shared-content/README.md)记录当前v2.0母稿、文章图像/知识图、Demo v2图像及其复用差异。当前直接共享母资产数为0；Demo照片尚未迁移到仓库。该目录包含机器可读的 [content-map.json](project/shared-content/content-map.json) 与 [asset-manifest.json](project/shared-content/asset-manifest.json)。这是审计草案，不改文章母稿、不恢复视频全片，也不代表图像已通过最终审美/许可验收。


## R23 · 共享视觉母资产实际落地

- [共享视觉母资产库](visual-assets/README.md) 与 [canonical manifest](visual-assets/manifest.json)：两张高分辨率照片母图已提交。
- [更新后的图文审阅版](04-article-preview.md) 与 [HTML](04-article.html)：已接入两张共享照片和FIG-12。
- [9个内容单元与媒介映射](project/shared-content/content-map.json)；[视频8页共享资产映射](project/ppt-demo-v2/shared-assets-page-map.json)；[更新后的renderer源码](project/ppt-demo-v2/source/render.py)。
- 视频源码已接入共享资产，但旧Demo MP4没有重渲染，视频仍暂停；真实浏览器复测和独立视觉审查尚未完成。


## R24 · 79秒视觉基准与完整图像盘点

- 当前视觉基准为用户认可的79秒八页方案，不是旧98.66秒Demo。对应图像与全部候选图盘点见 [image-generation-inventory.md](project/shared-content/image-generation-inventory.md)。
- 79秒逐页映射：[storyboard-79s-page-map.json](project/shared-content/storyboard-79s-page-map.json)。
- 旧98.66秒视频页面映射已标记为过期；文章已落地的共享图片仍保留，但不能据此声称79秒版已完成共享素材整合。
- 79秒总览是参考图，不是八张独立高清母图；逐页母素材恢复/制作、排版和验收尚未完成。视频仍暂停。


## Full-length video adaptation R18

The 79-second 8-panel storyboard is a visual reference, not the full video duration. The existing 13-scene / ~12-minute narration is a condensed cut. The current full adaptation is [R18](project/full-video-r18/README.md): 26 pages, ~19:30 estimated, aligned to article v2.0 and mapped to the article's shared photos, illustrations and SVG diagrams. Rendering remains paused.
