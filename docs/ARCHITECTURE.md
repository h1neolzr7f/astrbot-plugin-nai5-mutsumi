# System Architecture (`astrbot-plugin-nai5-mutsumi`)

```mermaid
flowchart LR
    MSG["QQ / AstrBot 指令 (出图 / 反推 / 反推漫画)"] --> MAIN["main.py (意图路由 & 角色表 oc_characters.json)"]
    MAIN --> SKILL["skill/ 提示词与分镜规范注入"]
    MAIN --> LAYOUT["manga_layout.py (LAYOUT JSON 解析 → A1-E5 坐标映射 & 防串格)"]
    MAIN --> QUOTA["quota.py (GroupQuotaStore SQLite 分群日配额 & 自动跨日重置)"]
    LAYOUT --> NAI["NovelAI V5 / ppnai 接口"]
```

- **测试覆盖**：33 项自动化单测覆盖坐标反演、非对称分格分类、对白清洗、多线程配额原子性与旧库热迁移（`make test`）。
