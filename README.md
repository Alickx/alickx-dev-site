# alickx-dev-site

`alickx.dev` 的首页，一个静态的开源项目目录，指向 Pinweld 与 FundBar 的独立站点。无需构建，也没有运行时依赖。

## 本地预览

```sh
python3 -m http.server 4173 --directory site
```

打开 <http://127.0.0.1:4173/>。

## 目录结构

```
site/
  index.html    页面结构
  styles.css    版式与浅色 / 深色主题变量
  theme.js      外观切换（跟随系统，可手动覆盖并记住选择）
  main.js       项目行的指针聚光与图标倾斜
  assets/       站点图标与两个项目的应用图标
wrangler.jsonc  Cloudflare Workers 静态资源与自定义域名配置
```

## 新增项目

在 `site/index.html` 的 `.packages` 列表里复制一条 `.package` 条目，替换名称、说明、平台标签与两个链接即可，不需要改动样式。

## 部署

站点由 Cloudflare Workers 静态资源托管，`wrangler.jsonc` 已绑定 `alickx.dev`：

```sh
npx wrangler deploy
```

修改 `site/` 下的文件后重新执行该命令即可发布，浏览器缓存刷新后生效。
