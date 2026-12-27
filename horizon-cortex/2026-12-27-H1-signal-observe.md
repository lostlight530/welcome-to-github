# H1 — 2026-12-27 / Context.run 异常传播与上下文对象状态恢复分离

## CORTEX_RUN_HEADER
Task ID: H1
Canonical Identity: welcome/horizon/H1
Loop Stage: Observe
Host Repository: welcome-to-github
Logical Date: 2026-12-27
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Source Identity: CPython 3.12 contextvars.Context.run
Source Authority For Claim: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION_FOR_LIBRARY_SEMANTICS_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE

Original source main: `40b6eda4658fc8729498099c84c87e3c585073fd`
Actual execution UTC: 2026-12-27T11:54:18.477115Z–11:54:18.477945Z
Actual execution Asia/Shanghai: 2026-12-27 19:54:18.477115–19:54:18.477945 +08:00
Environment: CPython 3.12.16

## INPUT_RECORD

12 月 26 日 H1 的共享和逐任务独立 Context 夹具显示：改变 Context 内绑定不等于改变父 Context，H2 将该现象与权限及效果回执分开，本轮不重复创建 Task 或共享 Context 实验，进一步限定异常退出时当前活动 Context 与显式 Context 对象保有的数据

- 前序 H1：[固定文件](https://github.com/lostlight530/welcome-to-github/blob/40b6eda4658fc8729498099c84c87e3c585073fd/horizon-cortex/2026-12-26-H1-signal-observe.md)，blob b5ccfd0149bb863fc49c451b5a5190465edd77a5
- 前序 H2：[固定文件](https://github.com/lostlight530/welcome-to-github/blob/40b6eda4658fc8729498099c84c87e3c585073fd/horizon-cortex/2026-12-26-H2-horizon-orient.md)，blob 06691b21369edf1a7c98c89c312d7ed9e6b472ae

## EXTERNAL_SOURCE_RECORDS

Source ID: CPYTHON-312-CONTEXT-RUN
URL: https://github.com/python/cpython/blob/096a7a6a5d7683234934428ed877ef5c360c3fa1/Doc/library/contextvars.rst
Evidence Tier: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION
Source Blob: 2a79dfe8f81e26eb5a47599c25902fc7f5354b3a
External Evidence: FIXED_PRIMARY_DOCUMENTATION_AND_BOUNDED_LOCAL_CONTROL
Confidence: VERIFIED_FOR_LISTED_FIXTURES_ONLY
Uncertainty: 本次仅查语言库语义及本地 CPython 控制，未测试宿主任意状态或外部效果
Accessed: 2026-12-27 UTC+08:00, pinned 3.12 branch document, not an assertion of release-tag equality

文档的 `Context.run` 说明可传播异常且 callable 所修改的 ContextVar 值归于所运行的 Context 对象，本轮直接测试异常分支，并用显式 reset 作为相反条件

## RAW_SIGNAL_LOG

```python
from contextvars import ContextVar, copy_context
v=ContextVar('state')
v.set('parent')
ctx=copy_context()
def mutate():
    v.set('inside')
    raise ValueError('fixture')
try:
    ctx.run(mutate)
except ValueError as exc:
    assert str(exc)=='fixture'
    print('exception propagated')
else:
    raise AssertionError('expected ValueError')
print('outer',v.get(),'retained',ctx[v])
assert v.get()=='parent'
assert ctx[v]=='inside'
print('reenter',ctx.run(v.get))
assert ctx.run(v.get)=='inside'
ctx2=copy_context()
def clean():
    token=v.set('inside')
    try:
        raise ValueError('fixture')
    finally:
        v.reset(token)
try:
    ctx2.run(clean)
except ValueError:
    print('explicit reset',v.get(),ctx2[v])
else:
    raise AssertionError('expected ValueError')
assert v.get()=='parent' and ctx2[v]=='parent'
```

| 条件 | 外层读回 | 目标 Context 读回 | 异常 |
| --- | --- | --- | --- |
| 写入后异常退出 | parent | inside | ValueError propagated |
| 再进入同一 Context | parent（外层） | inside | 无 |
| finally 显式 reset 后异常退出 | parent | parent | ValueError propagated |

实际退出码 0；异常被捕获且内容匹配，外层绑定恢复与目标 Context 保留修改可同时成立；对照条件的显式 reset 恢复目标对象绑定，不等于任意外部状态回滚

## NEXT_HANDOFF

H2 须核验本日 H1 合并及精确 blob 后再独立执行合成边界控制，区分异常传播、上下文退出、显式对象绑定、授权及效果回执，不将复述 H1 升级为独立证据

## BOUNDARY_CHECK

Boundary Violation: NO
本次只运行标准库内存夹具；宿主真实运行、事务回滚、生产权限、外部效果及独立科研复验均为 NOT_EXECUTED
