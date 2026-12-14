# Walmart API

[English](#english) · [中文](#中文)

## English

This repo reads public Walmart data with Python or curl. You can search Walmart.com products by keyword and read a product's details, customer reviews, and a marketplace seller's listings. You need one EveryInfra API key. You do not need a Walmart account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $0.56 to $1.39 per 1,000 calls. Failed calls and empty results are not charged. The EveryInfra Walmart API has 5 capabilities, all listed on the platform page: <https://everyinfra.com/en/walmart-api?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/walmart-api.git
cd walmart-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "air fryer" --out products.csv
python main.py item "<product url>" --out item.json
python main.py reviews "<product url>" --out reviews.csv
python main.py seller 103206265 --out seller.csv
```

- For `item` and `reviews`, pass a walmart.com/ip/ product link; the `url` from a `search` row works.
- For `seller`, pass a marketplace seller's numeric id or a walmart.com/seller/<id> link.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- `--pages N` follows `next_page_token` for N pages. Each page counts as one call.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"walmart","action":"search","params":{"keyword":"air fryer"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `product_detail`, `reviews`, and `seller_products` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `product_detail` | $1.39 |
| `reviews` | $1.39 |
| `seller_products` | $0.56 |

- Billing is per call, about $0.00056 to $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- `reviews` is billed by the rows you ask for: every 40 rows count as one call, and blocks that come back with no rows are not charged.
- Each page fetched with `--pages` counts as one call.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_pricing>
- Prices for the 1 other Walmart capability are on the platform page: <https://everyinfra.com/en/walmart-api?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `item_id` | Item ID. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `price` | Price as a number without a currency symbol; see currency. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `in_stock` | Whether the item is in stock. |
| `seller_name` | Seller name (Walmart also has third-party sellers). |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/walmart-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_fields_search>

#### `product_detail` (product details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `brand` | Brand. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/walmart-api/product_detail?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_fields_product_detail>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `review_id` | Review ID. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `helpful_count` | Number of times the review was marked helpful. |
| `negative_count` | Number of times the review was marked not helpful. |
| `is_verified_purchase` | Whether it is a verified purchase. |
| `product_id` | Product ID. |
| `product_name` | Product name. |
| `seller_name` | Seller name (Walmart also has third-party sellers). |
| `product_rating` | Product rating, on a 5-point scale. |
| `product_review_count` | Number of reviews of the product. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |
| `is_recommended` | Whether the reviewer recommends the product. |

All parameters and fields: <https://everyinfra.com/en/walmart-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_fields_reviews>

#### `seller_products` (seller products)

| Field | Meaning |
|---|---|
| `item_id` | Item ID. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `price` | Price as a number without a currency symbol; see currency. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `in_stock` | Whether the item is in stock. |
| `seller_name` | Seller name (Walmart also has third-party sellers). |
| `image_url` | Image link. |
| `image_urls` | Array of image links in the platform's display order; absent when there are no images. |
| `is_sponsored` | Whether the row is a sponsored placement the platform put into the list (seller_products). |
| `collected_at` | Time this record was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |
| `was_price` | Previous selling price (the struck-through price). |

All parameters and fields: <https://everyinfra.com/en/walmart-api/seller_products?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_fields_seller_products>

### FAQ

**Do I need a Walmart account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $0.56 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_faq>

**Can I connect the Walmart API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_faq>.

**What legal points apply when I use Walmart data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Walmart data can I get?**

The EveryInfra Walmart API has 5 capabilities:

- keyword search
- profile or object details
- reviews
- product details
- seller products

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/walmart-api?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "air fryer" --out products.csv` | 2026-12-06 01:31 | 20 | $0.001389 |
| `python main.py item "<product url>" --out item.json` | 2026-12-06 01:32 | 1 | $0.001389 |
| `python main.py reviews "<product url>" --out reviews.csv` | 2026-12-06 01:32 | 39 | $0.001389 |
| `python main.py seller 103206265 --out seller.csv` | 2026-12-06 01:33 | 37 | $0.000556 |

## 中文

本仓库用 Python 或 curl 读 Walmart 公开数据：按关键词搜美国站商品，读商品详情、买家评价和第三方卖家的在售商品。只需一把 EveryInfra API Key，不用 Walmart 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $0.56 到 $1.39，失败和空结果不收费。Walmart 共 5 个能力：<https://everyinfra.com/walmart-api?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/walmart-api.git
cd walmart-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "air fryer" --out products.csv
python main.py item "<商品链接>" --out item.json
python main.py reviews "<商品链接>" --out reviews.csv
python main.py seller 103206265 --out seller.csv
```

- `item` 和 `reviews` 传 walmart.com/ip/ 开头的商品链接，可用 `search` 结果里的 `url`。
- `seller` 传第三方卖家的数字编号，或 walmart.com/seller/<编号> 链接。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- `--pages N` 按 `next_page_token` 翻页，每翻一页算一次调用。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"walmart","action":"search","params":{"keyword":"air fryer"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`product_detail`、`reviews`、`seller_products` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 商品详情 | `product_detail` | $1.39 |
| 评价 | `reviews` | $1.39 |
| 卖家在售商品 | `seller_products` | $0.56 |

- 按调用次数计费，每次约 $0.00056 到 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- `reviews` 按要的条数计费，每 40 条算一次调用，没返回数据的部分不收费。
- `--pages` 翻的每一页算一次调用。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_pricing>
- Walmart 其他 1 个能力的单价见平台页 <https://everyinfra.com/walmart-api?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `item_id` | 商品 ID。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `rating` | 评分。 |
| `rating_scale` | 上一列 `rating` 的满分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `in_stock` | 是否有货。 |
| `seller_name` | 卖家名称（Walmart 也有第三方卖家）。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/walmart-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_fields_search>

#### `product_detail`（商品详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `name` | 名称。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `brand` | 品牌。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/walmart-api/product_detail?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_fields_product_detail>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `review_id` | 评价 ID。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `helpful_count` | 评价被标有用次数。 |
| `negative_count` | 评价被标无用次数。 |
| `is_verified_purchase` | 是否为已验证购买。 |
| `product_id` | 产品 ID。 |
| `product_name` | 商品名称。 |
| `seller_name` | 卖家名称（Walmart 也有第三方卖家）。 |
| `product_rating` | 商品评分，5 分制。 |
| `product_review_count` | 商品评价数。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |
| `is_recommended` | 评价人是否推荐该商品。 |

完整参数和字段：<https://everyinfra.com/walmart-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_fields_reviews>

#### `seller_products`（卖家在售商品）

| 字段 | 含义 |
|---|---|
| `item_id` | 商品 ID。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `in_stock` | 是否有货。 |
| `seller_name` | 卖家名称（Walmart 也有第三方卖家）。 |
| `image_url` | 图片链接。 |
| `image_urls` | 图片链接数组，按平台展示顺序；没有图片时不出现这个字段。 |
| `is_sponsored` | 这一行是不是平台排进列表的广告位（seller_products）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |
| `was_price` | 此前售价（划线价）。 |

完整参数和字段：<https://everyinfra.com/walmart-api/seller_products?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_fields_seller_products>

### 常见问题

**调用时要不要提供 Walmart 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $0.56 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_faq>

**能把 Walmart 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_faq>。

**用 Walmart 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Walmart 的哪些数据？**

Walmart 有 5 个能力：关键词搜索、主页或对象详情、评价、商品详情、卖家在售商品。每个能力的参数和返回字段见平台页 <https://everyinfra.com/walmart-api?utm_source=github&utm_medium=example_repo&utm_campaign=walmart-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "air fryer" --out products.csv` | 2026-12-06 01:31 | 20 | $0.001389 |
| `python main.py item "<商品链接>" --out item.json` | 2026-12-06 01:32 | 1 | $0.001389 |
| `python main.py reviews "<商品链接>" --out reviews.csv` | 2026-12-06 01:32 | 39 | $0.001389 |
| `python main.py seller 103206265 --out seller.csv` | 2026-12-06 01:33 | 37 | $0.000556 |

`product_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "5226743170",
  "text": "Time is precious, even more so when you’ve got hungry mouths…",
  "brand": "Ninja",
  "rating": 4.7,
  "review_count": 13014,
  "rating_scale": 5
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
