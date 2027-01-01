# Native regression tests / 原生回归测试

当前测试验证实际原生实现和结构合同，不是科研实验、生产运行、独立外部验收或历史执行复现

从仓库根执行 python -B -m unittest discover -s tests

现行检查源

- [test_active_sop_contracts.py](test_active_sop_contracts.py)
- [test_brain_cleanup_contract.py](test_brain_cleanup_contract.py)
- [test_checkout_eol_guard.py](test_checkout_eol_guard.py)
- [test_harvester.py](test_harvester.py)
- [test_harvester_readability.py](test_harvester_readability.py)
- [test_ledger_write_contract.py](test_ledger_write_contract.py)
- [test_lifecycle_guard.py](test_lifecycle_guard.py)
- [test_nexus_archive_custody.py](test_nexus_archive_custody.py)
- [test_nexus_runtime_contract.py](test_nexus_runtime_contract.py)
- [test_report_hygiene_full_output.py](test_report_hygiene_full_output.py)
- [test_source_notice_custody.py](test_source_notice_custody.py)

各测试文件定义自身用例边界；只有实际实现、合同或已复现回归问题触发测试更新，原始证据与历史存档保持独立
