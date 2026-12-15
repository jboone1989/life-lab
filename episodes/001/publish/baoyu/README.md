# No.001 · Baoyu 双平台发布包

文章：努力了十年，经济处境却没改善？先找出回报卡在哪里

母稿 v1.8，来源 life-lab commit `66b215b8174efe455ac1b353fcd27b74a1aac559`。本包直接包含两篇完整 Markdown、独立封面、所有引用的图像、发布元数据及校验清单；无外部图床依赖。无需另找图片或重写正文。

## 入口

| 平台 | 原生 Skill 输入文件 | 正文图片 | 封面 |
|---|---|---:|---|
| X Articles | `x-article.md` | 9（3插画+6知识图） | `assets/cover-x.jpg` |
| 微信公众号文章 | `wechat-article.md` | 11（3插画+8知识图） | `assets/cover-wechat.jpg` |

两个文件使用上游实际识别的 YAML frontmatter：`title`、`cover_image`；公众号另有 `author`、`summary`。正文图片相对于 Markdown 路径；没有重复H1。公众号参考文献保留明文网址。`assets/A01-crossroads.jpg` 为封面未裁切母版；艺术图均为 AI 生成的虚构场景，非采访照片。作者名、主题和色彩是本项目暂定设计参数。

## 1. 一次性工具准备（在有网络且获得安装权限的执行机器）

复用已经安装的同版本 Baoyu Skill，或从官方仓库检出固定版本：

```bash
# 从本发布包目录执行；克隆至包之外，不提交依赖
 git clone https://github.com/JimLiu/baoyu-skills.git ../baoyu-skills
 git -C ../baoyu-skills checkout bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c
```

读取以下两个完整 Skill 及其 references（不能只读取本文）：
- `../baoyu-skills/skills/baoyu-post-to-x/SKILL.md`（1.58.1）
- `../baoyu-skills/skills/baoyu-post-to-wechat/SKILL.md`（1.118.2）

使用本机 Bun；无 Bun 时遵循上游的 `npx -y bun` 路径（需要网络及安装许可）。若模块缺失，按上游 scripts/package.json 在各自 scripts 目录安装依赖，保留其生成的锁文件于本地，不改上游脚本。两个 Skill 的脚本路径均为 `skills/<skill>/scripts/`。项目级公众号偏好已附 `.baoyu-skills/baoyu-post-to-wechat/EXTEND.md`，默认浏览器、simple、#146B62、人生研究所；若使用用户已有配置，先核对账号及偏好，不覆盖其配置。API凭证遵循上游 api-setup.md，绝不写入发布包或Git。

## 2. 原生转换与预检（不登录、不发表）

以下在本包根目录运行，Bash 示例；Windows 智能体可使用对应 PowerShell 路径与命令。`python` 可替换为 `python3`。

```bash
python verify.py
mkdir -p preflight
B="$(cd ../baoyu-skills && pwd)/skills"
bun "$B/baoyu-post-to-x/scripts/md-to-html.ts" x-article.md --save-html preflight/x-body.html > preflight/x-article.json
bun "$B/baoyu-post-to-wechat/scripts/md-to-wechat.ts" wechat-article.md --theme simple --color '#146B62' > preflight/wechat-article.json
```

上游脚本输出实际解析 JSON：X 的 `title/coverImage/contentImages/html/totalBlocks`；微信的 `title/author/summary/htmlPath/contentImages`。对照 `publish-manifest.json`：X正文9图、公众号11图（封面单计），图片顺序及路径正确，正文及来源完整。微信 HTML 中间文件在 JSON 的 htmlPath 指定位置。请不要自行用另一套 HTML 渲染器覆盖这些输出。实际转换若失败就停止草稿操作并报告。

## 3. X：使用 baoyu-post-to-x 制作文章草稿

账号需要有 Articles 权限。按上游 SKILL 的模式选择使用授权的真实 Chrome UI：用户指定 @chrome 时用其 Chrome 插件；其他情况优先可用 Computer Use，只有符合上游切换条件时才使用 CDP fallback。

UI 路径：打开 `https://x.com/compose/articles`，使用转换 JSON 的标题和封面，按原生脚本复制 HTML 到剪贴板；在原生编辑器粘贴。按 `XIMGPH_N` 顺序使用 Insert → Media → Add photos or video 上传对应图，逐个删除剩余占位符。核对正文9图、封面、来源链接及预览。具体 UI 步骤以固定版本 `SKILL.md` / `references/articles.md` 为准。

若选择并获准使用上游 CDP fallback（不带 --submit）：

```bash
bun "$B/baoyu-post-to-x/scripts/x-article.ts" x-article.md --cover "$(pwd)/assets/cover-x.jpg"
```

不在本包中自行实现浏览器自动化，不绕过登录或安全限制。不要在未获最终确认前点击 Publish 或传入 --submit。

## 4. 微信公众号：使用 baoyu-post-to-wechat 制作文章草稿

优先使用上游 Markdown 输入，**不要先转换成自制 HTML 再交给发布脚本**。正文引用默认采用上游的底部引用处理。

若用户已授权公众号 API 凭证，且当前出口 IP 满足白名单，调用官方草稿接口路径：

```bash
bun "$B/baoyu-post-to-wechat/scripts/wechat-api.ts" wechat-article.md --theme simple --color '#146B62' --cover "$(pwd)/assets/cover-wechat.jpg"
```

该固定版本的 API 路径调用 `draft/add`，结果为草稿 media_id，不是公开发表。检查草稿箱是否已有同一期，避免重复；无凭证/白名单权限不要猜测或索取明文密钥。若需 remote-api，必须已有用户授权的远端主机与 SSH 配置，按官方说明执行，不擅自建立隧道。

默认浏览器路径（已有用户授权的 Chrome 环境）：

```bash
bun "$B/baoyu-post-to-wechat/scripts/wechat-article.ts" --markdown wechat-article.md --theme simple --color '#146B62' --author '人生研究所'
```

该脚本读取正文、标题、摘要并处理 WECHATIMGPH 占位符。上游浏览器脚本无 --cover 参数：在公众号编辑器单独选择 `assets/cover-wechat.jpg`、检查平台裁切、检查摘要和作者；核对11张正文图与13组来源。完成后按编辑器保存草稿。该版本浏览器脚本的 --submit 表示保存草稿，不是正式发表；为避免在封面设置前误保存，本包默认不使用它。不要群发或公开发布，直到用户确认。

## 5. 验收与发布

执行智能体必须实际检查：标题只出现一次；封面裁切可读；图片数量、顺序、清晰度正确；不存在 XIMGPH/WECHATIMGPH；段落、列表、加粗、来源网址及行动记录完整；公众号摘要和账号正确。记录两个平台的实际草稿链接/编号及预览截图。独立内容审查和出品人最终批准仍待完成；批准后才可按平台正式发表，返回正式链接。

R18正文已同步并更新哈希；R10新版PNG尚待导出，完整本地校验及 Baoyu 原生转换器仍需重跑：本环境 Bun 未安装、GitHub 网络 DNS 解析失败，亦无两平台登录。不是已经保存的草稿。附带 QA.md、manifest 和校验器可使接手的智能体无需重新准备素材，只补运行环境与平台预览。
