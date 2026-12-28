# scikit-learn/scikit-learn · doc/modules/ensemble.rst

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) |
| 来源文件 | [doc/modules/ensemble.rst](https://github.com/scikit-learn/scikit-learn/blob/d7914e80432c3d0ae44911ab67b4aeb0e3c2d391/doc/modules/ensemble.rst) |
| 来源版本 | `d7914e80432c3d0ae44911ab67b4aeb0e3c2d391` |
| 来源目录 Tree | `404f85cc91da07fe56c672bae7240ba99e5639b5` |
| 来源内容 Blob | `6475a86fbdc773fef3b64e6bc41742325d4f5952` |
| 摄取时间 | `2026-12-28T08:55:51.912658+00:00` |
| 归属层 | `machine-learning` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/scikit_learn_scikit_learn/`（按原始 Blob 分级） |
| 上游声明身份 | `COPYING@3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d` |
| 记忆实体 | `external_doc_scikit_learn_scikit_learn_doc_modules_ensemble_rst` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `01fa26e465f23ace5198380051c730fc4dd4b717f77200fac3c57916e3494baf` |
| 原文字节数 | `74754` |
| 原文行数 | `1741` |

## 本次变化

- 新增行数 `1741`.
- 删除行数 `0`.
- 完整 Diff 字节数 `76574`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/scikit-learn/scikit-learn/blob/d7914e80432c3d0ae44911ab67b4aeb0e3c2d391/doc/modules/ensemble.rst).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 6475a86fbdc773fef3b64e6bc41742325d4f5952

@@ -0,0 +1,1741 @@

+.. _ensemble:
+
+===========================================================================
+Ensembles: Gradient boosting, random forests, bagging, voting, stacking
+===========================================================================
+
+.. currentmodule:: sklearn.ensemble
+
+**Ensemble methods** combine the predictions of several
+base estimators built with a given learning algorithm in order to improve
+generalizability / robustness over a single estimator.
+
+Two very famous examples of ensemble methods are :ref:`gradient-boosted trees
+<gradient_boosting>` and :ref:`random forests <forest>`.
+
+More generally, ensemble models can be applied to any base learner beyond
+trees, in averaging methods such as :ref:`Bagging methods <bagging>`,
+:ref:`model stacking <stacking>`, or :ref:`Voting <voting_classifier>`, or in
+boosting, as :ref:`AdaBoost <adaboost>`.
+
+.. _gradient_boosting:
+
+Gradient-boosted trees
+======================
+
+`Gradient Tree Boosting <https://en.wikipedia.org/wiki/Gradient_boosting>`_
+or Gradient Boosted Decision Trees (GBDT) is a generalization
+of boosting to arbitrary differentiable loss functions, see the seminal work of
+[Friedman2001]_. GBDT is an excellent model for both regression and
+classification, in particular for tabular data.
+
+.. topic:: :class:`GradientBoostingClassifier` vs :class:`HistGradientBoostingClassifier`
+
+  Scikit-learn provides two implementations of gradient-boosted trees:
+  :class:`HistGradientBoostingClassifier` vs
+  :class:`GradientBoostingClassifier` for classification, and the
+  corresponding classes for regression. The former can be **orders of
+  magnitude faster** than the latter when the number of samples is
+  larger than tens of thousands of samples.
+
+  Missing values and categorical data are natively supported by the
+  Hist... version, removing the need for additional preprocessing such as
+  imputation.
+
+  :class:`GradientBoostingClassifier` and
+  :class:`GradientBoostingRegressor` might be preferred for small sample
+  sizes since binning may lead to split points that are too approximate
+  in this setting.
+
+.. _histogram_based_gradient_boosting:
+
+Histogram-Based Gradient Boosting
+----------------------------------
+
+Scikit-learn 0.21 introduced two new implementations of
+gradient boosted trees, namely :class:`HistGradientBoostingClassifier`
+and :class:`HistGradientBoostingRegressor`, inspired by
+`LightGBM <https://github.com/lightgbm-org/LightGBM>`__ (See [LightGBM]_).
+
+These histogram-based estimators can be **orders of magnitude faster**
+than :class:`GradientBoostingClassifier` and
+:class:`GradientBoostingRegressor` when the number of samples is larger
+than tens of thousands of samples.
+
+They also have built-in support for missing values, which avoids the need
+for an imputer.
+
+These fast estimators first bin the input samples ``X`` into
+integer-valued bins (typically 256 bins) which tremendously reduces the
+number of splitting points to consider, and allows the algorithm to
+leverage integer-based data structures (histograms) instead of relying on
+sorted continuous values when building the trees. The API of these
+estimators is slightly different, and some of the features from
+:class:`GradientBoostingClassifier` and :class:`GradientBoostingRegressor`
+are not yet supported, for instance some loss functions.
+
+.. rubric:: Examples
+
+* :ref:`sphx_glr_auto_examples_inspection_plot_partial_dependence.py`
+* :ref:`sphx_glr_auto_examples_ensemble_plot_forest_hist_grad_boosting_comparison.py`
+
+Usage
+^^^^^
+
+Most of the parameters are unchanged from
+:class:`GradientBoostingClassifier` and :class:`GradientBoostingRegressor`.
+One exception is the ``max_iter`` parameter that replaces ``n_estimators``, and
+controls the number of iterations of the boosting process::
+
+  >>> from sklearn.ensemble import HistGradientBoostingClassifier
+  >>> from sklearn.datasets import make_hastie_10_2
+
+  >>> X, y = make_hastie_10_2(random_state=0)
+  >>> X_train, X_test = X[:2000], X[2000:]
+  >>> y_train, y_test = y[:2000], y[2000:]
+
+  >>> clf = HistGradientBoostingClassifier(max_iter=100).fit(X_train, y_train)
+  >>> clf.score(X_test, y_test)
+  0.8965
+
+Available losses for **regression** are:
+
+- 'squared_error', which is the default loss;
+- 'absolute_error', which is less sensitive to outliers than the squared error;
+- 'gamma', which is well suited to model strictly positive outcomes;
+- 'poisson', which is well suited to model counts and frequencies;
+- 'quantile', which allows for estimating a conditional quantile that can later
+  be used to obtain prediction intervals.
+
+For **classification**, 'log_loss' is the only option. For binary classification
+it uses the binary log loss, also known as binomial deviance or binary
+cross-entropy. For `n_classes >= 3`, it uses the multi-class log loss function,
+with multinomial deviance and categorical cross-entropy as alternative names.
+The appropriate loss version is selected based on :term:`y` passed to
+:term:`fit`.
+
+The size of the trees can be controlled through the ``max_leaf_nodes``,
+``max_depth``, and ``min_samples_leaf`` parameters.
+
+The number of bins used to bin the data is controlled with the ``max_bins``
+parameter. Using less bins acts as a form of regularization. It is generally
+recommended to use as many bins as possible (255), which is the default.
+
+The ``l2_regularization`` parameter acts as a regularizer for the loss function,
+and corresponds to :math:`\lambda` in the following expression (see equation (2)
+in [XGBoost]_):
+
+.. math::
+
+    \mathcal{L}(\phi) =  \sum_i l(\hat{y}_i, y_i) + \frac12 \sum_k \lambda ||w_k||^2
+
+.. dropdown:: Details on l2 regularization
+
+  It is important to notice that the loss term :math:`l(\hat{y}_i, y_i)` describes
+  only half of the actual loss function except for the pinball loss and absolute
+  error.
+
+  The index :math:`k` refers to the k-th tree in the ensemble of trees. In the
+  case of regression and binary classification, gradient boosting models grow one
+  tree per iteration, then :math:`k` runs up to `max_iter`. In the case of
+  multiclass classification problems, the maximal value of the index :math:`k` is
+  `n_classes` :math:`\times` `max_iter`.
+
+  If :math:`T_k` denotes the number of leaves in the k-th tree, then :math:`w_k`
+  is a vector of length :math:`T_k`, which contains the leaf values of the form `w
+  = -sum_gradient / (sum_hessian + l2_regularization)` (see equation (5) in
+  [XGBoost]_).
+
+  The leaf values :math:`w_k` are derived by dividing the sum of the gradients of
+  the loss function by the combined sum of hessians. Adding the regularization to
+  the denominator penalizes the leaves with small hessians (flat regions),
+  resulting in smaller updates. Those :math:`w_k` values contribute then to the
+  model's prediction for a given input that ends up in the corresponding leaf. The
+  final prediction is the sum of the base prediction and the contributions from
+  each tree. The result of that sum is then transformed by the inverse link
+  function depending on the choice of the loss function (see
+  :ref:`gradient_boosting_formulation`).
+
+  Notice that the original paper [XGBoost]_ introduces a term :math:`\gamma\sum_k
+  T_k` that penalizes the number of leaves (making it a smooth version of
+  `max_leaf_nodes`) not presented here as it is not implemented in scikit-learn;
+  whereas :math:`\lambda` penalizes the magnitude of the individual tree
+  predictions before being rescaled by the learning rate, see
+  :ref:`gradient_boosting_shrinkage`.
+
+
+Note that **early-stopping is enabled by default if the number of samples is
+larger than 10,000**. The early-stopping behaviour is controlled via the
+``early_stopping``, ``scoring``, ``validation_fraction``,
+``n_iter_no_change``, and ``tol`` parameters. It is possible to early-stop
+using an arbitrary :term:`scorer`, or just the training or validation loss.
+Note that for technical reasons, using a callable as a scorer is significantly slower
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
