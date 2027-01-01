# scikit-learn/scikit-learn · doc/modules/linear_model.rst

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) |
| 来源文件 | [doc/modules/linear_model.rst](https://github.com/scikit-learn/scikit-learn/blob/344c53725ef4d2fe1b58431a0f2ace52895fa1fe/doc/modules/linear_model.rst) |
| 来源版本 | `344c53725ef4d2fe1b58431a0f2ace52895fa1fe` |
| 来源目录 Tree | `05b8942d3d86212b687e7bf303cee7fbd0203e1c` |
| 来源内容 Blob | `6619dbec06a40a4f6669e14d669ab63d8f9e4f9d` |
| 摄取时间 | `2027-01-01T02:29:24.946628+00:00` |
| 归属层 | `machine-learning` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/scikit_learn_scikit_learn/`（按原始 Blob 分级） |
| 上游声明身份 | `COPYING@3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d` |
| 记忆实体 | `external_doc_scikit_learn_scikit_learn_doc_modules_linear_model_rst` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `4ac57644c748f93c31db8b22d5589435eb08e594bdddec6e60e85e1a0d0c90f5` |
| 原文字节数 | `106440` |
| 原文行数 | `2341` |

## 本次变化

- 新增行数 `15`.
- 删除行数 `0`.
- 完整 Diff 字节数 `1165`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/scikit-learn/scikit-learn/blob/344c53725ef4d2fe1b58431a0f2ace52895fa1fe/doc/modules/linear_model.rst).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 6619dbec06a40a4f6669e14d669ab63d8f9e4f9d

@@ -447,6 +447,21 @@

   the stopping criterion is
 
   .. math:: G(w, cr) \leq \text{tol} \frac{||y||_2^2}{n_{\text{samples}}}\,.
+
+  As the squared error is strongly convex in the predictions :math:`Xw`, the duality
+  gap also bounds the distance between the current predictions and the ones of the
+  solution :math:`w^\star` on the training data:
+
+  .. math::
+    \frac{1}{n_{\text{samples}}} ||Xw - Xw^\star||_2^2
+    \leq 2 (P(w) - P(w^\star)) \leq 2 G(w, v)\,.
+
+  If the solver has converged, the root mean squared difference of these predictions
+  is therefore at most :math:`\sqrt{2\,\text{tol}}` times the standard deviation of
+  :math:`y`, i.e. 1.4% for `tol=1e-4`. Without intercept, :math:`y` is not centered
+  and the root mean square of :math:`y` takes the place of the standard deviation.
+  Note that this is the accuracy of the optimization, it does not tell how well the
+  model predicts on new data.
 
 A clever method to speedup the coordinate descent algorithm is to screen features. The
 idea is to identify and exclude features with solution :math:`w_j = 0` as early as
```

</details>
