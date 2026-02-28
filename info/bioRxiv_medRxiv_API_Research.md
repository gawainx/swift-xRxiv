# bioRxiv & medRxiv API 技术参考手册 (v2.0)

本手册为 `swift-xRxiv` 库的开发提供标准的 API 接口定义。

---

## 0. 基础信息
- **域名归一化 (Unified API)**: 虽然 `biorxiv` 和 `medrxiv` 各有域名，但其 API 服务是**归一化**的。
    - 开发者可以统一使用 `https://api.biorxiv.org` 作为 Base URL。
    - 数据来源由路径中的 `{server}` 参数决定（`biorxiv` 获取生物科学数据，`medrxiv` 获取医学数据）。
    - 示例：通过 `https://api.biorxiv.org/details/medrxiv/...` 获取医学论文详情是官方推荐的标准做法。
- **RSS Base URL**: `https://connect.[biorxiv|medrxiv].org` (注意：RSS 源尚未归一化，需根据平台选择对应域名)。
- **认证方式**: 无 (公开 API)。

---

## 1. 论文详情接口 (Details API)
获取预印本的元数据信息。支持日期范围、最近条数或特定 DOI 查询。

### 1.1 接口定义
- **Method**: `GET`
- **URL 模板**: `https://api.biorxiv.org/details/{server}/{interval}/{cursor}/{format}`

### 1.2 路径参数 (Path Parameters)
| 参数 | 必选 | 类型 | 说明 |
| :--- | :--- | :--- | :--- |
| `server` | 是 | String | 枚举值: `biorxiv` 或 `medrxiv` |
| `interval` | 是 | String | 1. 日期范围: `YYYY-MM-DD/YYYY-MM-DD`<br>2. 最近条数: 整数 (如 `100`) 表示最近 100 篇<br>3. 特定 DOI: 输入完整 DOI (如 `10.1101/2021.01.01.123456`) |
| `cursor` | 是 | Int | 分页游标。初始为 `0`。若 `interval` 为 DOI，则设为 `na`。 |
| `format` | 是 | String | 固定为 `json` (可选 `xml` 或 `html`) |

### 1.3 查询参数 (Query Parameters)
| 参数 | 必选 | 类型 | 说明 |
| :--- | :--- | :--- | :--- |
| `category` | 否 | String | 学科分类过滤。空格需用下划线代替 (如 `cell_biology`) |

### 1.4 响应体示例 (JSON)
```json
{
  "messages": [
    {
      "status": "ok",
      "interval": "2024-01-01/2024-01-07",
      "cursor": "0",
      "count": 100,
      "total": 450
    }
  ],
  "collection": [
    {
      "doi": "10.1101/2024.01.01.123456",
      "title": "Example Title",
      "authors": "Smith, J.; Doe, A.",
      "author_corresponding": "Smith, J.",
      "author_corresponding_institution": "MIT",
      "date": "2024-01-01",
      "version": "1",
      "type": "new",
      "license": "cc_by",
      "category": "Bioinformatics",
      "jatsxml": "https://...",
      "abstract": "The abstract content...",
      "published": "na",
      "server": "biorxiv"
    }
  ]
}
```

---

## 2. 出版关联接口 (Publications API)
获取已在期刊发表的预印本映射关系。

### 2.1 接口定义
- **Method**: `GET`
- **URL 模板**: `https://api.biorxiv.org/pubs/{server}/{interval}/{cursor}/{format}`

### 2.2 响应体示例 (JSON)
```json
{
  "messages": [...],
  "collection": [
    {
      "biorxiv_doi": "10.1101/2023.01.01.123",
      "published_doi": "10.1038/s41586-024-000-x",
      "published_journal": "Nature",
      "preprint_platform": "biorxiv",
      "preprint_title": "Original Title",
      "preprint_authors": "Smith, J.",
      "preprint_category": "Genetics",
      "preprint_date": "2023-01-01",
      "published_date": "2024-02-15"
    }
  ]
}
```

---

## 3. 使用统计接口 (Usage API)
获取论文的月度访问数据。

### 3.1 接口定义
- **Method**: `GET`
- **URL 模板**: `https://api.biorxiv.org/usage/{server}/{interval}/{cursor}/{format}`

### 3.2 响应体示例 (JSON)
```json
{
  "messages": [...],
  "collection": [
    {
      "doi": "10.1101/2023.01.01.123",
      "month": "2023-06",
      "abstract_views": "1250",
      "pdf_downloads": "450"
    }
  ]
}
```

---

## 4. 实时订阅接口 (Atom/RSS)
获取最新发布的 30 篇文章。

### 4.1 接口定义
- **Method**: `GET`
- **URL 模板**: `https://connect.{server_domain}.org/{server}_xml.php?subject={category}`
- **示例**: `https://connect.biorxiv.org/biorxiv_xml.php?subject=all`

### 4.2 响应格式 (Atom 1.0 XML)
```xml
<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>bioRxiv - Bioinformatics</title>
  <entry>
    <title>Paper Title</title>
    <link href="https://biorxiv.org/cgi/content/short/..." />
    <id>doi:10.1101/...</id>
    <updated>2024-02-28T12:00:00Z</updated>
    <summary>Abstract summary...</summary>
    <author><name>Author Name</name></author>
  </entry>
</feed>
```

---

## 5. 核心模型 Schema 定义 (针对 Codable)

### 5.1 `APIResponse<T>` (通用响应包装)
- `messages`: `[Message]`
- `collection`: `[T]`

### 5.2 `PreprintMetadata` (详情模型)
- `doi`: String
- `title`: String
- `authors`: String
- `date`: String (YYYY-MM-DD)
- `category`: String
- `abstract`: String
- `publishedDoi`: String (对应 `published` 字段，可能为 "na")

### 5.3 `PublicationLink` (出版映射模型)
- `preprintDoi`: String (对应 `biorxiv_doi`)
- `publishedDoi`: String
- `journalName`: String (对应 `published_journal`)
- `publishedDate`: String

---
*手册修订日期: 2026年2月28日*
