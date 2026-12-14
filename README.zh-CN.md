# YemaPT 搜索插件

依赖 qBittorrent 的 Nova 搜索引擎和 Python 3.9 以上版本，无需安装第三方 Python 库。

1. 在 qBittorrent 中启用搜索，打开「搜索插件 → 安装新插件 → 本地文件」，选择 `yemapt.py`。
2. 在 qBittorrent 用户配置目录中找到安装后的 `nova3/engines/yemapt.py`。将 `yemapt.json.example` 复制到**安装后的插件旁边**，改名为 `yemapt.json`。Docker 用户请保存在持久化配置卷中。
3. 在 YemaPT「个人中心 → 安全设置 → API Auth Key」创建密钥，填入配置文件的 `authkey`，无需 Bearer 前缀。也可以给 qBittorrent 进程设置 `YEMAPT_AUTHKEY` 环境变量，环境变量优先。
4. 只允许运行 qBittorrent 的用户读取配置，重启客户端，选择 YemaPT 后输入关键词。通过搜索结果的下载按钮获取种子。

每次搜索最多取五页，每页 100 条。搜索结果只保留种子 ID，复制链接到浏览器无法直接下载。下载时插件会申请临时凭证。请勿分享配置、凭证和种子文件。密钥过期后请更新配置。

在仓库目录运行 `python3 -m unittest` 即可执行离线测试。
