# scikit-learn/scikit-learn · sklearn/ensemble/_forest.py

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) |
| 来源文件 | [sklearn/ensemble/_forest.py](https://github.com/scikit-learn/scikit-learn/blob/d7914e80432c3d0ae44911ab67b4aeb0e3c2d391/sklearn/ensemble/_forest.py) |
| 来源版本 | `d7914e80432c3d0ae44911ab67b4aeb0e3c2d391` |
| 来源目录 Tree | `404f85cc91da07fe56c672bae7240ba99e5639b5` |
| 来源内容 Blob | `829053dc5fe3bd670e55eada3c62f02426f30fac` |
| 摄取时间 | `2026-12-28T08:55:53.127893+00:00` |
| 归属层 | `machine-learning` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/scikit_learn_scikit_learn/`（按原始 Blob 分级） |
| 上游声明身份 | `COPYING@3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d` |
| 记忆实体 | `external_doc_scikit_learn_scikit_learn_sklearn_ensemble_forest_py` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `37915b70141c422d6674c6594e2764dc371cba9d61412d23339aca1080ff6c95` |
| 原文字节数 | `122661` |
| 原文行数 | `3080` |

## 本次变化

- 新增行数 `3080`.
- 删除行数 `0`.
- 完整 Diff 字节数 `125820`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Authors: The scikit-learn developers
- SPDX-License-Identifier: BSD-3-Clause

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/scikit-learn/scikit-learn/blob/d7914e80432c3d0ae44911ab67b4aeb0e3c2d391/sklearn/ensemble/_forest.py).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 829053dc5fe3bd670e55eada3c62f02426f30fac

@@ -0,0 +1,3080 @@

+"""
+Forest of trees-based ensemble methods.
+
+Those methods include random forests and extremely randomized trees.
+
+The module structure is the following:
+
+- The ``BaseForest`` base class implements a common ``fit`` method for all
+  the estimators in the module. The ``fit`` method of the base ``Forest``
+  class calls the ``fit`` method of each sub-estimator on random samples
+  (with replacement, a.k.a. bootstrap) of the training set.
+
+  The init of the sub-estimator is further delegated to the
+  ``BaseEnsemble`` constructor.
+
+- The ``ForestClassifier`` and ``ForestRegressor`` base classes further
+  implement the prediction logic by computing an average of the predicted
+  outcomes of the sub-estimators.
+
+- The ``RandomForestClassifier`` and ``RandomForestRegressor`` derived
+  classes provide the user with concrete implementations of
+  the forest ensemble method using classical, deterministic
+  ``DecisionTreeClassifier`` and ``DecisionTreeRegressor`` as
+  sub-estimator implementations.
+
+- The ``ExtraTreesClassifier`` and ``ExtraTreesRegressor`` derived
+  classes provide the user with concrete implementations of the
+  forest ensemble method using the extremely randomized trees
+  ``ExtraTreeClassifier`` and ``ExtraTreeRegressor`` as
+  sub-estimator implementations.
+
+Single and multi-output problems are both handled.
+"""
+
+# Authors: The scikit-learn developers
+# SPDX-License-Identifier: BSD-3-Clause
+
+import threading
+from abc import ABCMeta, abstractmethod
+from numbers import Integral
+from warnings import warn
+
+import numpy as np
+from scipy.sparse import hstack as sparse_hstack
+from scipy.sparse import issparse
+
+from sklearn.base import (
+    ClassifierMixin,
+    MultiOutputMixin,
+    RegressorMixin,
+    TransformerMixin,
+    _fit_context,
+    is_classifier,
+)
+from sklearn.ensemble._base import BaseEnsemble, _partition_estimators
+from sklearn.ensemble._bootstrap import _get_n_samples_bootstrap
+from sklearn.exceptions import DataConversionWarning
+from sklearn.metrics import accuracy_score, r2_score
+from sklearn.preprocessing import OneHotEncoder
+from sklearn.tree import (
+    BaseDecisionTree,
+    DecisionTreeClassifier,
+    DecisionTreeRegressor,
+    ExtraTreeClassifier,
+    ExtraTreeRegressor,
+)
+from sklearn.tree._preprocessing import _TreeInputValidationMixin
+from sklearn.utils import (
+    check_random_state,
+    compute_class_weight,
+    compute_sample_weight,
+)
+from sklearn.utils._param_validation import Interval, RealNotInt, StrOptions
+from sklearn.utils._tags import get_tags
+from sklearn.utils.multiclass import type_of_target
+from sklearn.utils.parallel import Parallel, delayed
+from sklearn.utils.validation import (
+    _check_feature_names_in,
+    _num_samples,
+    check_is_fitted,
+)
+
+__all__ = [
+    "ExtraTreesClassifier",
+    "ExtraTreesRegressor",
+    "RandomForestClassifier",
+    "RandomForestRegressor",
+    "RandomTreesEmbedding",
+]
+
+MAX_INT = np.iinfo(np.int32).max
+
+
+def _generate_sample_indices(
+    random_state, n_samples, n_samples_bootstrap, sample_weight
+):
+    """
+    Private function used to _parallel_build_trees function."""
+
+    random_instance = check_random_state(random_state)
+    if sample_weight is None:
+        sample_indices = random_instance.randint(0, n_samples, n_samples_bootstrap)
+    else:
+        normalized_sample_weight = sample_weight / np.sum(sample_weight)
+        sample_indices = random_instance.choice(
+            n_samples,
+            n_samples_bootstrap,
+            replace=True,
+            p=normalized_sample_weight,
+        )
+    sample_indices = sample_indices.astype(np.int32)
+    return sample_indices
+
+
+def _generate_unsampled_indices(
+    random_state, n_samples, n_samples_bootstrap, sample_weight
+):
+    """
+    Private function used to forest._set_oob_score function."""
+    sample_indices = _generate_sample_indices(
+        random_state, n_samples, n_samples_bootstrap, sample_weight
+    )
+    sample_counts = np.bincount(sample_indices, minlength=n_samples)
+    unsampled_mask = sample_counts == 0
+    indices_range = np.arange(n_samples)
+    unsampled_indices = indices_range[unsampled_mask]
+
+    return unsampled_indices
+
+
+def _parallel_build_trees(
+    tree,
+    bootstrap,
+    X,
+    y,
+    sample_weight,
+    fit_kwargs,
+    tree_idx,
+    n_trees,
+    verbose=0,
+    class_weight=None,
+    n_samples_bootstrap=None,
+):
+    """
+    Private function used to fit a single tree in parallel."""
+    if verbose > 1:
+        print("building tree %d of %d" % (tree_idx + 1, n_trees))
+
+    if bootstrap:
+        n_samples = X.shape[0]
+        indices = _generate_sample_indices(
+            tree.random_state, n_samples, n_samples_bootstrap, sample_weight
+        )
+        # Simulate row-wise sampling by passing counts as sample_weight in trees.
+        sample_weight_tree = np.bincount(indices, minlength=n_samples)
+        if class_weight == "balanced_subsample":
+            expanded_class_weight = compute_sample_weight(
+                "balanced", y, indices=indices
+            )
+            sample_weight_tree = sample_weight_tree * expanded_class_weight
+
+        tree._fit_validated(X, y, sample_weight_tree, **fit_kwargs)
+    else:
+        tree._fit_validated(X, y, sample_weight, **fit_kwargs)
+
+    return tree
+
+
+class BaseForest(
+    _TreeInputValidationMixin, MultiOutputMixin, BaseEnsemble, metaclass=ABCMeta
+):
+    """
+    Base class for forests of trees.
+
+    Warning: This class should not be used directly. Use derived classes
+    instead.
+    """
+
+    _parameter_constraints: dict = {
+        "n_estimators": [Interval(Integral, 1, None, closed="left")],
+        "bootstrap": ["boolean"],
+        "oob_score": ["boolean", callable],
+        "n_jobs": [Integral, None],
+        "random_state": ["random_state"],
+        "verbose": ["verbose"],
+        "warm_start": ["boolean"],
+        "max_samples": [
+            None,
+            Interval(RealNotInt, 0.0, None, closed="neither"),
+            Interval(Integral, 1, None, closed="left"),
+        ],
+    }
+
+    @abstractmethod
+    def __init__(
+        self,
+        estimator,
+        n_estimators=100,
+        *,
+        estimator_params=tuple(),
+        bootstrap=False,
+        oob_score=False,
+        n_jobs=None,
+        random_state=None,
+        verbose=0,
+        warm_start=False,
+        class_weight=None,
+        max_samples=None,
+    ):
+        super().__init__(
+            estimator=estimator,
+            n_estimators=n_estimators,
+            estimator_params=estimator_params,
+        )
+
+        self.bootstrap = bootstrap
+        self.oob_score = oob_score
+        self.n_jobs = n_jobs
+        self.random_state = random_state
+        self.verbose = verbose
+        self.warm_start = warm_start
+        self.class_weight = class_weight
+        self.max_samples = max_samples
+
+    def apply(self, X):
+        """
+        Apply trees in the forest to X, return leaf indices.
+
+        Parameters
+        ----------
+        X : {array-like, sparse matrix} of shape (n_samples, n_features)
+            The input samples. Internally, its dtype will be converted to
+            ``dtype=np.float32``. If a sparse matrix is provided, it will be
+            converted into a sparse ``csr_matrix``.
+
+        Returns
+        -------
+        X_leaves : ndarray of shape (n_samples, n_estimators)
+            For each datapoint x in X and for each tree in the forest,
+            return the index of the leaf x ends up in.
+        """
+        X = self._validate_X_predict(X)
+        results = Parallel(
+            n_jobs=self.n_jobs,
+            verbose=self.verbose,
+            prefer="threads",
+        )(delayed(tree.apply)(X, check_input=False) for tree in self.estimators_)
+
+        return np.array(results).T
+
+    def decision_path(self, X):
+        """
+        Return the decision path in the forest.
+
+        Parameters
+        ----------
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
