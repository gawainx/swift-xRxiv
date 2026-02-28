# bioRxiv 与 medRxiv RSS/Atom 订阅源调研报告

## 1. 概述
bioRxiv 和 medRxiv 提供基于 XML 的 Atom 1.0 订阅源。这是一种标准化的论文分发方式，非常适合用于“每日更新”推送、邮件提醒或实时监控特定研究领域的动态。

## 2. 核心 URL 构造规则

订阅源 URL 遵循以下模式：
`https://connect.[server].org/[server]_xml.php?subject=[category]`

- **server**: `biorxiv` 或 `medrxiv`。
- **category**: 学科分类名称。
    - 空格替换为下划线（例如：`cell_biology`）。
    - 组合订阅使用加号（例如：`bioinformatics+genomics`）。
    - 全库订阅使用 `all`。

## 3. 核心订阅源入口 (示例)

| 场景 | bioRxiv 订阅地址 | medRxiv 订阅地址 |
| :--- | :--- | :--- |
| **全库最新** | `https://connect.biorxiv.org/biorxiv_xml.php?subject=all` | `https://connect.medrxiv.org/medrxiv_xml.php?subject=all` |
| **生物信息学** | `https://connect.biorxiv.org/biorxiv_xml.php?subject=bioinformatics` | - |
| **流行病学** | `https://connect.biorxiv.org/biorxiv_xml.php?subject=epidemiology` | `https://connect.medrxiv.org/medrxiv_xml.php?subject=epidemiology` |

## 4. 数据格式与元数据
订阅源采用 **Atom 1.0** 格式。每个 `<entry>` 包含以下关键元数据：
- `<title>`: 论文标题。
- `<link href="...">`: 论文在网站上的永久链接。
- `<id>`: 论文的 DOI 或唯一标识符。
- `<updated>`: 最后更新时间。
- `<summary>`: 论文摘要。
- `<author><name>`: 作者列表。

## 5. 订阅模式 vs. REST API

| 特性 | RSS/Atom 订阅模式 (XML) | REST API 模式 (JSON) |
| :--- | :--- | :--- |
| **主要用途** | 实时获取“最新”的 30 篇文章。 | 历史数据检索、统计、批量收割。 |
| **解析难度** | 需处理 XML 命名空间，结构标准。 | 直接使用 JSONDecoder，结构扁平。 |
| **触发机制** | 适合轮询（例如每 6 小时一次）。 | 适合按需查询。 |
| **内容丰富度** | 侧重标题、摘要、DOI。 | 提供引用计数、PDF 路径等深度元数据。 |

## 6. 开发决策建议
1. **引入 XMLCoder**：由于订阅源是 Atom 1.0 格式，建议在项目中引入 `XMLCoder` 库。它允许我们将 XML 数据直接映射到 Swift 的 `Codable` 模型中，与 JSON 解析逻辑保持一致。
2. **定义 Atom 模型**：
   ```swift
   struct AtomFeed: Codable {
       let entries: [AtomEntry]
   }
   struct AtomEntry: Codable {
       let title: String
       let summary: String
       let id: String // DOI
       let updated: Date
   }
   ```
3. **混合模式策略**：
   - 使用 **Atom 源** 获取最新的论文 ID。
   - 使用 **REST API** 根据 ID 获取该论文的更详细信息（如果需要）。

---
*报告生成日期：2026年2月28日*
