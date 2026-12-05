"""Walmart API 示例（Walmart API in Python）。

  python main.py search "air fryer" --out products.csv  # 搜商品 / search
  python main.py item "<商品链接>" --out item.json      # 商品详情 / product
  python main.py reviews "<商品链接>" --out reviews.csv # 评价 / reviews
  python main.py seller 103206265 --out seller.csv      # 卖家商品 / seller
"""
import argparse

from everyinfra import fetch, report

SORTS = ["newest", "popular", "price_asc", "price_desc", "relevance", "top_rated"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜商品 / search products")
    s.add_argument("keyword")
    i = sub.add_parser("item", help="商品详情 / one product")
    i.add_argument("url")
    r = sub.add_parser("reviews", help="商品评价 / customer reviews")
    r.add_argument("url")
    se = sub.add_parser("seller", help="卖家在售商品 / a seller's products")
    se.add_argument("seller_id")
    se.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    se.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (s, i, r, se):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "item":
        rows, charged = fetch("product_detail", {"url": a.url})
    elif a.cmd == "reviews":
        rows, charged = fetch("reviews", {"url": a.url})
    else:
        params = {"seller_id": a.seller_id, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("seller_products", params, a.pages)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
