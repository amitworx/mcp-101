# Chai & Co. Assistant

A small WordPress plugin that gives AI apps three careful tools for a WooCommerce shop:
order status, low stock, and cancel an order after the person agrees.

Checked on 28 December 2026 with WordPress 7.2, WooCommerce 11.4.1 and MCP Adapter 0.7.4.

## Try it on a test site

You need Docker and Node.js. Never run `seed-shop.php` on a live shop: it makes up teas and orders.

```
npx @wordpress/env start
npx @wordpress/env run cli wp rewrite structure '/%postname%/'
npx @wordpress/env run cli wp eval-file seed-shop.php
```

The last command prints two order numbers and an application password. Put them in your
environment as `SHOP_USER` (it's `chai-assistant`) and `SHOP_PASSWORD`, then run:

```
uv run python try_shop.py ORDER_NUMBER
uv run python check_approval.py ORDER_NUMBER
```
