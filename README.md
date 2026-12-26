# GitHub Trending 每日QQ推送机器人
自动抓取GitHub每日热门仓库，自动翻译成中文简介，每天定时推送到你的QQ，无需自己的服务器，完全免费部署。

## 🚀 快速部署步骤

### 1. 准备QQ推送通道（Qmsg酱）
1. 打开 [Qmsg酱官网](https://qmsg.zendee.cn/)，使用你的QQ扫码登录
2. 登录后在控制台页面：
   - 选择一个推送机器人（推荐选择「普通机器人」即可）
   - 在「QQ号码管理」中添加你要接收消息的QQ号，点击保存
   - 复制你的 `KEY`（接口地址里的那串字符）保存好

### 2. 部署到GitHub
1. 下载本项目部署包，解压后在GitHub上新建一个仓库（仓库名随意，比如`github-trending-qq-bot`）
2. 将解压后的所有文件（包括`.github`隐藏文件夹）上传到你新建的仓库中
3. 进入仓库的 `Settings` -> `Secrets and variables` -> `Actions` 页面
4. 点击 `New repository secret`，依次添加两个密钥：
   - 第一个：
     - Name: `QMSG_KEY`
     - Secret: 粘贴你刚才从Qmsg酱复制的KEY
     - 点击 `Add secret` 保存
   - 第二个：
     - Name: `QQ_NUMBER`
     - Secret: 填写你要接收消息的QQ号（纯数字，不需要加引号）
     - 点击 `Add secret` 保存

### 3. 测试运行
1. 进入仓库的 `Actions` 页面，选择左侧的 `GitHub Trending 每日QQ推送` 工作流
2. 点击右侧的 `Run workflow`，选择分支后点击绿色的 `Run workflow` 按钮手动触发一次
3. 等待1-2分钟，你的QQ就会收到一条测试推送，说明部署成功！

## ⚙️ 自定义配置
你可以修改 `main.py` 开头的配置项来自定义机器人：
```python
# 每次推送的仓库数量（可改成1-3任意数字）
NUM_REPOS = 3
# Trending页面地址：指定语言，例如只看Python热门项目改为：
# TRENDING_URL = "https://github.com/trending/python?since=daily"
# 其他语言：java, go, javascript, rust, typescript等
TRENDING_URL = "https://github.com/trending?since=daily"
```

修改推送时间：编辑 `.github/workflows/run.yml` 中的cron表达式：
- `0 1 * * *` 表示UTC时间1点（北京时间9点）推送
- 例如想改成每天晚上8点（UTC时间12点），改为 `0 12 * * *`
- 在线cron表达式生成工具可以搜索「cron生成器」自行换算时间

## 📱 推送效果
每天你将在QQ收到类似格式的消息：
> 🔥 今日GitHub热门仓库推荐
> 
> 【1】xxx/xxx
> 🔗 仓库地址：https://github.com/xxx/xxx
> 📝 项目简介：xxx
> 💻 主要语言：Python
> ⭐ 总Star数：12.5k
> ✨ 今日新增：300 stars today
> 
> ------------------------
> 【2】xxx/xxx
> ...

## ❓ 常见问题
1. **为什么没有收到QQ推送？**
   - 检查Qmsg后台是否已经添加了你的QQ号本到接收列表
   - 检查两个Secrets是否配置正确：QMSG_KEY和QQ_NUMBER有没有填错
   - 去Actions页面查看运行日志，看是否有报错信息
   - 确保你添加的QQ号已经和Qmsg机器人成为好友（按照Qmsg官网提示添加好友）

2. **可以推送到QQ群吗？**
   可以，在Qmsg后台添加QQ群号，然后把QQ_NUMBER环境变量改成群号即可（需要把机器人邀请进群）。

3. **翻译失败怎么办？**
   脚本内置了降级逻辑，翻译失败时会自动使用英文原文，不会影响推送。


## 写在最后
1.本插件（姑且算作插件）由AI制作，本人没有参与任何代码检查、修改，仅作为一种娱乐或者说是体验github。

2.本插件现存问题有如：无法直接推送至QQ，欢迎大家提供Issues。

3.作者还是高中生，制作此项目初衷是希望借鉴到dithub的优秀作品，而非盈利、引流，也没有时间手搓代码，但仍旧感谢大家的喜欢、按需使用。
