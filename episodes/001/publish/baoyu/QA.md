# No.001 发布包 QA

- 已读回上游 GitHub commit `bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c` 的两份 SKILL.md、references/articles.md、references/article-posting.md、两个转换器及微信 API/浏览器脚本的相关 CLI 参数与封面逻辑。
- 本地旧两平台 Markdown 的 Git blob SHA 与远端 `02b98c5` 对应文件一致。正文仅增加三个插画位置、路径调整、原生 frontmatter、公众号参考网址呈现方式；母稿不改。两版分别9、11张正文图，各另有1张封面。原13条参考网址集合一致。
- 14个图像文件已用 Pillow 实际解码、记录尺寸和 SHA256；八张知识图逐字节复制上一轮已生成 PNG。四张原创艺术图来自同一张 AI 四联画裁切，封面另裁2.5:1和2.35:1候选比例，原画面宽约764像素，不宣称独立高分辨率插画或平台官方最佳裁切。最终封面需实际平台预览。
- `python verify.py` 通过图像哈希、文件路径、标题字段、封面、图片顺序、参考资料数量、正文文件哈希与行动记录检查。
- 本机 `git ls-remote https://github.com/JimLiu/baoyu-skills.git HEAD` 报 DNS `Could not resolve host`，Bun 不在 PATH。未实际运行第三方转换器、创建平台草稿、登录或发表。独立正文审查尚未完成。不能以本地静态检查冒称平台可发布验收通过。
