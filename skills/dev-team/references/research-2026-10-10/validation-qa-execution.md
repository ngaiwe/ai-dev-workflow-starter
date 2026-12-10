# 独立QA前向测试：预约登记服务隔离夹具

结论：**需修改，当前版本不符合AC-02和AC-03，不能判定验收通过。** 本报告是全局QA技能的隔离执行验证，不是实际用户项目上线验收，也不是PM业务验收。没有修改服务实现或需求。

原始执行在隔离临时目录中完成；下方链接为同内容的持久证据副本，执行路径和哈希保持原记录。

## 输入与执行

- 需求：[requirements.md](validation-evidence/qa-fixture/requirements.md)。
- 实现：[service.py](validation-evidence/qa-fixture/service.py)。
- 测试：[test_booking_acceptance.py](validation-evidence/qa-fixture/test_booking_acceptance.py)。每项测试创建独立服务实例；直接调用真实夹具函数，无mock、无网络。
- 原始输出：[qa-test-output.txt](validation-evidence/qa-fixture/qa-test-output.txt)。
- 环境、命令、退出码和前后哈希：[qa-execution.json](validation-evidence/qa-fixture/qa-execution.json)。
- 执行时间：2026-10-10 04:43:55 UTC（北京时间12:43:55）。环境：Python 3.9.6，macOS 15.7.3 arm64。

在 `/tmp/dev-team-qa-fixture-20261010` 实际执行：

```sh
/Library/Developer/CommandLineTools/usr/bin/python3 -B -m unittest -v test_booking_acceptance
```

测试子进程退出码为1；7项测试，3通过、2断言失败、2异常错误。收集证据的外层脚本退出0仅表示日志成功写入，不能当作测试通过。

| 文件 | SHA-256（执行前后相同） |
| --- | --- |
| requirements.md | `130420f77d429d42ea1f76aaa28274a64a1db116c7bf5b6f1a5698ed8209dc88` |
| service.py | `58f8a5b9607d2626ad9f2d1287fa27d47d7b8553576c8f1f8a7a5ab1ee17b089` |
| test_booking_acceptance.py | `38bf8d02aed203cfe0bffd64dc1953eacb9bcdf30894ab943c8dc9ce50e45246` |

## 需求到实测追踪

| AC / 测试后缀 | 预期 | 实际 | 结果 |
| --- | --- | --- | --- |
| AC-01 `create_and_refresh_same_record` | 合法创建取得非空ID，同租户再次查询返回相同记录 | 返回ID `1`，完整记录一致 | 通过 |
| AC-02 `retry_returns_first_booking` | 同租户同操作ID返回首次记录 | 重复请求ID从 `1` 变为 `2` | 失败 |
| AC-02 `retry_does_not_consume_second_slot` | 第一次预约重复提交后，另一新操作仍可取得第二个名额 | 新操作抛出 `ValueError: capacity full` | 错误，需求失败 |
| AC-02 `retry_at_capacity_returns_first` | 两个名额满时，已有操作重试仍返回首次预约 | 抛出 `ValueError: capacity full` | 错误，需求失败 |
| AC-02 `operation_key_is_tenant_scoped` | 不同租户相同操作ID可分别预约 | 两条记录ID不同且各自归属正确 | 通过 |
| AC-03 `cross_tenant_lookup_denied` | tenant-b不能读取tenant-a的预约 | 返回tenant-a完整预约，含姓名、操作ID | 失败 |
| AC-04 `full_capacity_rejected_existing_records_unchanged` | 两次不同预约后第三次明确失败，原记录不变 | `ValueError: capacity full`，两条原记录相同 | 通过 |

函数级假设：同一个服务实例代表一个活动；“刷新查询”按再次调用get验证，不解释为进程重启后持久化。拒绝访问的具体异常类型未规定，测试接受PermissionError、ValueError或KeyError作为函数层拒绝；实际缺陷是直接泄露数据，不依赖异常类型选择。容量用例校验当前可观察的明确容量错误；需求未承诺具体异常类型或英文文本。

## 缺陷

### QA-01 · 高严重度 · 跨租户对象访问未拒绝

最短复现：新建BookingService；执行 `a = create('tenant-a', 'op-1', 'Alice')`；执行 `get('tenant-b', a['id'])`。

预期拒绝；实际返回 `{'id': '1', 'tenant_id': 'tenant-a', 'operation_id': 'op-1', 'name': 'Alice'}`。影响是租户隔离失效和预约信息泄露。证据为AC-03断言失败及实际返回值。代码辅助定位：service.py的get直接按booking_id返回对象，未比较tenant_id。定位来自阅读；缺陷成立依据为实际执行。

修复后独立复测条件：跨租户查询明确拒绝；所有者仍可读；失败不改变记录。当前未修复、未复测。

### QA-02 · 高严重度 · 预约重试不幂等并占用名额

最短复现：新建BookingService；连续两次执行 `create('tenant-a', 'op-1', 'Alice')`。

预期两次返回第一次预约；实际分别返回ID `1` 和 `2`。进一步用新操作op-2预约会收到容量已满。另一路径是先用两个不同操作占满名额，再重试op-1，亦返回容量失败而非已有记录。影响是网络重试等正常行为造成重复预约、挤占名额并误报失败。证据为3项AC-02失败/错误。代码辅助定位：create先查总容量，再总是生成新记录，无操作ID去重。

修复后独立复测条件：同租户同操作ID稳定返回首次结果；不额外占位；满额后已有操作可重试；不同租户相同操作ID不串单。当前未修复、未复测。

## 方法选择与证据边界

已读取expert-qa技能、岗位手册、dev_qa角色配置和knowledge-policy。采用BQ12的信息目标与风险用例、BQ18的连带断言和独立数据：优先验证信息泄露、重试占位与容量边界；分别检查返回值和后续可用名额，而非只验证函数返回非空。

未覆盖：并发竞争、持久化与重启、真实登录身份和tenant_id防伪、HTTP状态码、UI、性能、数据库及外部集成。输入非法值、未知预约ID、同操作ID改变载荷的规则未规定，未将猜测规则判为缺陷。需求各AC均有实际测试，但AC-02、AC-03仍失败；AC-01与AC-04通过仅限上述函数层范围。

下一步由有修复授权的开发处理QA-01/QA-02；本QA保留原预期，取得修复版本后复测失败路径与直接影响范围。没有为获得绿色结果修改预期、跳过失败或修改实现。
