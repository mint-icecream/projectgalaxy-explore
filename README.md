# 银河开发计划 · Project Galaxy

**矿船停收半年，十年内能有多少工质送到仓库？**

在自己的 AI 客户端里接入《银河开发计划》，查阅 2095 年的故事设定，或改一个条件，重跑一次太阳系采矿实验。

[探索官网](https://projectgalaxy.cn/) · [试试六个问题](EXAMPLES.md) · [查看 Skill](SKILL.md) · [数据与隐私](#数据与隐私)

**v1.2.0**　·　23 条公开资料　·　11 个只读工具　·　仅面向成年人

## Codex 快速接入

在你要使用它的项目目录中运行以下命令。第一行安装导览 Skill，第二行连接远程服务。已连接 `galaxy` 的用户跳过第二行。

```sh
npx skills@1.12.2 add mint-icecream/projectgalaxy-explore --skill projectgalaxy-explore -a codex --copy
codex mcp add galaxy --url https://projectgalaxy.cn/mcp/v1.2.0
```

以上示例使用 Codex 和第三方 Skills CLI。安装前可查看 [SKILL.md](SKILL.md)。如果不想使用 npm，下面提供手动安装步骤。

## 其他连接方式

支持远程 MCP 的客户端可直接添加以下服务。无需注册银河账号、申请密钥或在电脑上运行服务器。第三方客户端可能有自己的账号和费用要求。

| 设置 | 填写内容 |
| --- | --- |
| 名称 | `galaxy` |
| 传输方式 | Streamable HTTP |
| 服务地址 | `https://projectgalaxy.cn/mcp/v1.2.0` |
| 鉴权 | 无，留空 |

已经完成快速接入的用户可以直接[开始提问](#第一次提问)。其他用户选择下面一种方式即可。已有同名服务时先核对地址，避免覆盖原配置。

**Codex CLI**

```sh
codex mcp add galaxy --url https://projectgalaxy.cn/mcp/v1.2.0
codex mcp get galaxy
```

**Claude Code**

```sh
claude mcp add --transport http galaxy https://projectgalaxy.cn/mcp/v1.2.0
```

也可以参考 [galaxy.mcp.json](galaxy.mcp.json) 合并到支持 `mcpServers` 和 `type: http` 的客户端配置。保留其他服务条目。

**VS Code**

在命令面板中运行 `MCP: Add Server`，选择 HTTP，填入上面的地址与名称，按提示选择保存范围。首次连接时核对域名和工具列表。

## 再装导览 Skill

MCP 提供计算和检索。Skill 告诉 AI 什么时候调用哪个工具，怎样标注出处，以及何时应该追问。客户端只支持 MCP 时，可以跳过这一步，直接在问题中指定工具名。

1. 在 GitHub 仓库点 **Code → Download ZIP**，解压到本地。已下载发布包的用户直接解压即可。
2. 阅读 [SKILL.md](SKILL.md)。使用 Codex 时，在要使用它的项目里新建 `.agents/skills/projectgalaxy-explore/`，将 `SKILL.md` 放入该目录。使用其他客户端时按其技能导入说明操作。
3. 也可以使用下方命令安装。将解压得到的目录命名为 `projectgalaxy-explore`，与目标项目并排存放。在**目标项目根目录**中运行命令，通过 npm 调用第三方 Skills CLI。手动复制和命令安装任选其一。
4. 打开新会话，确认能看到 `galaxy` 的工具。只安装 Skill 时仍需完成上面的服务连接。

```sh
npx skills@1.12.2 add ../projectgalaxy-explore --skill projectgalaxy-explore -a codex --copy
```

## 第一次提问

> 用 galaxy 的 knowledge_search 查“星弦 八秒”。这段呼叫声能说明两光年外的消息八秒就能到吗？请给出资料编号和官网链接。

如果连通，你应该能看到工具调用和 [P09《星弦的八秒回响》](https://projectgalaxy.cn/#science/star/index.html)。八秒指音乐的长度，不能用它推导通信时延。

接下来把问题换成一项实验。

> 用 mining_schedule 分别试算三种到货策略。第 49 个月起停收半年，母样签收后最多存 12 个月，不用备用。按需到货、提前三批、每船提前六个月，第 120 个月末分别出厂和入仓多少吨？

| 到货策略 | 累计出厂 | 累计入仓 |
| --- | ---: | ---: |
| 按需到货 | 740.83 吨 | 719.12 吨 |
| 提前三批 | 759.16 吨 | 737.45 吨 |
| 每船提前六个月 | 781.42 吨 | 759.71 吨 |

这是虚构材料的调度试算。成品回仓需三个月，所以即便第三种方案完成了生产目标，仍有 21.71 吨在途。试着只把母样保存期改成 6 个月，再看哪种方案入仓最多。

## 检查与移除

- 在客户端查看是否列出 11 个工具。只用浏览器打开服务地址会收到 HTTP 405，工具请求使用 POST。
- 可选自检。在仓库根目录执行 `python3 verify.py`，需 Python 3.10 或更新版本，无第三方依赖。脚本只向上面的地址发送固定的公开检索词和试算参数，核对工具清单、P09 和三种排班。它不读取聊天记录或本地项目文件。
- 如果客户端提示协议不支持，确认选择 Streamable HTTP。该版本接受 `2025-03-26`、`2025-06-18` 和 `2025-11-25`。工具没有返回时，请勿把模型自行计算的数字记作实验结果。
- 移除连接可用 `codex mcp remove galaxy`、`claude mcp remove galaxy`，或在客户端删除对应服务。Skill 需另行移除，手动安装时仅移除本次新增的技能目录。

## 数据与隐私

仅面向年满 18 周岁的用户。工具只需要公开主题词、资料编号或实验参数。请勿提交姓名、联系方式、证件、密钥、私人文件或未公开作品。连接时会处理协议和网络信息。服务端不建立用户档案，不把工具参数和结果写入业务数据库。请同时了解所用 AI 客户端对聊天内容和工具调用的处理方式。

运营方为北京果柚文化传媒有限公司。可参考[豆包插件隐私说明中的服务端处理方式](https://projectgalaxy.cn/mcp/privacy.html)。其他客户端的对话、账号与记录由各自平台管理。使用反馈和隐私请求请联系 [contact@projectgalaxy.cn](mailto:contact@projectgalaxy.cn)。

本仓库提供客户端接入材料。公开资料是作品摘要，能源和采矿实验包含虚构假设，不能用于实际工程设计。作品、角色、图像和服务端模型的权利由各自权利人保留。

[Codex MCP](https://developers.openai.com/codex/mcp/) · [Claude Code MCP](https://code.claude.com/docs/en/mcp) · [VS Code MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
