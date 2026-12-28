# scikit-learn/scikit-learn · doc/modules/linear_model.rst

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) |
| 来源文件 | [doc/modules/linear_model.rst](https://github.com/scikit-learn/scikit-learn/blob/d7914e80432c3d0ae44911ab67b4aeb0e3c2d391/doc/modules/linear_model.rst) |
| 来源版本 | `d7914e80432c3d0ae44911ab67b4aeb0e3c2d391` |
| 来源目录 Tree | `404f85cc91da07fe56c672bae7240ba99e5639b5` |
| 来源内容 Blob | `edcc490fd5f250328164de80a2b774de94945711` |
| 摄取时间 | `2026-12-28T08:55:52.306996+00:00` |
| 归属层 | `machine-learning` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/scikit_learn_scikit_learn/`（按原始 Blob 分级） |
| 上游声明身份 | `COPYING@3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d` |
| 记忆实体 | `external_doc_scikit_learn_scikit_learn_doc_modules_linear_model_rst` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `ca9da8effa927346e7333ebcc08b284a7e05cf594add568acf31ed563a2a369b` |
| 原文字节数 | `100060` |
| 原文行数 | `2234` |

## 本次变化

- 新增行数 `2234`.
- 删除行数 `0`.
- 完整 Diff 字节数 `102373`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/scikit-learn/scikit-learn/blob/d7914e80432c3d0ae44911ab67b4aeb0e3c2d391/doc/modules/linear_model.rst).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ edcc490fd5f250328164de80a2b774de94945711

@@ -0,0 +1,2234 @@

+.. _linear_model:
+
+=============
+Linear Models
+=============
+
+.. currentmodule:: sklearn.linear_model
+
+Linear models cover a wide range of different models, most of them regressors but
+also some important classifiers. What they all have in common is that their predictions
+are a linear combination of the :math:`p=n_{\text{features}}` features, or a function
+thereof. This linear combination is learned from the data and parametrized by
+coefficients :math:`w`. In mathematical notation, the predicted value :math:`\hat{y}`
+can be written as
+
+.. math::    \hat{y}(w, x) = w_0 + w_1 x_1 + ... + w_p x_p
+
+or, more generally, :math:`\hat{y}(w, x) = h(w_0 + w_1 x_1 + ...)` with some inverse
+link or response function :math:`h`.
+Across the module, we designate the vector :math:`w = (w_1, ..., w_p)` as ``coef_`` and
+:math:`w_0` as ``intercept_``. For brevity, we denote the linear predictor as
+
+.. math:: Xw = w_0 + X \cdot w \,,
+
+such that it includes the intercept :math:`w_0`. You might also think of :math:`X` as
+the data matrix extended by a column of ones. In the implementation, scikit-learn
+tries to avoid as much as possible to build this extended matrix explicitly which would
+double the memory consumption. For norms of the coefficients as used in penalties, the
+intercept is always excluded, for example:
+
+.. math:: ||w||_2^2 = w_1^2 + ... + w_p^2 \,.
+
+A consequence of the common linear predictor for all linear models is that each feature
+in `X` as passed to `fit` contributes a separate additive linear term. Non-linear terms
+and interactions of features must be added in the preprocessing as shown further down
+in :ref:`Polynomial regression <polynomial_regression>`. On top, it is considered good
+practice to standardize `X` before fitting a linear model.
+
+To perform classification with generalized linear models, see
+:ref:`Logistic_regression`.
+
+.. _ordinary_least_squares:
+
+Ordinary Least Squares
+=======================
+
+:class:`LinearRegression` predicts the conditional expectation :math:`E(y|X)` by the
+linear predictor :math:`Xw`. The coefficients and the intercept are fitted to minimize
+the residual sum of squares between the observed targets in the dataset, and the
+targets predicted by the linear approximation. Mathematically, it solves the least
+squares problem:
+
+.. math:: \min_{w} || X w - y||_2^2
+
+.. figure:: ../auto_examples/linear_model/images/sphx_glr_plot_ols_ridge_001.png
+   :target: ../auto_examples/linear_model/plot_ols_ridge.html
+   :align: center
+   :scale: 50%
+
+:class:`LinearRegression` takes in its ``fit`` method arguments ``X``, ``y``,
+``sample_weight`` and stores the coefficients :math:`w` of the linear model in its
+``coef_`` and ``intercept_`` attributes::
+
+    >>> from sklearn.linear_model import LinearRegression
+    >>> reg = LinearRegression()
+    >>> reg.fit([[0, 0], [1, 1], [2, 2]], [0, 1, 2])
+    LinearRegression()
+    >>> reg.coef_
+    array([0.5, 0.5])
+    >>> reg.intercept_
+    0.0
+
+When features are correlated, e.g. some columns of the design matrix :math:`X` have an
+approximately linear dependence, the design matrix becomes ill-conditioned (close to
+singular) and as a result, the least squares estimate becomes highly sensitive
+to random errors or small changes in the observed target :math:`y`, leading to a large
+inflation of the variance of the estimated coefficients. This situation of
+*multicollinearity* can arise, for example, when data are collected without an
+experimental design like in an observational study.
+
+One possible remedy is to add a penalty for the size of the coefficients as in
+:ref:`Ridge regression <ridge_regression>`.
+
+.. dropdown:: Weighted Least Squares
+
+  With sample weights :math:`s=\text{sample_weight}`, :class:`LinearRegression`
+  minimizes the weighted squared error:
+
+  .. math:: \min_{w} \sum_i s_i (X_i w - y_i)^2
+
+.. dropdown:: Complexity of OLS
+
+  For dense `X`, the least squares solution is computed using the singular value
+  decomposition of :math:`X` via :func:`SciPy lstsq <scipy:scipy.linalg.lstsq>`.
+  For a matrix :math:`X` of shape `(n, p)=(n_samples, n_features)` this method has a
+  cost of :math:`O(\max(n, p)\min(n, p)^2)`.
+
+  For sparse `X`, the least squares problem is solved by the iterative solver
+  :func:`SciPy lsqr <scipy:scipy.sparse.linalg.lsqr>`.
+
+.. rubric:: Examples
+
+* :ref:`sphx_glr_auto_examples_linear_model_plot_ols_ridge.py`
+
+Non-Negative Least Squares
+--------------------------
+
+It is possible to constrain all the coefficients to be non-negative, which may
+be useful when they represent some physical or naturally non-negative
+quantities (e.g., frequency counts or prices of goods).
+:class:`LinearRegression` accepts a boolean ``positive``
+parameter: when set to `True`, `Non-Negative Least Squares
+<https://en.wikipedia.org/wiki/Non-negative_least_squares>`_ are then applied via
+:func:`SciPy nnls <scipy:scipy.optimize.nnls>`.
+
+.. rubric:: Examples
+
+* :ref:`sphx_glr_auto_examples_linear_model_plot_nnls.py`
+
+
+.. _ridge_regression:
+
+Ridge regression and classification
+===================================
+
+Regression
+----------
+
+:class:`Ridge` regression addresses some of the problems of
+:ref:`ordinary_least_squares` by imposing a penalty on the size of the
+coefficients in the form of an :math:`\ell_2`-norm. The ridge coefficients minimize a
+penalized residual sum of squares
+
+.. math::
+
+   \min_{w} || X w - y||_2^2 + \alpha ||w||_2^2
+
+The penalty strength :math:`\alpha \geq 0` controls the amount of shrinkage of the
+estimated coefficients: the larger the value of :math:`\alpha`, the greater the amount
+of shrinkage toward zero. This shrinkage causes a bias of the estimated coefficients
+but it offers at least two advantages w.r.t. ordinary least squares, see
+[HK1970]_:
+
+- The estimated coefficients become more robust to collinearity and ill-conditioning.
+- For an appropriate choice of `alpha`, the expected out-of-sample squared error
+  (*risk*) is lower, i.e. the expected prediction accuracy is better.
+
+.. note:: **Penalty and feature standardization**
+
+  Because Ridge penalizes coefficient magnitudes, feature scales matter: for a
+  comparable effect on the target, a feature with larger values can have a smaller
+  coefficient and be penalized less. :ref:`Standardizing <preprocessing_scaler>`
+  features makes the penalty more comparable across them.
+
+  .. dropdown:: Example
+
+    If distances of cities of a country (in meters, typically several thousands) and
+    travel times between cities (in hours, typically smaller 24) have similar effect on
+    the target, Ridge will tend to shrink the travel time coefficient more when the
+    features are unstandardized.
+
+.. dropdown:: Weighted Ridge regression
+
+  With sample weights :math:`s=\text{sample_weight}`, :class:`Ridge` minimizes:
+
+  .. math:: \min_{w} \sum_i s_i (X_i w - y_i)^2 + \alpha ||w||_2^2
+
+.. figure:: ../auto_examples/linear_model/images/sphx_glr_plot_ridge_path_001.png
+   :target: ../auto_examples/linear_model/plot_ridge_path.html
+   :align: center
+   :scale: 50%
+
+
+As with other linear models, :class:`Ridge` takes the arrays ``X`` and ``y`` in its
+``fit`` methods and stores the coefficients :math:`w` in its attribute ``coef_`` and
+:math:`w_0` as ``intercept_``::
+
+    >>> from sklearn.linear_model import Ridge
+    >>> reg = Ridge(alpha=.5)
+    >>> reg.fit([[0, 0], [0, 0], [1, 1]], [0, .1, 1])
+    Ridge(alpha=0.5)
+    >>> reg.coef_
+    array([0.34545455, 0.34545455])
+    >>> reg.intercept_
+    np.float64(0.13636)
+
+Note that the class :class:`Ridge` implements different algorithms, all with different
+strengths and weaknesses, to solve the minimization problem. They are exposed as
+parameter `solver`. To ease this choice, the option `solver="auto"` automatically
+selects a suitable solver for the data and settings at hand. It will choose between the
+`"lbfgs"`, `"cholesky"`, and `"sparse_cg"` solvers. :class:`Ridge` will begin checking
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
