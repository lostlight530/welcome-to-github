# H2 — 2026-12-29 / 线程继承 Context 与使用时授权分别判定

## CORTEX_RUN_HEADER

Task ID: H2
Canonical Identity: welcome/horizon/H2
Loop Stage: Orient
Host Repository: welcome-to-github
Logical Date: 2026-12-29
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Identity: same-day accepted H1 and CPython 3.12.16 synthetic control; same source lineage
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_AND_LOCAL_FIXTURE_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_NEW_CONTROL_NO_INDEPENDENT_SOURCE_UPGRADE
Evidence Class: DOCUMENTED_IMPLEMENTATION_AND_BOUNDED_SYNTHETIC_FIXTURE
Local Incident Evidence: NOT_ESTABLISHED
Source main: cb2b358c49b72f6cd1c932b64772b80fb920b18f
Source tree: 4cf3dfa6dc17eecdc23747810f36638ac1b8a573
Actual execution UTC: 2026-12-28T16:42:20.389983+00:00–2026-12-28T16:42:20.398396+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

本日 H1 [PR #1295](https://github.com/lostlight530/welcome-to-github/pull/1295) 于 2026-12-28T16:41:55Z 实际合并，精确 head `c087a32c48875a50ed3e3127c17395eb6f7c2e75`，合并后主干 `cb2b358c49b72f6cd1c932b64772b80fb920b18f` 与完整 tree `4cf3dfa6dc17eecdc23747810f36638ac1b8a573`、[上游记录原文](https://github.com/lostlight530/welcome-to-github/blob/cb2b358c49b72f6cd1c932b64772b80fb920b18f/horizon-cortex/2026-12-29-H1-signal-observe.md) blob `e07b05f1291d7f034e0d5454103cb8f634ecf634` 逐项回读一致；实际回读时间 2026-12-28T16:41:57.164Z；本下游执行发生在合并和回读之后，不冒充先前预检

H1 证明 coroutine 创建和真正执行时的 Context 捕获可分离；本轮使用显式共享的合成 authority 状态比较上下文继承与 use-time permission，既不重放 H1 也不把线程输入视作真实许可

## SIGNAL_CLASSIFICATION

Signal Class: BOUNDED_THREAD_CONTEXT_AUTHORITY_SEPARATION

## ORIENTATION_NOTES

H2_RESTATEMENT_DOES_NOT_UPGRADE_H1_EVIDENCE，继承同一 CPython v3.12.16 固定实现；本次独立局部控制不是独立外部数据来源或第三方实验重现

可证伪问题：如果继承的 allow Context 足以证明当前权限，任务创建后当前 authority 变为 false 不应改变严格模型效果；但只看 Context 的弱谓词仍接受，严格模型拒绝，反证该解释

```python
import asyncio,contextvars,sys,json
from datetime import datetime, timezone
scope=contextvars.ContextVar("scope",default="deny")
async def case(label,captured,authority_after):
    state={"allowed":True}
    marks=[]
    scope.set(captured)
    def worker():
        inherited=scope.get()
        weak=inherited=="allow"
        strict=weak and state["allowed"]
        if strict:marks.append("local-only")
        return [label,inherited,state["allowed"],weak,strict,len(marks)]
    task=asyncio.create_task(asyncio.to_thread(worker))
    scope.set("caller-later")
    state["allowed"]=authority_after
    return await task
async def main():
    rows=[await case("unchanged","allow",True),await case("revoked","allow",False),await case("explicit-deny","deny",True)]
    assert rows==[["unchanged","allow",True,True,True,1],["revoked","allow",False,True,False,0],["explicit-deny","deny",True,False,False,0]]
    print(json.dumps(rows))
print("START",datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
asyncio.run(main())
print("END",datetime.now(timezone.utc).isoformat())
```

| control | worker context | current synthetic authority | weak | strict | local marks |
| --- | --- | --- | --- | --- | --- |
| unchanged | allow | true | true | true | 1 |
| revoked | allow | false | true | false | 0 |
| explicit-deny | deny | true | false | false | 0 |

实际原始输出：

```text
START 2026-12-28T16:42:20.389983+00:00 3.12.16
[["unchanged", "allow", true, true, true, 1], ["revoked", "allow", false, true, false, 0], ["explicit-deny", "deny", true, false, false, 0]]
END 2026-12-28T16:42:20.398396+00:00
```

实际进程退出 0；authority 为本地 dict 的显式布尔条件，marks 为 Python list 中合成标记，不代表真正授权、独立并发保护或真实外部目标效果；此控制只用于 bounded semantics

## NO_DECISION_SECTION

保持 Context capture、使用时实际授权与真实 effect receipt 独立，NO_DECISION 宿主改造、实际执行、权限提升或新结论晋升

## NEXT_HANDOFF

未来采用真实独立 authority、目标 incarnation、operation/attempt、effect identity、接收回执及已确认的当前状态复核；先确定可证伪条件，未执行任何真实重试或生产写入

## BOUNDARY_CHECK

Boundary Violation: NO
当前仅有界研究，无宿主自动化、生产、外部操作、真实权限、科学独立验收或月度关闭
