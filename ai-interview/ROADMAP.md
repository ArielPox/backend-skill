# 原始 30 天学习路线

来源：[原始学习工作台](https://chatgpt.com/space/page_0987e0877e148191bcf415313aa08dcb)。

| 日期 | 专题 | 状态 |
|---|---|---|
| Day 1–3 | Python、GIL、asyncio | 待学习 |
| Day 4–6 | FastAPI、ASGI、JWT、SSE | 待学习 |
| Day 7–9 | MongoDB、Redis、SQL、网络 | 待学习 |
| Day 10–12 | LLM、Transformer、KV Cache | 待学习 |
| Day 13–15 | RAG、Embedding、Rerank | 待学习 |
| Day 16–18 | LangChain、LangGraph | 待学习 |
| Day 19–21 | Agent、MCP、工具调用 | 待学习 |
| Day 22–24 | Vue3、流式交互、Docker、K8s | 待学习 |
| Day 25–27 | AI 工程化、系统设计、安全 | 待学习 |
| Day 28–30 | 工业 AI 项目深挖与模拟面试 | 待学习 |

## 技术掌握清单

- [ ] Python / 并发与异步

- [ ] FastAPI / 后端架构

- [ ] HTTP / SSE / WebSocket

- [ ] MongoDB / Redis / SQL

- [ ] Vue3 / TypeScript

- [ ] LLM / Transformer

- [ ] LangChain / LCEL

- [ ] LangGraph / 状态管理

- [ ] RAG / 向量检索

- [ ] Agent / ReAct

- [ ] MCP / 工具权限

- [ ] Docker / K8s / CI/CD

- [ ] AI 评估 / 可观测性

- [ ] 系统设计

- [ ] 工业 AI 项目

## 项目深挖 · 25 道题

### AI 智能体

- [ ] 如何设计自主查询工业设备数据的 Agent？

- [ ] 如何根据意图选择数据查询工具？

- [ ] LangChain 与 LangGraph 如何选型？

- [ ] 如何避免无限工具调用？

- [ ] 如何防止越权下发设备指令？

### RAG 知识库

- [ ] 如何构建设备说明书和故障手册知识库？

- [ ] 如何处理 PDF 表格、电气图和图片？

- [ ] 如何提升故障术语检索准确率？

- [ ] 如何评估 RAG？

- [ ] 如何隔离不同客户知识库？

### Python 与后端

- [ ] FastAPI 如何实现流式输出？

- [ ] 如何处理大量并发 AI 对话？

- [ ] 如何保证异步任务幂等？

- [ ] 如何实现 JWT 和多租户权限？

- [ ] 如何存储对话历史？

### 工业物联网

- [ ] 100 台设备每台 100 点位每分钟上传，如何设计存储？

- [ ] MQTT 断线如何保证数据可靠性？

- [ ] MongoDB 时序索引如何设计？

- [ ] 如何融合实时数据、历史数据与知识库？

- [ ] 如何验证故障诊断结论？

### 系统架构

- [ ] 如何设计高并发企业 AI 平台？

- [ ] 如何实现模型切换与降级？

- [ ] Docker 和 K8s 分别承担什么职责？

- [ ] 如何监控 Token、延迟与工具成功率？

- [ ] 如何设计私有化部署？

## Day 1 · Python

1. GIL 是什么？对 CPU 密集与 IO 密集任务有什么影响？

2. 线程、进程、协程有什么区别？

3. asyncio 事件循环如何工作？

4. async/await 遇到阻塞 IO 会怎样？

5. Python 装饰器如何实现？

6. 如何限制并发请求数量？

7. 如何处理异步任务超时和取消？

8. 实战：设计同时查询 100 台设备状态的异步接口。

后续每日题目按原始阶段和实际进度推进，不提前标记完成。
