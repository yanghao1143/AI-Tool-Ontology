# Fuseki 常驻服务备用配置（当前不在免费 Pages/Runner 运行）

Apache Jena Fuseki 可作为标准 SPARQL HTTP 服务器，提供 query/update/Graph Store；推理层叠加在 RDF 数据集之上。当前仓库先保留配置和刷新脚本，不在 GitLab Pages 或 CI Runner 内启动常驻进程。

## 数据刷新流程
1. CI 运行 `validate_ontology.py`；
2. CI 运行 `reasoner/ontology_reasoner.py` 生成一致性报告与推导关系；
3. CI 重建 formal/pyLODE Turtle；
4. 若未来接入常驻 Fuseki，服务从仓库制品或持久卷加载 `claude_code_formal_ontology.ttl`；
5. 外部调用固定 `/dataset/query?query=...`。

## 公共免费渠道注意
- Wikidata Query Service 只服务 Wikimedia 自身数据集，不接受外部本体上传托管。
- Render 免费 web service 可做原型，但空闲休眠、重启后内存状态丢失、不提供持久盘；不能作为关键生产后端。
- Cloudflare Workers 免费额度适合轻量 JSON 查询 API，不适合常驻 JVM/Fuseki 或重型三元组存储。
- GitLab Runner / GitHub Actions VM 是一次性作业环境，作业结束后销毁，不保留常驻服务。
