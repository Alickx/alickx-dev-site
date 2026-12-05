# alickx-dev-site

`alickx.dev` 的首页，一个静态的开源项目目录，指向 Pinweld 与 FundBar 的独立站点。无需构建，也没有运行时依赖，中英双语两套页面。

## 本地预览

```sh
python3 -m http.server 4173 --directory site
```

打开 <http://127.0.0.1:4173/>（中文）或 <http://127.0.0.1:4173/en/>（英文）。

## 目录结构

```
site/
  index.html        中文页面结构
  en/index.html     英文页面
  404.html          找不到页面（noindex，返回 404 状态）
  robots.txt        爬虫规则与 sitemap 地址
  sitemap.xml       两个语言版本的 URL 与 hreflang 备选
  _headers          Cloudflare 静态资源响应头（安全头、HSTS、资源缓存）
  styles.css        版式与浅色 / 深色主题变量
  theme.js          外观切换（跟随系统，可手动覆盖并记住选择）
  main.js           项目行的指针聚光与图标倾斜
  assets/           站点图标、两个项目的应用图标与社交分享图 og.png
scripts/
  og-image.py       重新生成 og.png（1200×630）
  indexnow.sh       提交 sitemap 里的 URL 到 IndexNow（Bing / Yandex）
wrangler.jsonc      Cloudflare Workers 静态资源与自定义域名配置
```

## 新增项目

在 `site/index.html` 和 `site/en/index.html` 的 `.packages` 列表里各复制一条 `.package` 条目，替换名称、说明、平台标签与两个链接即可，不需要改动样式。

新项目的官网如果也有中英两套页面，记得在 `site/sitemap.xml` 补一条 `<url>` 并写好 `xhtml:link` 备选，同时在两个页面的 JSON-LD `ItemList` 里加一项。

## SEO 维护

- 改了页面正文或标题后，同步更新 `site/sitemap.xml` 里对应 `<url>` 的 `<lastmod>`（`YYYY-MM-DD`）。
- 换了社交分享图时执行 `python3 scripts/og-image.py`，输出的 `site/assets/og.png` 会被 `og:image` 与 `twitter:image` 引用。
- 两份页面的 `canonical`、`hreflang`（`zh-CN` / `en` / `x-default`）与 sitemap 必须互相对应，改域名或路径时一起改。
- 提交收录：Google Search Console 建议用「域名」资源 + DNS TXT 验证，一次覆盖 `alickx.dev` 与全部子域；Bing Webmaster Tools 可以直接从 GSC 导入，再提交 `https://alickx.dev/sitemap.xml`。
- 新增或改动页面后执行 `sh scripts/indexnow.sh`，会把 sitemap 里的地址推给 IndexNow（Bing / Yandex 共享接口），比等爬虫重抓快得多。站点根目录的 `site/<KEY>.txt` 是 IndexNow 的归属校验文件，不要删。

## 部署

站点由 Cloudflare Workers 静态资源托管，`wrangler.jsonc` 已绑定 `alickx.dev`：

```sh
npx wrangler deploy
```

修改 `site/` 下的文件后重新执行该命令即可发布，浏览器缓存刷新后生效。`not_found_handling: "404-page"` 会使用 `site/404.html`。

发布后建议在 Cloudflare 控制台打开 SSL/TLS → Edge Certificates 的 **Always Use HTTPS**，让 `http://` 请求 301 到 `https://`，避免同一页面被当成两个地址收录。
