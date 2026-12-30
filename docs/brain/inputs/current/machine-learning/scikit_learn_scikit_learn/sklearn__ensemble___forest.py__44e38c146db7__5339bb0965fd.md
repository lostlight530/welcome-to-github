# scikit-learn/scikit-learn · sklearn/ensemble/_forest.py

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) |
| 来源文件 | [sklearn/ensemble/_forest.py](https://github.com/scikit-learn/scikit-learn/blob/5339bb0965fddbb2d876ac25fd2688ac923c0417/sklearn/ensemble/_forest.py) |
| 来源版本 | `5339bb0965fddbb2d876ac25fd2688ac923c0417` |
| 来源目录 Tree | `0d0ef0dbdfc1e243448619757cb9a8cd03fc817d` |
| 来源内容 Blob | `44e38c146db7c88de0b3072fdd9edb924ef45d4b` |
| 摄取时间 | `2026-12-30T02:28:36.373783+00:00` |
| 归属层 | `machine-learning` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/scikit_learn_scikit_learn/`（按原始 Blob 分级） |
| 上游声明身份 | `COPYING@3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d` |
| 记忆实体 | `external_doc_scikit_learn_scikit_learn_sklearn_ensemble_forest_py` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `cd489143688dd4c0efd325c8ae3864d3ed538219c1d108784399ded93597cd8b` |
| 原文字节数 | `126097` |
| 原文行数 | `3150` |

## 本次变化

- 新增行数 `77`.
- 删除行数 `7`.
- 完整 Diff 字节数 `9640`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Authors: The scikit-learn developers
- SPDX-License-Identifier: BSD-3-Clause

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/scikit-learn/scikit-learn/blob/5339bb0965fddbb2d876ac25fd2688ac923c0417/sklearn/ensemble/_forest.py).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 44e38c146db7c88de0b3072fdd9edb924ef45d4b

@@ -1561,20 +1561,25 @@

     n_estimators : int, default=100
         The number of trees in the forest.
 
-    criterion : {"squared_error", "absolute_error", "poisson"}, default="squared_error"
+    criterion : {"squared_error", "absolute_error", "quantile", "poisson"}, \
+            default="squared_error"
         The function to measure the quality of a split. Supported criteria
         are "squared_error" for the mean squared error, which is equal to
         variance reduction as feature selection criterion and minimizes the L2
         loss using the mean of each terminal node, "absolute_error" for the mean
         absolute error, which minimizes the L1 loss using the median of each terminal
-        node, and "poisson" which uses reduction in Poisson deviance to find splits,
-        also using the mean of each terminal node.
+        node, "quantile" which minimizes the pinball loss using the quantile of each
+        terminal node (controlled by ``quantile``), and "poisson" which uses reduction
+        in Poisson deviance to find splits, also using the mean of each terminal node.
 
         .. versionadded:: 1.0
            Poisson criterion.
 
         .. versionchanged:: 1.9
             Criterion `"friedman_mse"` was deprecated.
+
+        .. versionadded:: 1.11
+           Quantile/Pinball loss criterion
 
     max_depth : int, default=None
         The maximum depth of the tree. If None, then nodes are expanded until
@@ -1659,6 +1664,10 @@

         Provide a callable with signature `metric(y_true, y_pred)` to use a
         custom metric. Only available if `bootstrap=True`.
 
+        The default metric is not meaningful with ``criterion="quantile"``. Pass
+        a callable instead, e.g. ``partial(mean_pinball_loss, alpha=quantile)``.
+        Note that ``oob_score_`` is then a loss, i.e. lower is better.
+
         For an illustration of out-of-bag (OOB) error estimation, see the example
         :ref:`sphx_glr_auto_examples_ensemble_plot_ensemble_oob.py`.
 
@@ -1721,6 +1730,21 @@

         Read more in the :ref:`User Guide <monotonic_cst_gbdt>`.
 
         .. versionadded:: 1.4
+
+    quantile : float, default=None
+        The quantile to predict, strictly between 0 and 1. It must be set when
+        ``criterion="quantile"`` and is ignored for the other criteria.
+
+        For quantiles far from 0.5, small leaves (especially leaves smaller than
+        ``1 / min(quantile, 1 - quantile)``) bias the predictions towards the
+        center of the distribution. See
+        :ref:`sphx_glr_auto_examples_ensemble_plot_quantile_regression_with_trees.py`
+        for a discussion on tuning the tree-growth parameters.
+
+        ``quantile=0.5`` gives the same splits and predictions as
+        ``criterion="absolute_error"``, but impurities half as large.
+
+        .. versionadded:: 1.11
 
     categorical_features : array-like of {bool, int, str} of shape (n_features,) or \
         (n_categorical_features,), or "from_dtype", default=None
@@ -1744,7 +1768,7 @@

 
         Trees in the forest use the best split strategy, so categorical
         features are only supported for single-output regression, and not with
-        `criterion="absolute_error"`.
+        `criterion="absolute_error"` or `criterion="quantile"`.
 
         ``warm_start`` is not supported when categorical features are used.
 
@@ -1833,6 +1857,11 @@

     rather than ``n_features / 3``. The latter was originally suggested in
     [1]_, whereas the former was more recently justified empirically in [2]_.
 
+    With ``criterion="quantile"``, the forest estimates a single quantile, at the
+    level set by ``quantile``, by averaging the leaf quantiles of trees grown to
+    minimize the pinball loss. In contrast, the "Quantile Regression Forests" of
+    [3]_ can predict all quantile levels with a single fit based on the squared error.
+
     References
     ----------
     .. [1] :doi:`L. Breiman, "Random Forests", Machine Learning, 45(1), 5-32, 2001.
@@ -1840,6 +1869,9 @@

 
     .. [2] P. Geurts, D. Ernst., and L. Wehenkel, "Extremely randomized
            trees", Machine Learning, 63(1), 3-42, 2006.
+
+    .. [3] N. Meinshausen, "Quantile Regression Forests", Journal of Machine
+           Learning Research, 7, 983-999, 2006.
 
     Examples
     --------
@@ -1881,6 +1913,7 @@

         ccp_alpha=0.0,
         max_samples=None,
         monotonic_cst=None,
+        quantile=None,
         categorical_features=None,  # TODO(1.13): change default to "from_dtype"
     ):
         super().__init__(
@@ -1898,6 +1931,7 @@

                 "random_state",
                 "ccp_alpha",
                 "monotonic_cst",
+                "quantile",
                 "categorical_features",
             ),
             bootstrap=bootstrap,
@@ -1929,6 +1963,7 @@

         self.min_impurity_decrease = min_impurity_decrease
         self.ccp_alpha = ccp_alpha
         self.monotonic_cst = monotonic_cst
+        self.quantile = quantile
         self.categorical_features = categorical_features
 
 
@@ -2362,17 +2397,22 @@

     n_estimators : int, default=100
         The number of trees in the forest.
 
-    criterion : {"squared_error", "absolute_error", "poisson"}, default="squared_error"
+    criterion : {"squared_error", "absolute_error", "quantile", "poisson"}, \
+            default="squared_error"
         The function to measure the quality of a split. Supported criteria
         are "squared_error" for the mean squared error, which is equal to
         variance reduction as feature selection criterion and minimizes the L2
         loss using the mean of each terminal node, "absolute_error" for the mean
         absolute error, which minimizes the L1 loss using the median of each terminal
-        node, and "poisson" which uses reduction in Poisson deviance to find splits,
-        also using the mean of each terminal node.
+        node, "quantile" which minimizes the pinball loss using the quantile of each
+        terminal node (controlled by ``quantile``), and "poisson" which uses reduction
+        in Poisson deviance to find splits, also using the mean of each terminal node.
 
         .. versionchanged:: 1.9
             Criterion `"friedman_mse"` was deprecated.
+
+        .. versionadded:: 1.11
+           Quantile/Pinball loss criterion
 
     max_depth : int, default=None
         The maximum depth of the tree. If None, then nodes are expanded until
@@ -2457,6 +2497,10 @@

         Provide a callable with signature `metric(y_true, y_pred)` to use a
         custom metric. Only available if `bootstrap=True`.
 
+        The default metric is not meaningful with ``criterion="quantile"``. Pass
+        a callable instead, e.g. ``partial(mean_pinball_loss, alpha=quantile)``.
+        Note that ``oob_score_`` is then a loss, i.e. lower is better.
+
         For an illustration of out-of-bag (OOB) error estimation, see the example
         :ref:`sphx_glr_auto_examples_ensemble_plot_ensemble_oob.py`.
 
@@ -2523,6 +2567,21 @@

         Read more in the :ref:`User Guide <monotonic_cst_gbdt>`.
 
         .. versionadded:: 1.4
+
+    quantile : float, default=None
+        The quantile to predict, strictly between 0 and 1. It must be set when
+        ``criterion="quantile"`` and is ignored for the other criteria.
+
+        For quantiles far from 0.5, small leaves (especially leaves smaller than
+        ``1 / min(quantile, 1 - quantile)``) bias the predictions towards the
+        center of the distribution. See
+        :ref:`sphx_glr_auto_examples_ensemble_plot_quantile_regression_with_trees.py`
+        for a discussion on tuning the tree-growth parameters.
+
+        ``quantile=0.5`` gives the same splits and predictions as
+        ``criterion="absolute_error"``, but impurities half as large.
+
+        .. versionadded:: 1.11
 
     categorical_features : array-like of {bool, int, str} of shape (n_features,) or \
         (n_categorical_features,), or "from_dtype", default=None
@@ -2620,10 +2679,18 @@

     reduce memory consumption, the complexity and size of the trees should be
     controlled by setting those parameter values.
 
+    With ``criterion="quantile"``, the forest estimates a single quantile, at the
+    level set by ``quantile``, by averaging the leaf quantiles of trees grown to
+    minimize the pinball loss. In contrast, the "Quantile Regression Forests" of
+    [2]_ can predict all quantile levels with a single fit based on the squared error.
+
     References
     ----------
     .. [1] P. Geurts, D. Ernst., and L. Wehenkel, "Extremely randomized trees",
            Machine Learning, 63(1), 3-42, 2006.
+
+    .. [2] N. Meinshausen, "Quantile Regression Forests", Journal of Machine
+           Learning Research, 7, 983-999, 2006.
 
     Examples
     --------
@@ -2666,6 +2733,7 @@

         ccp_alpha=0.0,
         max_samples=None,
         monotonic_cst=None,
+        quantile=None,
         categorical_features=None,  # TODO(1.13): change default to "from_dtype"
     ):
         super().__init__(
@@ -2683,6 +2751,7 @@

                 "random_state",
                 "ccp_alpha",
                 "monotonic_cst",
+                "quantile",
                 "categorical_features",
             ),
             bootstrap=bootstrap,
@@ -2714,6 +2783,7 @@

         self.min_impurity_decrease = min_impurity_decrease
         self.ccp_alpha = ccp_alpha
         self.monotonic_cst = monotonic_cst
+        self.quantile = quantile
         self.categorical_features = categorical_features
```

</details>
