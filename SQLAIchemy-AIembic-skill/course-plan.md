# SQLAlchemy 2.0 + Alembic｜P29 后端数据库实战课程计划

对应 [FastAPI 后端接手学习方案](../FastAPI-backend.md) 8 周版第 3 周。沿用 Docker 实验的方式，每节从工单出发，先观察现象，再引入知识点，最后做一次失败对照并留下验收证据。七节沿用同一个项目，上一节的代码、迁移和数据是下一节的起点。

七课的目标、操作与已有实验材料集中在 [完整课件](./lab-notes/courseware.md)。后续实际输出和排错过程继续记录在独立实验笔记中。
新增或调整课时，同步更新这份课件中的对应章节。

## 动手实验教学约定

**知识点图解约定。** 在课程计划、课件及课后实验笔记中，讲解每个技术知识点时配对应图解，并说明参与对象、操作或请求流程、关键原因、验证方法和易混淆之处。图解优先用 Mermaid，文字应能独立读懂。工作区统一规则见 [Markdown 生成规则](../AGENTS.md)。

**进度确认约定**：用户发送 `1`，表示当前步骤已完成，实际运行状态与上一条教学消息给出的预期一致。收到后按用户确认记录该步骤通过，直接继续下一步，无需重复索要截图或输出。用户另行提供报错或不同结果时，以该实际反馈为准。

1. **先讲目标和验收标准。** 开始一课时，说明要做出什么、最后看到什么算成功。先讲当前实验需要的知识，再开始操作。
2. **一次只做一个可验证的步骤。** 我说“继续”时，只给下一步。在 VS Code 打开当前课程目录，用编辑器修改文件，在集成终端执行命令。默认使用 PowerShell，并注明工作目录，给出可复制的命令，解释关键参数和预期输出。课后复做命令也按该终端的语法记录。
3. **根据实际输出排错。** 我贴出报错或截图时，先指出关键报错，解释失败发生在哪个环节，再给一个检查或修复动作。修复后从卡住的地方接着做。
4. **用自测检查理解。** 每个关键小节给一道与刚才操作相关的题。我回答后，指出答对的部分，再纠正容易混淆的地方。比如区分宿主机端口、容器监听端口和服务间访问地址。
5. **复杂案例先梳理全局。** 涉及多个服务时，先画一条简单的请求链路，再分别说明服务怎么启动、配置写在哪个文件、数据存在哪里。如果我说“有点乱”，先讲清目前做到哪一步，再继续操作。
6. **用实际操作验收，结课前保存笔记。** 比如用 HTTP 响应验证网页可用，用重建容器后查到旧数据验证持久化。每课结束前，把知识点、命令、预期结果、实际遇到的报错和自测整理成 Markdown，保存到当前工作区的实验笔记目录。本课程的目录是 `D:\myskills\SQLAIchemy-AIembic-skill`。课程完成后，将实际执行的操作按顺序保存到该课程的 Markdown 实验笔记中。每步记录执行目录、终端、可复制的命令或文件改动、预期和实际结果。遇到报错时，保留关键报错、有效的修复步骤和复验结果，方便课后从头复做。

## 实验环境

用已有的 Docker Compose 能力运行 PostgreSQL，FastAPI 先在本机运行。选用 SQLAlchemy 2.0 同步 ORM、psycopg 和 Alembic，连接配置由环境变量提供。PostgreSQL 是练习选型，接手 P29 时先核实实际数据库和版本，再在同类型环境复验迁移、SQL 和索引。用合成数据准备空库、带历史数据的升级库和测试库。固定练习依赖与数据库镜像版本，记录在项目中。

## 实验 01｜从空库搭出项目和设备表

**工单**：新同事拿到仓库，需要在本机初始化数据库并看到项目和设备。

- **知识点**：Engine、Session、SQLAlchemy 2.0 的 `Mapped` 和 `mapped_column`、主外键、唯一约束。
- **操作**：建 `projects` 和 `devices`，设备通过 `project_id` 归属项目，练习约定同项目内设备编码唯一。配置 Alembic 的 `target_metadata`，审查初始迁移，再用 `alembic upgrade head` 建表。另写可重复执行的种子脚本，按稳定的业务键写入两个项目和若干设备。
- **失败对照**：尝试写入不存在的项目 ID，观察数据库拒绝。遗漏模型导入时，检查自动生成结果与预期表清单。
- **验收**：另一套空库能通过迁移和种子脚本初始化。种子跑两次，行数保持一致。自测：为何只改 ORM 类以后，数据库结构还没有变化？

## 实验 02｜一次写入失败，如何避免留下半份数据

**工单**：创建项目时同时导入首批设备，任意一条校验失败都要撤销整批。

- **知识点**：每请求一个 Session、事务边界、`flush`、`commit` 和 `rollback`。
- **操作**：在一个事务中创建项目和设备。需要新项目主键时用 `flush`。业务操作统一决定提交点。用重复设备编码触发唯一约束错误，回滚后将已知冲突映射为 HTTP 409。
- **失败对照**：在实验分支里先单独提交项目，再写入重复设备。用数据库查询确认留下了空项目，对照一次性提交的结果。
- **验收**：成功时两类记录一起写入，冲突时都不落库，后续请求仍能正常使用 Session。自测：`flush` 已发出 INSERT，为什么仍能撤销？

## 实验 03｜让项目树和设备列表经得起真实数据

**工单**：项目树加载时查询次数随项目数量增长，设备列表翻页偶尔重复。

- **知识点**：`select()`、关系加载、N+1、稳定排序、过滤与总数口径。
- **操作**：实现项目树和 `GET /api/v1/projects/{project_id}/devices`。项目树按需批量加载设备，设备列表按项目和关键词筛选，按 `created_at DESC, id DESC` 排序，限制页大小。总数与列表采用相同过滤条件，并区分项目不存在和项目下没有设备。
- **失败对照**：打开 SQL 日志，对比逐项目访问关系和使用 `selectinload` 的查询次数。构造相同创建时间的记录，检查加上主键排序后固定数据集的分页结果。记录并发写入时 offset 分页可能漂移的情况。
- **验收**：空项目、同时间戳、关键词无匹配、超大页大小都有验证。交付响应字段与表字段或计算口径的对照。自测：为什么仅按创建时间排序还不够？

## 实验 04｜用执行计划定位告警慢查询

**工单**：设备告警页按设备、状态和时间范围筛选，数据变多后响应变慢。

- **知识点**：复合索引、索引列顺序、查询计划、UTC 时间范围。
- **操作**：通过迁移新增 `alarms`，生成有冷热分布的合成数据。实现按设备、状态及半开时间区间筛选的接口。在相同数据和查询条件下，用 `EXPLAIN (ANALYZE, BUFFERS)` 对比增加复合索引前后，记录扫描行数、排序和缓冲区读数。对常用的设备与状态等值过滤，可先验证 `(device_id, status, occurred_at DESC, id DESC)`。
- **失败对照**：省略状态筛选，再看同一个索引对排序和过滤的帮助是否一样。观察小表选择顺序扫描时的原因。
- **验收**：保存至少一组前后计划，解释索引服务于哪条查询及写入代价。自测：为什么加索引后仍可能看到顺序扫描？

## 实验 05｜给有历史数据的设备表加字段

**工单**：设备页要展示最后上报时间，已有设备没有可信上报记录，发布期间旧应用仍可能访问库。

- **知识点**：迁移版本链、`revision --autogenerate`、向后兼容、分批回填与约束收紧。
- **操作**：从带数据的旧版本出发，加可空的 `last_seen_at`，检查生成脚本，再升级数据库并发布能处理空值的应用。用合成的可信上报记录分批回填，重复执行应得到相同结果。缺少来源的设备保留 NULL。另用必须有值且具备可靠补齐规则的字段演练先加列、回填、校验、再加非空约束。
- **失败对照**：在隔离副本里直接给含旧行的表添加无默认值的非空列。观察失败后，检查版本号、表结构和原有记录。
- **验收**：旧应用通过升级后的冒烟测试，新应用能正确处理已知和未知时间。记录升级前后行数、样本和 Alembic 版本。自测：为何不能用迁移执行时间替代历史上报时间？

## 实验 06｜模拟团队合并和发版回退

**工单**：两个分支从同一迁移版本出发，合并后出现两个 head，发布后应用还可能需要回退。

- **知识点**：`current`、`heads`、`history`、merge revision、应用与数据库回退的区别。
- **操作**：在练习分支模拟两个独立字段变更。确认脚本互不冲突后，用 merge revision 汇合。验证空库到 head，以及分别从两个分支版本到合并后的 head。用合成数据副本演练一次 `downgrade` 和再次升级，记录降级删列会丢失该列数据的情形。
- **失败对照**：设计两个分支修改同一字段的冲突案例，检查为什么汇合版本本身无法解决 DDL 冲突。演练把旧应用部署回仍兼容它的新库。
- **验收**：合并后只有一个预期 head，保留版本记录、发布顺序、恢复点和回退判断。生产发布流程由单独迁移步骤执行，先核对目标库和备份恢复能力。自测：什么情况下只回退应用就够，什么情况下需要修复迁移或恢复数据？

## 实验 07｜接手验收：从页面追到数据和发布记录

**工单**：接手人需要独立修正设备分页或告警筛选，并证明可以升级有数据的旧库。

- **操作**：用同一项目跑通项目树、设备分页搜索、告警时间与状态筛选。为 `users`、`roles`、`qa_sessions` 和 `mail_accounts` 补齐最小模型与迁移，记录关系、唯一约束及敏感字段来源。种子数据只使用练习身份与占位配置。
- **排错**：在隔离环境分别制造应用连错库、漏跑迁移和重复种子数据，利用应用日志、数据库查询和 Alembic 状态定位。
- **验收**：提交可复现的启动步骤、迁移链、种子脚本、三个接口的验证记录、字段映射、索引对照和一次升级及回退演练记录。检查已有业务行数、关键字段样本、事务失败结果与接口返回。

## 一周安排

前两天完成实验 01–02，第 3–4 天完成实验 03–04，第 5–6 天完成实验 05–06，第 7 天做接手验收。每节保留实际命令、关键输出和一个踩坑记录，尤其记录环境或数据变化导致结果不同的原因。

## 查阅资料

- [SQLAlchemy 2.0 Session Basics](https://docs.sqlalchemy.org/en/20/orm/session_basics.html)
- [Alembic 自动生成迁移及检测范围](https://alembic.sqlalchemy.org/en/latest/autogenerate.html)
- [PostgreSQL 执行计划](https://www.postgresql.org/docs/current/using-explain.html)

## 教学实验脚本编号

按教学创建顺序排列，文件创建时间用于核对先后。独立实验脚本采用 c1-、c2- 等连续前缀，后续新实验从 c26- 继续编号。models.py、settings.py、api.py、import_devices.py 作为共用模块和服务入口使用原名；Alembic 迁移文件继续使用版本号命名。

| 序号 | 实验脚本 |
|---|---|
| 1 | [c1-seed.py](./c1-seed.py) |
| 2 | [c2-split_transaction.py](./c2-split_transaction.py) |
| 3 | [c3-inspect_project_tree.py](./c3-inspect_project_tree.py) |
| 4 | [c4-seed_alarms.py](./c4-seed_alarms.py) |
| 5 | [c5-check_optional_last_seen.py](./c5-check_optional_last_seen.py) |
| 6 | [c6-manual.py](./c6-manual.py) |
| 7 | [c7-preview_last_seen_backfill.py](./c7-preview_last_seen_backfill.py) |
| 8 | [c8-backfill_last_seen_batches.py](./c8-backfill_last_seen_batches.py) |
| 9 | [c9-check_required_column.py](./c9-check_required_column.py) |
| 10 | [c10-check_migration_state.py](./c10-check_migration_state.py) |
| 11 | [c11-create_parallel_migrations.py](./c11-create_parallel_migrations.py) |
| 12 | [c12-merge_parallel_migrations.py](./c12-merge_parallel_migrations.py) |
| 13 | [c13-upgrade_merged_migrations.py](./c13-upgrade_merged_migrations.py) |
| 14 | [c14-downgrade_merge_only.py](./c14-downgrade_merge_only.py) |
| 15 | [c15-check_merge_downgrade.py](./c15-check_merge_downgrade.py) |
| 16 | [c16-prepare_rollback_demo.py](./c16-prepare_rollback_demo.py) |
| 17 | [c17-seed_rollback_demo.py](./c17-seed_rollback_demo.py) |
| 18 | [c18-downgrade_demo_columns.py](./c18-downgrade_demo_columns.py) |
| 19 | [c19-upgrade_demo_verify_values.py](./c19-upgrade_demo_verify_values.py) |
| 20 | [c20-upgrade_from_branch_a.py](./c20-upgrade_from_branch_a.py) |
| 21 | [c21-upgrade_from_branch_b.py](./c21-upgrade_from_branch_b.py) |
| 22 | [c22-check_migration_conflict.py](./c22-check_migration_conflict.py) |
| 23 | [c23-check_old_app_compatibility.py](./c23-check_old_app_compatibility.py) |
| 24 | [c24-check_handover_baseline.py](./c24-check_handover_baseline.py) |
| 25 | [c25-run_api.py](./c25-run_api.py) |
