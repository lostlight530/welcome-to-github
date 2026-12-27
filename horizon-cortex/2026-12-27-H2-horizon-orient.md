# H2 — 2026-12-27 / Context 恢复、异常退出与已发生效果分别判定

## CORTEX_RUN_HEADER
Task ID: H2
Canonical Identity: welcome/horizon/H2
Loop Stage: Orient
Host Repository: welcome-to-github
Logical Date: 2026-12-27
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Identity: Same-day H1 and CPython 3.12 local contextvars control
Source Authority For Claim: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION_FOR_LIBRARY_SEMANTICS_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_MODEL_EXECUTED
Evidence Upgrade Basis: BOUNDED_NEW_CONTROL_NO_INDEPENDENT_SOURCE_UPGRADE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Local Incident Evidence: NOT_ESTABLISHED
Source main: a702fe7864f6a23e1a811ef506b19e7ce50402b9

## INPUT_RECORD

本日 H1 [PR #1281](https://github.com/lostlight530/welcome-to-github/pull/1281) 已于 2026-12-27T12:01:12Z 合并，实际主干回读 a702fe7864f6a23e1a811ef506b19e7ce50402b9 与 [固定 H1](https://github.com/lostlight530/welcome-to-github/blob/a702fe7864f6a23e1a811ef506b19e7ce50402b9/horizon-cortex/2026-12-27-H1-signal-observe.md) blob e7528af46a254ba2285a3f1d5bfc4f363d7ac149 相符；H2 实际独立夹具执行 UTC 2026-12-27T12:01:46.670193Z–12:01:46.670908Z（Asia/Shanghai 20:01:46.670193–20:01:46.670908 +08:00），CPython 3.12.16

H1 观察到异常传播与外层 Context 恢复可同时成立，但内部对象绑定可能保留变动，显式 reset 仅恢复相应绑定

## SIGNAL_CLASSIFICATION

Signal Class: BOUNDED_CONTEXT_RESTORATION_VS_EFFECT_STATE

## ORIENTATION_NOTES

H2_RESTATEMENT_DOES_NOT_UPGRADE_H1_EVIDENCE

依据 H1 的固定源与执行结果，将 reset 后的一份外部于 Context 的内存效果代理作为观察轴，使用合成 grant 字段、显式补偿与异常传播构成三例对照，不接触真实外部系统、权限或事务

```python
from contextvars import ContextVar, copy_context
scope=ContextVar('scope')
scope.set('outer')
for label,grant,compensate in [('denied',False,False),('allowed_no_compensation',True,False),('allowed_with_compensation',True,True)]:
    ctx=copy_context()
    effects=[]
    def operation():
        token=scope.set('inner')
        try:
            if grant:
                effects.append('synthetic_effect')
            raise ValueError('fixture')
        finally:
            scope.reset(token)
            if compensate and grant:
                effects.remove('synthetic_effect')
    failed=False
    try:
        ctx.run(operation)
    except ValueError as error:
        failed=(str(error)=='fixture')
    state=(failed,scope.get(),ctx[scope],len(effects))
    print(label,*state)
    assert state==(True,'outer','outer',int(grant and not compensate))
```

| 局部夹具 | 异常匹配 | 外层 Context | 目标 Context | 内存效果数 |
| --- | --- | --- | --- | --- |
| denied | true | outer | outer | 0 |
| allowed_no_compensation | true | outer | outer | 1 |
| allowed_with_compensation | true | outer | outer | 0 |

3/3 assertions passed，进程退出码 0；三例的异常和两个 Context 状态相同，但未补偿例的效果代理仍存在，构成将 Context 恢复等同于效果撤销的反例

合成 grant 仅用来控制夹具是否调用 list.append，不能代表真实授权；list.remove 是显式局部补偿，并非生产事务回滚或分布式效果确认；相同终态也不表示过程相同

## NO_DECISION_SECTION

NO_DECISION，Context 恢复、异常结束、操作授权及效果最终状态应分别记录，不能由 Context 或异常单独推断无效果、真实回滚或可安全重试

## NEXT_HANDOFF

后续需在获授权的环境另取实际操作身份、授权历史、效果回执及补偿观察，区分未执行、发生后补偿及效果未知，当前不提升外部证据独立性

## BOUNDARY_CHECK

Boundary Violation: NO
真实外部操作、宿主事务、生产授权、跨进程持久性、真实补偿及独立科学复验 NOT_EXECUTED
