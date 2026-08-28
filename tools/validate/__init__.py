"""
Accuracy validation harness.

Three validation suites, each producing a PASS/FAIL table + markdown report:

- ``tools.validate.bandwidth`` — collective-comm bandwidth vs measured NCCL/HCCL
  bus_bw. Queries ``PerfDatabase.query_nccl`` in EMPIRICAL mode and compares to
  measured numbers extracted from ``data/*测试报告*.md``.
- ``tools.validate.e2e`` — PD-disaggregated decode TPOT/TPS vs measured data
  (SemiAnalysis InferenceX style, 4-system × model × concurrency × EP sweep).
- ``tools.validate.scaleup`` — NVL72-specific (GB200/GB300/Vera Rubin) decode
  accuracy vs L20A measurements + regression check on Part 2 wide-EP cases.

PASS judgement: ``0.5 <= sim / measured <= 2.0``. Full writeup:
:doc:`skills/validate-sim-accuracy/SKILL.md`.
"""
