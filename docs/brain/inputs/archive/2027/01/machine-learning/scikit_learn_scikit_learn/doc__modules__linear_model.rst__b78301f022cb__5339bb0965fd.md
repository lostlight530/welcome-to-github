# scikit-learn/scikit-learn · doc/modules/linear_model.rst

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) |
| 来源文件 | [doc/modules/linear_model.rst](https://github.com/scikit-learn/scikit-learn/blob/5339bb0965fddbb2d876ac25fd2688ac923c0417/doc/modules/linear_model.rst) |
| 来源版本 | `5339bb0965fddbb2d876ac25fd2688ac923c0417` |
| 来源目录 Tree | `0d0ef0dbdfc1e243448619757cb9a8cd03fc817d` |
| 来源内容 Blob | `b78301f022cb6bea5507cc3dc85470fbf4475a4f` |
| 摄取时间 | `2026-12-30T02:28:34.282408+00:00` |
| 归属层 | `machine-learning` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/scikit_learn_scikit_learn/`（按原始 Blob 分级） |
| 上游声明身份 | `COPYING@3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d` |
| 记忆实体 | `external_doc_scikit_learn_scikit_learn_doc_modules_linear_model_rst` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `4e009b1c83306c0ebbd812d7c1f23645e56ba4c970ca9f6b5dc84c83cd1eebd7` |
| 原文字节数 | `105654` |
| 原文行数 | `2326` |

## 本次变化

- 新增行数 `177`.
- 删除行数 `85`.
- 完整 Diff 字节数 `18181`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/scikit-learn/scikit-learn/blob/5339bb0965fddbb2d876ac25fd2688ac923c0417/doc/modules/linear_model.rst).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ b78301f022cb6bea5507cc3dc85470fbf4475a4f

@@ -1416,6 +1416,9 @@

 The default ``solver="auto"`` picks a solver that suits the penalty: ``"lbfgs"`` for
 ``l1_ratio=0``, otherwise ``"newton-cd-gram"`` if ``n_samples >= n_features`` and
 ``"newton-cd"`` if not. The chosen solver is stored in the attribute ``solver_``.
+Apart from ``"sag"`` and ``"saga"``, the same solvers are available for the
+regressors of the :ref:`generalized_linear_models`, for which ``n_classes = 1``, in
+discussion below.
 
 All solvers minimize the same objective function. They all support dense and sparse
 ``X``, the multinomial loss and no penalty at all (``alpha=0``). They differ in the
@@ -1538,39 +1541,85 @@

 Generalized Linear Models
 =========================
 
-Generalized Linear Models (GLM) extend linear models in two ways
-[10]_. First, the predicted values :math:`\hat{y}` are linked to a linear
-combination of the input variables :math:`X` via an inverse link function
-:math:`h` as
+Generalized Linear Models (GLMs) extend linear regression in two ways. First, the
+predicted value :math:`\hat{y}` is no longer the linear predictor :math:`Xw` itself,
+but the linear predictor passed through an inverse link or response function
+:math:`h`:
 
 .. math::    \hat{y}(w, X) = h(Xw).
 
-Secondly, the squared loss function is replaced by the unit deviance
-:math:`d` of a distribution in the exponential family (or more precisely, a
-reproductive exponential dispersion model (EDM) [11]_).
-
-The minimization problem becomes:
-
-.. math::    \min_{w} \frac{1}{2 n_{\text{samples}}} \sum_i d(y_i, \hat{y}_i) + \frac{\alpha}{2} ||w||_2^2,
-
-where :math:`\alpha` is the L2 regularization penalty. When sample weights are
-provided, the average becomes a weighted average.
-
-The following table lists some specific EDMs and their unit deviance :
-
-================= ================================  ============================================
-Distribution       Target Domain                    Unit Deviance :math:`d(y, \hat{y})`
-================= ================================  ============================================
-Normal            :math:`y \in (-\infty, \infty)`   :math:`(y-\hat{y})^2`
-Bernoulli         :math:`y \in \{0, 1\}`            :math:`2({y}\log\frac{y}{\hat{y}}+({1}-{y})\log\frac{{1}-{y}}{{1}-\hat{y}})`
-Categorical       :math:`y \in \{0, 1, ..., k\}`    :math:`2\sum_{i \in \{0, 1, ..., k\}} I(y = i) y_\text{i}\log\frac{I(y = i)}{\hat{I(y = i)}}`
-Poisson           :math:`y \in [0, \infty)`         :math:`2(y\log\frac{y}{\hat{y}}-y+\hat{y})`
-Gamma             :math:`y \in (0, \infty)`         :math:`2(\log\frac{\hat{y}}{y}+\frac{y}{\hat{y}}-1)`
-Inverse Gaussian  :math:`y \in (0, \infty)`         :math:`\frac{(y-\hat{y})^2}{y\hat{y}^2}`
-================= ================================  ============================================
-
-The Probability Density Functions (PDF) of these distributions are illustrated
-in the following figure,
+Second, the squared error, which is the unit deviance of the Normal distribution, is
+generalized to the unit deviance :math:`d` of a distribution of the exponential
+family, or more precisely, of a reproductive exponential dispersion model (EDM). As
+with the squared error, the target of the estimation remains the expectation of
+:math:`y` given :math:`X`.
+
+:class:`PoissonRegressor`, :class:`GammaRegressor` and :class:`TweedieRegressor`
+implement GLMs for regression::
+
+    >>> from sklearn.linear_model import PoissonRegressor
+    >>> reg = PoissonRegressor(alpha=0.5)
+    >>> reg.fit([[0, 0], [0, 1], [2, 2]], [0, 1, 2])
+    PoissonRegressor(alpha=0.5)
+    >>> reg.coef_
+    array([0.2463, 0.4337])
+    >>> reg.intercept_
+    np.float64(-0.7638)
+    >>> reg.predict([[1, 1]])
+    array([0.9196])
+
+The most prominent GLM, however, is :ref:`Logistic_regression`. It has a Bernoulli
+distribution and a logit link, or a Categorical distribution and a softmax link for
+more than two classes. Being a classifier in scikit-learn, it comes as its own
+estimator :class:`LogisticRegression`. It shares the penalties and the
+:ref:`solvers <logistic_regression_solvers>` with the regressors of this section.
+
+The objective function to minimize is the penalized mean deviance:
+
+.. math::
+
+    \min_{w} \frac{1}{2S}\sum_{i=1}^{n_{\text{samples}}} s_i d(y_i, \hat{y}_i)
+    + \alpha \left(\rho ||w||_1 + \frac{1 - \rho}{2} ||w||_2^2\right)
+
+Here, :math:`\rho=\text{l1_ratio}` gives a pure :math:`\ell_2` penalty for
+:math:`\rho=0` (the default), a pure :math:`\ell_1` penalty for :math:`\rho=1` and an
+Elastic-Net penalty in between. As always, the intercept is not penalized.
+The :math:`s_i` are the weights of the training samples as given by ``sample_weight``,
+and :math:`S = \sum_i s_i` is their sum. Without weights, :math:`s_i=1` and
+:math:`S = n_{\text{samples}}`.
+
+.. note:: **Regularization**
+
+  As for :class:`LogisticRegression`, regularization is applied by default, via
+  ``alpha=1``, and no regularization amounts to setting ``alpha=0``. The scaling of
+  ``alpha`` with ``n_samples`` is, however, different: here, the penalty is not scaled
+  by :math:`1/S`. This is the same scaling behaviour as for :class:`Lasso` and
+  :class:`ElasticNet`, see the note in :ref:`lasso`.
+  As half the unit deviance of the Bernoulli distribution is the log loss, a penalty
+  ``alpha`` of the GLMs in this section corresponds to ``alpha * S`` in
+  :class:`LogisticRegression`. In particular, the default ``alpha=1`` is a much
+  stronger penalty here.
+
+The following table lists some distributions, their unit deviance and the estimator that
+minimizes it:
+
+================ =============================== ==================================================== ===========================
+Distribution     Target Domain                   Unit Deviance :math:`d(y, \hat{y})`                  Estimator
+================ =============================== ==================================================== ===========================
+Normal           :math:`y \in (-\infty, \infty)` :math:`(y-\hat{y})^2`                                :class:`ElasticNet`
+Bernoulli        :math:`y \in \{0, 1\}`          :math:`-2(y\log\hat{y}+(1-y)\log(1-\hat{y}))`        :class:`LogisticRegression`
+Categorical      :math:`y \in \{1, \ldots, K\}`  :math:`-2\sum_{k=1}^{K} [y = k] \log\hat{y}_k`       :class:`LogisticRegression`
+Poisson          :math:`y \in [0, \infty)`       :math:`2(y\log\frac{y}{\hat{y}}-y+\hat{y})`          :class:`PoissonRegressor`
+Gamma            :math:`y \in (0, \infty)`       :math:`2(\log\frac{\hat{y}}{y}+\frac{y}{\hat{y}}-1)` :class:`GammaRegressor`
+Inverse Gaussian :math:`y \in (0, \infty)`       :math:`\frac{(y-\hat{y})^2}{y\hat{y}^2}`             :class:`TweedieRegressor`
+================ =============================== ==================================================== ===========================
+
+For the Categorical distribution, :math:`\hat{y}_k` is the predicted probability of
+class :math:`k` and the Iverson bracket :math:`[y = k]` equals :math:`1` if
+:math:`y = k` and :math:`0` otherwise.
+
+The Probability Density Functions (PDF) of some of these distributions are illustrated
+in the following figure.
 
 .. figure:: ./glm_data/poisson_gamma_tweedie_distributions.png
    :align: center
@@ -1582,65 +1631,105 @@

    distribution, but not for the Gamma distribution which has a strictly
    positive target domain.
 
-The Bernoulli distribution is a discrete probability distribution modelling a
-Bernoulli trial - an event that has only two mutually exclusive outcomes.
-The Categorical distribution is a generalization of the Bernoulli distribution
-for a categorical random variable. While a random variable in a Bernoulli
-distribution has two possible outcomes, a Categorical random variable can take
-on one of K possible categories, with the probability of each category
-specified separately.
-
-The choice of the distribution depends on the problem at hand:
+All these deviances are strictly consistent scoring functions for the expectation,
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
