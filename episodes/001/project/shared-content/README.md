# No.001 · 共享内容与视觉资产审计

日期：2026-12-16  
状态：**文章端共享母资产已落地，视频源码已完成共享映射；现有MP4尚未重渲染，成片级复用未完成。** 本文件记录源文件状态，不代表文章或视频通过最终内容/视觉验收。

## 权威内容源

- 当前文章母稿：[`04-article.md`](../../04-article.md)，v2.0，Git blob SHA `2f6bdc4654e9dc3b85a8d973198585d7259ce569`。
- 当前文章章节：开篇、第一至第七节、结语。
- Demo v2 使用的母稿 SHA 与此一致，因此样片的内容起点与当前文章版本相同；但它只是约99秒、8页的部分样片，不是完整文章的视频化覆盖。
- 旧 `publish/baoyu` 包中的正文仍是 v1.8，已经过期，禁止拿它当当前文章母稿；其中A02–A04三幅插画仍被当前 `04-article.html` 引用，旧A01已退出当前图文版。

## 当前资产盘点（R23更新）

### 已经持久化的共享母资产

- `IMG-001-01-HERO-REVIEW`：1672×941 WebP，已进入 `episodes/001/visual-assets/masters/`，文章开篇使用；视频目标页P01。
- `IMG-001-02-COUPLE-BUDGET`：1672×941 WebP，已进入同一目录，文章第二节使用；视频目标页P04。
- 两张图均由Demo v2源归档中的原始生成PNG规范化而来。母图SHA-256、原PNG SHA-256、尺寸、格式、来源成员及许可状态见 [canonical manifest](../../visual-assets/manifest.json)。
- 新增 [FIG-12](../../layout/figures/fig-12.svg)，文章用它展示相同收入、不同必要支出形成的累计储蓄差额；视频P02直接引用该SVG。
- 视频目标页还映射文章原有FIG-08、FIG-09、FIG-06、FIG-11，分别用于P03、P06、P07、P08。它们不再在视频渲染代码中另手工录入一份数据。

### 文章图文更新

- 当前文章母稿 `04-article.md` 仍为v2.0，SHA保持 `2f6bdc4654e9dc3b85a8d973198585d7259ce569`；本轮没有修改正文事实或论证。
- `04-article.html` 和 `04-article-preview.md` 已改用两张共享WebP母图，并增加FIG-12。当前HTML为14幅图像：5幅情境图（两张共享照片+三张旧插画）和9幅知识图。
- 原A01分岔道路插画保留在仓库，但已退出当前图文版；A02–A04仍保留使用。当前是No.001的混合视觉过渡版，不宣称这是永久品牌美术规范。

### 视频源级更新与未完成项

- 新的 [source renderer](../ppt-demo-v2/source/render.py) 已提交，直接读取[页面映射](../ppt-demo-v2/shared-assets-page-map.json)和canonical manifest；渲染前校验文章/content-map Git blob SHA、资产Git blob SHA及已登记SHA-256，不在Python代码中重复维护资产路径。它读取同一组WebP母资产和文章SVG母源。
- 原 `life_lab_ppt_demo_v2.mp4` 尚未重渲染。它仍使用归档内原始PNG和独立手绘图表；因此**当前已完成的是文章落地与视频源码映射，不是新视频成片级复用**。
- 视频仍暂停，本轮没有执行renderer。重新渲染、正式配音、独立内容/视觉审查、整片观看和发布仍未完成。
- `desk_reflection.png` 未选中：与开篇桌前场景重复，且弱匹配AI客服产出研究；P07改用FIG-06。office1/office2/stairs/mountain含预渲染文字或裁切边框，也未作为母资产。

机器可读文件：
- [canonical visual manifest](../../visual-assets/manifest.json)
- [content map](content-map.json)
- [audit pointer](asset-manifest.json)
- [visual asset library README](../../visual-assets/README.md)
- [Demo v2 shared-asset page map](../ppt-demo-v2/shared-assets-page-map.json)



## R24 · 完整图像资产盘点与视频版本纠偏（2026-12-16）

**重要纠正：此前R23视频映射使用了错误版本作为基准。** 当前会话中还存在多张此前生成的完整八页视觉方案图。去重后共找到12张唯一生成图：9张八页故事板/视觉拼图候选，3张独立电影感场景照片。此前只处理了旧工程中的两张照片，漏掉了这些图像成果。

当前应继承的是用户截图所示的 **79秒八页方案**，其对应原图为 `a_detailed_cinematic_infographic_style_scene_a_m.png`（1672×941，SHA-256 `ee7a053d32f8ac0ac44bf50b2ffea6729ec0ea4fc23665d4cc23d20e190c2ce7`）。逐图盘点、全部文件名、哈希和版本说明见 [image-generation-inventory.md](image-generation-inventory.md)；当前79秒逐页映射见 [storyboard-79s-page-map.json](storyboard-79s-page-map.json)。

旧 `life_lab_ppt_source_v2_4.zip` 的 `storyboard.json` 时长合计98.66秒，包含31个图像文件（7张源素材、8张完整页面渲染、16张两阶段揭示帧）。它是旧版本工程，不是79秒版的原始工程。旧版页面映射 [shared-assets-page-map.json](../ppt-demo-v2/shared-assets-page-map.json) 已标记为SUPERSEDED，渲染门禁保持关闭。旧文章图文中已使用的两张WebP母图和FIG-12仍保留，不因此自动撤销；但它们不再自动代表79秒视频页面的最终视觉资产。

79秒总览图是合成分镜参考，不是八张独立高清母图。不能直接裁切它来冒充正式页面素材；必须逐页恢复/制作无字场景母图，再用SVG/代码重排中文、数字、图表和标签。P01–P08的任务、时间区间和缺失资产状态以新的79秒page map为准。

本次新增的盘点文件纠正了版本事实，但尚未完成79秒版八张独立母图的提取、制作和审查；视频仍暂停，未执行渲染。


## R25 · 完整视频R18与跨媒介映射（2026-12-16）

**纠正时长基准：79秒八页图不是完整视频。** 它只是当前视觉方案的拼图参考。根目录13场景、约12分钟旁白也是压缩版；其约3,195个汉字没有覆盖文章v2.0全部论证。R17虽有更长旁白，但其权威源是文章v1.7，不能直接当作当前版本。

当前已建立 [Full Video R18](../full-video-r18/README.md)，以文章v2.0为权威源：
- 26个知识页面；
- 约4,349个实际朗读汉字；
- 按约240字/分钟并为每页预留短暂停留，初估19分30秒，预计约18–21分钟；
- 覆盖净财富核算、家庭起点、住房券研究、工资形成、WorkAdvance、能力/经济反馈、财富与流动性、AI研究、三层结构、沉没成本、信息价值及三十天试验。

已建立完整 [旁白](../full-video-r18/05-narration.md)、[分镜](../full-video-r18/06-storyboard.md) 和 [内容—视觉映射](../full-video-r18/content-visual-map.json)。R18将文章现有14项视觉资产（2张共享WebP照片、3幅编辑插画、9幅SVG图表）映射到26页；同一母资产跨文章与视频引用同一asset ID。9张八页拼图候选仍作为视觉参考，不直接裁切或将烘焙文字当作事实；其中79秒图只负责视觉方向。

**执行边界：** 当前视频MP4尚未重渲染，实际跨媒介成片复用数仍为0；R18只是完整旁白/分镜与资产映射草案。正式配音后重锁时间码，视频全片渲染门禁继续关闭，仍需出品人单独授权。
