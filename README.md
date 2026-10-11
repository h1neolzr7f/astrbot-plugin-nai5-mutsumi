# astrbot-plugin-nai5-mutsumi（NAI5 睦画）

AstrBot 插件：用自然语言指令调用 NovelAI 出图，并支持单图反推与多格漫画反推。

稳定快照标签：`v1.4.23-stable`（线上常用的漫画反推 LAYOUT 版；新功能请开分支 / PR，合并前勿覆盖此 tag）。

## 功能

| 指令 | 作用 |
| --- | --- |
| `nai5` / `睦画` | 按描述生成提示词并经 ppnai 串行出图（默认 NAI5） |
| `nai5反推` / `睦画反推` | 对同条或回复中的图片做反推后出图，可附修改要求 |
| `nai5反推漫画` / `睦画反推漫画` | 多格漫画反推：几何 `LAYOUT` → A1–E5 分镜提示 |
| `nai5额度` / `出图额度` | 查看当前群 NAI5 成功次数 |
| `nai5额度重置` | 管理员重置群额度（可选指定 gid） |

其他行为（见插件配置与 `metadata.yaml`）：

- 全局同时只画 1 张；忙时排队提示。
- 群聊每群成功 NAI5 默认上限 40 张，超出静默降级到 `nai-diffusion-4-5-full`；私聊不受限。
- 依赖 AstrBot Provider（默认 `deepseek`）写提示词，再交给 **ppnai** 插件调用 NovelAI。
- Skill 目录含 `SKILL.md`（及成人管线说明）；好感 / 场景规则由插件内部约束。

## 依赖

- 已运行的 [AstrBot](https://github.com/Soulter/AstrBot)（本插件声明平台：`aiocqhttp`）
- 已安装并可全局调用的 **ppnai** 插件（NovelAI 出图）
- 已配置的 LLM Provider（默认 id：`deepseek`）
- NovelAI 访问令牌：在 ppnai / AstrBot 配置中由使用者自行填写，**不要**写进本仓库

插件目录内 `requirements.txt` 无额外 pip 钉死依赖，复用 AstrBot / ppnai 环境。

## 安装

```bash
git clone --branch v1.4.23-stable https://github.com/h1neolzr7f/astrbot-plugin-nai5-mutsumi.git
# 将插件与 skill 拷入 AstrBot 数据目录（容器名按你的部署修改）
docker cp astrbot_plugin_nai5_mutsumi/. astrbot-nai:/AstrBot/data/plugins/astrbot_plugin_nai5_mutsumi/
docker cp astrbot_plugin_nai5_mutsumi/skill/. astrbot-nai:/AstrBot/data/skills/nai5-mutsumi/
```

也可在 AstrBot 插件管理中加载本仓库的 `astrbot_plugin_nai5_mutsumi/` 目录。配置项见 `_conf_schema.json`（启用开关、Provider、默认尺寸、群额度、模型名等）。

## 自测

```bash
cd astrbot_plugin_nai5_mutsumi
python3 -m unittest discover -s tests -v
```

更多变更说明见 `astrbot_plugin_nai5_mutsumi/CHANGE.md` 与包内 `README.md`。

## 免责声明

- 本项目为**非官方**社区插件，与 NovelAI / Anlatan、AstrBot 官方、任何即时通讯平台均无隶属或授权关系。
- 出图会消耗你自己的 NovelAI / LLM 额度；请遵守服务条款、当地法律与平台规则，勿用于违法或侵权内容。
- 仓库不包含访问令牌、密钥或私人对话记录；请只在本机 / 机器人配置里填写凭据。
- 软件按「现状」提供，作者不对使用后果承担责任。

## 许可证

[MIT](LICENSE)
