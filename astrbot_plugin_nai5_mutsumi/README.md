# NAI5 睦画（astrbot_plugin_nai5_mutsumi）

指令：`nai5` / `nai5反推` / `nai5反推漫画`。DeepSeek（可配）写提示词 → ppnai NovelAI 串行出图。

漫画反推使用 `LAYOUT` 几何中间表示映射 A1–E5。完整安装、依赖与免责声明见仓库根目录 [README.md](../README.md)；变更见 [CHANGE.md](CHANGE.md)。

```bash
python3 -m unittest discover -s tests -v
```

Skill 在 `skill/`。整目录可放入 AstrBot 的 `data/plugins/` 与 `data/skills/nai5-mutsumi/`。
