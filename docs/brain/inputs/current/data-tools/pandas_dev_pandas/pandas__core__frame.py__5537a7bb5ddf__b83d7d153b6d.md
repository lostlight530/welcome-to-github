# pandas-dev/pandas · pandas/core/frame.py

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [pandas-dev/pandas](https://github.com/pandas-dev/pandas) |
| 来源文件 | [pandas/core/frame.py](https://github.com/pandas-dev/pandas/blob/b83d7d153b6dc6c7c101120cefc161b47d34b49a/pandas/core/frame.py) |
| 来源版本 | `b83d7d153b6dc6c7c101120cefc161b47d34b49a` |
| 来源目录 Tree | `45a4f1d532cb26b6e2482b21f103b8075cb056b0` |
| 来源内容 Blob | `5537a7bb5ddfa6cff47758669534f439d93fb32e` |
| 摄取时间 | `2027-01-01T02:29:30.020306+00:00` |
| 归属层 | `data-tools` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/pandas_dev_pandas/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@bd1cc2a30c626d0bbe43ab6ec1c4744c2e2df831` |
| 记忆实体 | `external_doc_pandas_dev_pandas_pandas_core_frame_py` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `1c2934b56ae7e432a912b4af7bd945e8103a3018741f7bde85fa6e8c2852006a` |
| 原文字节数 | `747157` |
| 原文行数 | `20880` |

## 本次变化

- 新增行数 `1`.
- 删除行数 `1`.
- 完整 Diff 字节数 `494`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- -----------------------------------------------------------------------
- DataFrame class

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/pandas-dev/pandas/blob/b83d7d153b6dc6c7c101120cefc161b47d34b49a/pandas/core/frame.py).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 5537a7bb5ddfa6cff47758669534f439d93fb32e

@@ -4831,7 +4831,7 @@

 
         if isinstance(key, DataFrame) or getattr(key, "ndim", None) == 2:
             self._setitem_frame(key, value)
-        elif isinstance(key, (Series, np.ndarray, list, Index)):
+        elif isinstance(key, (Series, np.ndarray, list, Index, abc.MappingView)):
             self._setitem_array(key, value)
         elif isinstance(value, DataFrame):
             self._set_item_frame_value(key, value)
```

</details>
