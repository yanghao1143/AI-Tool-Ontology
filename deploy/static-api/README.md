# 静态图谱查询接口（零常驻服务器方案）

## 目标
在没有自有服务器、没有付费后端的前提下，让页面或后续程序可以按实体、类、关系查询本体关系。

## 形态
- `ontology.json`、`relations.json`、`derived-relations.json` 作为静态 JSON 资产发布到 Pages；
- 浏览器端 JavaScript 或轻量静态 API 读取 JSON，做实体匹配、关系路径展开、类过滤；
- 查询结果不需要后端进程保存状态；本轮本体更新由 CI 重建静态文件。

## 何时升级到常驻服务
只有当需要：
1. 真正的在线 SPARQL 查询；
2. 多用户并发写图谱；
3. 服务端实时规则闭包或远程持久图存储；

才需要 Render/Fly.io/容器平台上的常驻进程。当前规模（千级实例、千级关系）不需要 GPU、不需要模型。

## 公共渠道边界
| 渠道 | 能承担 | 不能承担 |
| --- | --- | --- |
| GitHub Pages / GitLab Pages | 静态 HTML、JSON、Turtle、客户端 JS 查询 | 后端进程、在线 SPARQL 服务、持久图数据库 |
| GitHub Actions / GitLab CI Runner | 短时跑校验、推理闭包、导出静态资产 | Job 结束后保留常驻服务或可入站访问的 VM |
| Render 免费 Web Service | 演示用常驻 API；空闲会休眠重启，无持久盘，不适合生产 | 长期可靠在线生产后端 |
| Cloudflare Workers 免费额度 | 轻量边缘 API、读取静态 JSON、少量请求；10ms CPU/请求、10 万请求/天 | 重型规则推理、大 RDF 常驻三元组存储 |
| Wikidata/Wikimedia SPARQL | 只能查询 Wikimedia 自有数据集 | 不能上传或托管本项目私有本体数据集 |
