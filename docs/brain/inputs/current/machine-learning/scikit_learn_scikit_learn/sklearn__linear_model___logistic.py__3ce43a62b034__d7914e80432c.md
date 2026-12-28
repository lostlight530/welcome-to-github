# scikit-learn/scikit-learn · sklearn/linear_model/_logistic.py

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) |
| 来源文件 | [sklearn/linear_model/_logistic.py](https://github.com/scikit-learn/scikit-learn/blob/d7914e80432c3d0ae44911ab67b4aeb0e3c2d391/sklearn/linear_model/_logistic.py) |
| 来源版本 | `d7914e80432c3d0ae44911ab67b4aeb0e3c2d391` |
| 来源目录 Tree | `404f85cc91da07fe56c672bae7240ba99e5639b5` |
| 来源内容 Blob | `3ce43a62b0341b9abeea255adcf1c87e3367851a` |
| 摄取时间 | `2026-12-28T08:55:53.517035+00:00` |
| 归属层 | `machine-learning` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/scikit_learn_scikit_learn/`（按原始 Blob 分级） |
| 上游声明身份 | `COPYING@3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d` |
| 记忆实体 | `external_doc_scikit_learn_scikit_learn_sklearn_linear_model_logistic_py` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `ce8a10988998fa17058bac29c74049a46853f75c5dba27c52ec6e6bd611d310c` |
| 原文字节数 | `112270` |
| 原文行数 | `2890` |

## 本次变化

- 新增行数 `2890`.
- 删除行数 `0`.
- 完整 Diff 字节数 `115239`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Authors: The scikit-learn developers
- SPDX-License-Identifier: BSD-3-Clause
- helper function for LogisticCV

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/scikit-learn/scikit-learn/blob/d7914e80432c3d0ae44911ab67b4aeb0e3c2d391/sklearn/linear_model/_logistic.py).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 3ce43a62b0341b9abeea255adcf1c87e3367851a

@@ -0,0 +1,2890 @@

+"""
+Logistic Regression
+"""
+
+# Authors: The scikit-learn developers
+# SPDX-License-Identifier: BSD-3-Clause
+
+import inspect
+import numbers
+import warnings
+from numbers import Integral, Real
+
+import numpy as np
+from scipy import optimize, sparse
+
+from sklearn._loss.loss import (
+    HalfBinomialLoss,
+    HalfBinomialLossArrayAPI,
+    HalfMultinomialLoss,
+    HalfMultinomialLossArrayAPI,
+)
+from sklearn.base import _fit_context
+from sklearn.callback import CallbackSupportMixin
+from sklearn.linear_model._base import (
+    BaseEstimator,
+    LinearClassifierMixin,
+    SparseCoefMixin,
+)
+from sklearn.linear_model._glm._newton_solver import (
+    NewtonCDGramSolver,
+    NewtonCDSolver,
+    NewtonCholeskySolver,
+)
+from sklearn.linear_model._linear_loss import LinearModelLoss
+from sklearn.linear_model._sag import sag_solver
+from sklearn.metrics import get_scorer, get_scorer_names, make_scorer
+from sklearn.model_selection import check_cv
+from sklearn.preprocessing import LabelEncoder
+from sklearn.svm._base import _fit_liblinear
+from sklearn.utils import (
+    check_array,
+    check_consistent_length,
+    check_random_state,
+    compute_class_weight,
+    metadata_routing,
+)
+from sklearn.utils._array_api import (
+    _is_numpy_namespace,
+    _matching_numpy_dtype,
+    _ravel,
+    _swapaxes,
+    _unravel_index,
+    check_same_namespace,
+    get_namespace,
+    get_namespace_and_device,
+    move_to,
+    size,
+)
+from sklearn.utils._indexing import _array_indexing
+from sklearn.utils._param_validation import Hidden, Interval, StrOptions
+from sklearn.utils.deprecation import deprecated
+from sklearn.utils.extmath import softmax
+from sklearn.utils.fixes import (
+    _get_additional_lbfgs_options_dict,
+    _is_gil_enabled,
+    parse_version,
+    sp_version,
+)
+from sklearn.utils.metadata_routing import (
+    MetadataRouter,
+    MethodMapping,
+    _manual_routing,
+    _raise_for_params,
+    _routing_enabled,
+    process_routing,
+)
+from sklearn.utils.multiclass import check_classification_targets
+from sklearn.utils.optimize import _check_optimize_result, _newton_cg
+from sklearn.utils.parallel import Parallel, delayed
+from sklearn.utils.validation import (
+    _check_method_params,
+    _check_sample_weight,
+    _deprecate_positional_args,
+    _num_features,
+    _num_samples,
+    check_is_fitted,
+    validate_data,
+)
+
+_LOGISTIC_SOLVER_CONVERGENCE_MSG = (
+    "Please also refer to the documentation for alternative solver options:\n"
+    "    https://scikit-learn.org/stable/modules/linear_model.html"
+    "#logistic-regression"
+)
+
+
+def _check_solver(solver, l1_ratio, n_features, n_samples, dual):
+    if solver == "liblinear":
+        warnings.warn(
+            (
+                "The solver 'liblinear' was deprecated in version 1.10 and will "
+                "be removed in 1.12. For 'l1_ratio > 0', the new solvers 'newton-cd' "
+                "and 'newton-cd-gram' are good replacements."
+            ),
+            FutureWarning,
+        )
+    if isinstance(dual, str) and dual == "deprecated":
+        dual = False
+    else:
+        warnings.warn(
+            (
+                "The parameter 'dual' was deprecated in version 1.10 and will "
+                "be removed in 1.12."
+            ),
+            FutureWarning,
+        )
+
+    if solver == "auto":
+        if l1_ratio == 0:
+            solver = "lbfgs"
+        else:
+            if n_samples >= n_features:
+                solver = "newton-cd-gram"
+            else:
+                solver = "newton-cd"
+
+    if (
+        solver
+        not in (
+            "liblinear",
+            "newton-cd",
+            "newton-cd-gram",
+            "saga",
+        )
+        and l1_ratio > 0
+    ):
+        raise ValueError(
+            f"Solver '{solver}' supports only 'l2' penalties with l1_ratio=0, got "
+            f"{l1_ratio=}."
+        )
+    if solver != "liblinear" and dual:
+        raise ValueError(f"Solver {solver} supports only dual=False, got dual={dual}")
+
+    if 0 < l1_ratio < 1 and solver not in (
+        "saga",
+        "newton-cd",
+        "newton-cd-gram",
+    ):
+        raise ValueError(
+            "Only solvers 'newton-cd', 'newton-cd-gram' and 'saga' support elasticnet "
+            f"penalty with 0 < l1_ratio < 1, got solver={solver}."
+        )
+
+    return solver, dual
+
+
+class _LbfgsCallbackBridge:
+    """Forward sklearn callbacks to ``scipy.optimize.minimize`` for L-BFGS.
+
+    ``scipy.optimize.minimize`` calls ``callback(xk)`` at the end of each L-BFGS
+    iteration. We map that onto a pair of sklearn hooks per iteration:
+
+    - end the iteration that just finished (``on_fit_task_end`` on the current
+      subcontext),
+    - start the next iteration's subcontext (``on_fit_task_begin``).
+
+    The first iteration's subcontext is created at construction time using the
+    initial weights ``w0``. After ``scipy.optimize.minimize`` returns, the last
+    subcontext created by ``__call__`` corresponds to an iteration that never ran.
+    ``close`` ends it as an empty task so every ``on_fit_task_begin`` call has a
+    matching ``on_fit_task_end`` call.
+
+    If a callback requests to stop the fit, ``__call__`` raises ``StopIteration``
+    which makes ``scipy.optimize.minimize`` return early, and ``stopped_by_callback``
+    is set to True. In that case ``__call__`` has already ended the last subcontext
+    and ``close`` does nothing.
+    """
+
+    def __init__(
+        self,
+        callback_ctx,
+        estimator,
+        X,
+        y,
+        w0,
+        *,
+        n_classes,
+        is_binary,
+        fit_intercept,
+        coefs_order,
+        xp,
+        device,
+        callback_params,
+    ):
+        self._callback_ctx = callback_ctx
+        self._estimator = estimator
+        self._X = X
+        self._y = y
+        self._callback_params = callback_params
+        self.stopped_by_callback = False
+        self._coef_kwargs = dict(
+            n_classes=n_classes,
+            is_binary=is_binary,
+            fit_intercept=fit_intercept,
+            coefs_order=coefs_order,
+            dtype=X.dtype,
+            xp=xp,
+            device=device,
+        )
+        # Start the first iteration's subcontext, using the initial weights.
+        self._iter_ctx = self._start_iter(w0)
+
+    def _start_iter(self, w):
+        coef, intercept = _compute_coef_intercept(w, **self._coef_kwargs)
+        ctx = self._callback_ctx.subcontext(task_name="lbfgs-iter")
+        ctx.call_on_fit_task_begin(
+            estimator=self._estimator,
+            X=self._X,
+            y=self._y,
+            reconstruction_attributes={"coef_": coef, "intercept_": intercept},
+            metadata=self._callback_params.on_fit_task_begin,
+        )
+        return ctx
+
+    def __call__(self, xk):
+        coef, intercept = _compute_coef_intercept(xk, **self._coef_kwargs)
+        # End hook for the iteration that scipy just finished.
+        if self._iter_ctx.call_on_fit_task_end(
+            estimator=self._estimator,
+            X=self._X,
+            y=self._y,
+            reconstruction_attributes={"coef_": coef, "intercept_": intercept},
+            metadata=self._callback_params.on_fit_task_end,
+        ):
+            self.stopped_by_callback = True
+            # The subcontext has been ended, there is nothing left for close.
+            self._iter_ctx = None
+            raise StopIteration()
+
+        # Begin hook for the next iteration's subcontext.
+        self._iter_ctx = self._start_iter(xk)
+
+    def close(self):
+        """Invoke ``on_fit_task_end`` for the left-over subcontext.
+
+        The last subcontext created by ``__call__`` corresponds to an iteration
+        that ``scipy.optimize.minimize`` did not actually run. It corresponds to
+        an empty task so we don't forward anything to the ``on_fit_task_end``
+        hooks.
+
+        If the fit was stopped by a callback, the last subcontext was already
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
