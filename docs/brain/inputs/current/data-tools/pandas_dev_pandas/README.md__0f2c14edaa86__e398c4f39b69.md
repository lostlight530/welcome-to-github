# pandas-dev/pandas · README.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [pandas-dev/pandas](https://github.com/pandas-dev/pandas) |
| 来源文件 | [README.md](https://github.com/pandas-dev/pandas/blob/e398c4f39b69f77267604d3497d8a5d25175c459/README.md) |
| 来源版本 | `e398c4f39b69f77267604d3497d8a5d25175c459` |
| 来源目录 Tree | `c42646a2fc217bfa11f795e270c28f39e9d1a13d` |
| 来源内容 Blob | `0f2c14edaa86bb19e34c79cb21878914277f0224` |
| 摄取时间 | `2026-12-28T08:56:01.088967+00:00` |
| 归属层 | `data-tools` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/pandas_dev_pandas/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@bd1cc2a30c626d0bbe43ab6ec1c4744c2e2df831` |
| 记忆实体 | `external_doc_pandas_dev_pandas_readme_md` |

## 本次变化

- 新增行数 `43`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- pandas: A Powerful Python Data Analysis Toolkit
- conda
- or PyPI
- Links

<details>
<summary>展开完整外部原文</summary>

<picture align="center">
  <source media="(prefers-color-scheme: dark)" srcset="https://pandas.pydata.org/static/img/pandas_white.svg">
  <img alt="Pandas Logo" src="https://pandas.pydata.org/static/img/pandas.svg">
</picture>

-----------------

# pandas: A Powerful Python Data Analysis Toolkit

| | |
| --- | --- |
| Testing | [![CI - Test](https://github.com/pandas-dev/pandas/actions/workflows/unit-tests.yml/badge.svg)](https://github.com/pandas-dev/pandas/actions/workflows/unit-tests.yml) [![Coverage](https://codecov.io/github/pandas-dev/pandas/coverage.svg?branch=main)](https://codecov.io/gh/pandas-dev/pandas) |
| Package | [![PyPI Latest Release](https://img.shields.io/pypi/v/pandas.svg)](https://pypi.org/project/pandas/) [![PyPI Downloads](https://img.shields.io/pypi/dm/pandas.svg?label=PyPI%20downloads)](https://pypi.org/project/pandas/) [![Conda Latest Release](https://anaconda.org/conda-forge/pandas/badges/version.svg)](https://anaconda.org/conda-forge/pandas) [![Conda Downloads](https://img.shields.io/conda/dn/conda-forge/pandas.svg?label=Conda%20downloads)](https://anaconda.org/conda-forge/pandas) |
| Meta | [![Powered by NumFOCUS](https://img.shields.io/badge/powered%20by-NumFOCUS-orange.svg?style=flat&colorA=E1523D&colorB=007D8A)](https://numfocus.org) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.3509134.svg)](https://doi.org/10.5281/zenodo.3509134) [![License - BSD 3-Clause](https://img.shields.io/pypi/l/pandas.svg)](https://github.com/pandas-dev/pandas/blob/main/LICENSE) [![Slack](https://img.shields.io/badge/join_Slack-information-brightgreen.svg?logo=slack)](https://pandas.pydata.org/docs/dev/development/community.html?highlight=slack#community-slack) [![LFX Health Score](https://insights.linuxfoundation.org/api/badge/health-score?project=pandas-dev-pandas)](https://insights.linuxfoundation.org/project/pandas-dev-pandas) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/pandas-dev/pandas/badge)](https://scorecard.dev/viewer/?uri=github.com/pandas-dev/pandas) |


**pandas** is an open-source Python library for working with structured data,
such as tables and time series. See the
[package overview](https://pandas.pydata.org/docs/getting_started/overview.html)
for its main features.

```sh
# conda
conda install -c conda-forge pandas
```

```sh
# or PyPI
pip install pandas
```

See the [installation guide](https://pandas.pydata.org/docs/getting_started/install.html)
for other options.

## Links

- [Documentation](https://pandas.pydata.org/docs/)
- [Release notes](https://pandas.pydata.org/docs/whatsnew/index.html)
- [Usage questions (Stack Overflow)](https://stackoverflow.com/questions/tagged/pandas)
- [Community and communication channels](https://pandas.pydata.org/docs/dev/development/community.html)
- [Contributing guide](https://pandas.pydata.org/docs/dev/development/contributing.html)
- [Code of conduct](https://github.com/pandas-dev/.github/blob/master/CODE_OF_CONDUCT.md)
- [License (BSD 3)](https://github.com/pandas-dev/pandas/blob/main/LICENSE)

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 0f2c14edaa86bb19e34c79cb21878914277f0224

@@ -0,0 +1,43 @@

+<picture align="center">
+  <source media="(prefers-color-scheme: dark)" srcset="https://pandas.pydata.org/static/img/pandas_white.svg">
+  <img alt="Pandas Logo" src="https://pandas.pydata.org/static/img/pandas.svg">
+</picture>
+
+-----------------
+
+# pandas: A Powerful Python Data Analysis Toolkit
+
+| | |
+| --- | --- |
+| Testing | [![CI - Test](https://github.com/pandas-dev/pandas/actions/workflows/unit-tests.yml/badge.svg)](https://github.com/pandas-dev/pandas/actions/workflows/unit-tests.yml) [![Coverage](https://codecov.io/github/pandas-dev/pandas/coverage.svg?branch=main)](https://codecov.io/gh/pandas-dev/pandas) |
+| Package | [![PyPI Latest Release](https://img.shields.io/pypi/v/pandas.svg)](https://pypi.org/project/pandas/) [![PyPI Downloads](https://img.shields.io/pypi/dm/pandas.svg?label=PyPI%20downloads)](https://pypi.org/project/pandas/) [![Conda Latest Release](https://anaconda.org/conda-forge/pandas/badges/version.svg)](https://anaconda.org/conda-forge/pandas) [![Conda Downloads](https://img.shields.io/conda/dn/conda-forge/pandas.svg?label=Conda%20downloads)](https://anaconda.org/conda-forge/pandas) |
+| Meta | [![Powered by NumFOCUS](https://img.shields.io/badge/powered%20by-NumFOCUS-orange.svg?style=flat&colorA=E1523D&colorB=007D8A)](https://numfocus.org) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.3509134.svg)](https://doi.org/10.5281/zenodo.3509134) [![License - BSD 3-Clause](https://img.shields.io/pypi/l/pandas.svg)](https://github.com/pandas-dev/pandas/blob/main/LICENSE) [![Slack](https://img.shields.io/badge/join_Slack-information-brightgreen.svg?logo=slack)](https://pandas.pydata.org/docs/dev/development/community.html?highlight=slack#community-slack) [![LFX Health Score](https://insights.linuxfoundation.org/api/badge/health-score?project=pandas-dev-pandas)](https://insights.linuxfoundation.org/project/pandas-dev-pandas) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/pandas-dev/pandas/badge)](https://scorecard.dev/viewer/?uri=github.com/pandas-dev/pandas) |
+
+
+**pandas** is an open-source Python library for working with structured data,
+such as tables and time series. See the
+[package overview](https://pandas.pydata.org/docs/getting_started/overview.html)
+for its main features.
+
+```sh
+# conda
+conda install -c conda-forge pandas
+```
+
+```sh
+# or PyPI
+pip install pandas
+```
+
+See the [installation guide](https://pandas.pydata.org/docs/getting_started/install.html)
+for other options.
+
+## Links
+
+- [Documentation](https://pandas.pydata.org/docs/)
+- [Release notes](https://pandas.pydata.org/docs/whatsnew/index.html)
+- [Usage questions (Stack Overflow)](https://stackoverflow.com/questions/tagged/pandas)
+- [Community and communication channels](https://pandas.pydata.org/docs/dev/development/community.html)
+- [Contributing guide](https://pandas.pydata.org/docs/dev/development/contributing.html)
+- [Code of conduct](https://github.com/pandas-dev/.github/blob/master/CODE_OF_CONDUCT.md)
+- [License (BSD 3)](https://github.com/pandas-dev/pandas/blob/main/LICENSE)
```

</details>
