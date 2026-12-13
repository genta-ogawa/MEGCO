# MEGCO

**Multi-Era Generative Cost Optimization — Generate once. Adapt across eras.**

![MEGCO cover image](./MEGCO-20261213.png)

![Version](https://img.shields.io/badge/version-0.1.0--draft-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/research-P0--reported--pass-blue)

[日本語](#プロジェクト概要) | [English](#project-overview) | [Theory](./THEORY.md) | [Simulator](./SIMULATOR.html) | [Test Report](./TEST_REPORT.md) | [License](./LICENSE)

> Research prototype / 研究プロトタイプ — v0.1.0 draft. Cost savings are hypothetical, not experimentally validated.

## プロジェクト概要

MEGCO（Multi-Era Generative Cost Optimization、通称「めぐ子」）は、異なる技術世代・プラットフォーム・アーキテクチャ向けの生成AI開発における累積推論費用の最適化を研究するプロジェクトです。

対象ごとに独立した生成を繰り返す代わりに、共通仕様・中間表現（IR）・コード・アセットを再利用し、対象固有の差分を生成します。決定論的に処理できる変換や検証はコンパイラやローカルツールに委ねます。特定のAIモデルやサービスへの依存を前提としません。

### 研究方針

- 共通生成と対象固有の生成を分離し、固定費・変動費を数理モデル化する。
- キャッシュ、差分生成、決定論的変換によって不要な推論を削減する。
- 独立生成、通常の再利用方式、MEGCO方式を同等品質の条件で比較する。
- 推論費用だけでなく総開発費用、品質、成功率、再現性、生成時間も評価する。

### 想定する応用領域

- PS1・PS2世代相当など、異なる描画制約に対応するゲーム開発
- Windows・macOSおよび異なるCPUアーキテクチャ向けのソフトウェア開発
- 既存C/C++ソフトウェアの移植・近代化
- GIS、CAD、デジタルツインの複数仕様への展開

ゲーム機世代相当の表現は実機互換性を保証しません。既存資産の移植・再配布には別途権利確認が必要です。

### 基本費用モデル

成果物数を n、対象数を m、初期固定費を F、成果物ごとの共通生成費を A、対象別差分費を B、独立生成単価を D とします。

$$C_{\mathrm{ind}}=nmD$$

$$C_{\mathrm{shared}}=F+n(A+mB)$$

$$k(n,m)=\frac{C_{\mathrm{shared}}}{C_{\mathrm{ind}}}=\frac{F}{nmD}+\frac{A}{mD}+\frac{B}{D}$$

削減率は 1 − k。一定係数の仮定では、n と m がともに増大すると費用比は B/D に収束します。固定 m での収束値は (A+mB)/(mD) です。詳細は [THEORY.md](./THEORY.md)、保守費等による拡張と成立条件は [LIMITATIONS.md](./LIMITATIONS.md) を参照してください。

### 仮想ケース：PS1・PS2世代相当

| 成果物数 | 独立生成 USD | MEGCO方式 USD | 削減率 |
|---:|---:|---:|---:|
| 1 | 4,550 | 3,590 | 21.10% |
| 2 | 9,100 | 5,390 | 40.77% |
| 5 | 22,750 | 10,790 | 52.57% |
| 10 | 45,500 | 19,790 | 56.51% |

仮定：F=1790、A=1000、B=400、D=2275、m=2。AとBの内訳は説明用であり、個別に同定された値ではありません。固定mでの漸近削減率は約60.44%です。これらは実測値、API見積保証、商用品質の保証ではありません。

### ファイル構成

| ファイル | 内容 |
|---|---|
| [THEORY.md](./THEORY.md) | 数理モデル、収束、損益分岐、不均一費用 |
| [COST_MODEL.py](./COST_MODEL.py) | Python実装、JSON/CSV出力、セルフテスト |
| [SIMULATOR.html](./SIMULATOR.html) | 日英対応のブラウザ用シミュレーター |
| [METHODOLOGY.md](./METHODOLOGY.md) | 比較実験、品質評価、ログ、統計分析 |
| [LIMITATIONS.md](./LIMITATIONS.md) | 適用条件、非線形費用、技術的・研究上の限界 |
| [TEST_REPORT.md](./TEST_REPORT.md) | Phase 0 verification / 検証報告書 |
| [LICENSE](./LICENSE) | MIT License — 金烏堂 |

### 利用方法

Python 3.10以上（外部依存なし）で、リポジトリのルートから実行します。

~~~bash
python COST_MODEL.py
python COST_MODEL.py --n 100 --m 2 --series --format csv > results.csv
python COST_MODEL.py --self-test
~~~

HTML版は [SIMULATOR.html](./SIMULATOR.html) をダウンロードしてブラウザで開きます。外部API不要で係数変更、グラフ表示、CSV出力が可能な設計です。GitHubのソース表示ページでは直接実行されません。

### 研究状況とロードマップ

- [x] 基礎理論・仮想費用モデル
- [x] Python・HTMLの初期実装
- [x] 実験計画・適用条件・ライセンス
- [x] P0: 実装検証（報告範囲で合格、独立再現は今後の課題）
- [ ] P1: 小規模オリジナル3Dシーンの比較実験
- [ ] P2: 複数ゲームでの再利用・累積費用評価
- [ ] P3: C/C++クロスプラットフォーム開発の検証
- [ ] 先行研究調査、実測係数の推定、結果公開

### Phase 0 検証結果（2026-12-13）

| 試験 | 結果 | 証跡 |
|---|---|---|
| Pythonユニットテスト | 4/4 合格 | 過去の実行報告 |
| 修正関数の回帰試験 | 7/7 合格 | 実行ツール結果 |
| JavaScript回帰試験 | 126/126 合格 | 実行ツール結果（模擬DOM） |
| 修正後Python/Chromium照合 | 119/119 一致、範囲超過1件 | 過去の実行報告 |

小数演算と巨大整数の損益分岐点の不具合をBigIntによる厳密演算で修正しました（コミット `4b3bc9e`）。詳細・再現方法・未検証事項は [TEST_REPORT.md](./TEST_REPORT.md) を参照してください。生ログと試験コードの保存、独立再現は今後の課題です。

現在は研究プロトタイプ段階です。P0は数理モデルの実装検証であり、実際のAI推論費用削減の実証実験は未実施です。生成AIを実行・制御するエンジンは未実装です。既知の固定費償却や再利用の概念を応用する研究であり、新規性は今後調査します。

### ライセンス・研究への参加

Copyright (c) 2026 金烏堂

[MIT License](./LICENSE) に基づき、研究・個人・商用利用、改変、再配布が可能です。著作権表示と許諾表示を保持してください。第三者の資産にはそれぞれの権利条件が適用されます。

公開後は、再現可能な実験結果、反例、数理モデルへの改善提案、実装へのフィードバックを歓迎します。引用する場合はリポジトリURLと参照したコミットを記録することを推奨します。

---

## Project Overview

MEGCO (Multi-Era Generative Cost Optimization, nicknamed “Meguko”) is a research project investigating cumulative AI inference cost optimization across technology generations, platforms and architectures.

Instead of independently generating each target, MEGCO proposes reusing shared specifications, intermediate representations (IR), code and assets, while generating target-specific differences. Deterministic transformations and validation are delegated to compilers and local tools where possible. The approach is intended to be model- and provider-independent.

### Research Objectives

- Separate shared and target-specific generation and model fixed and variable costs.
- Reduce unnecessary inference through caching, incremental generation and deterministic transformations.
- Compare independent generation, conventional reuse and MEGCO under equivalent quality criteria.
- Evaluate inference and total development costs, quality, success rates, reproducibility and elapsed time.

### Potential Applications

- Games targeting PS1/PS2-era-inspired or other graphics constraints.
- Windows/macOS and multi-architecture software development.
- Porting and modernization of existing C/C++ software.
- Multi-target GIS, CAD and digital twins.

Era-inspired graphics do not guarantee actual hardware compatibility. Porting or redistribution of existing assets requires appropriate rights.

### Basic Cost Model

Let n be the deliverable count, m the target count, F the initial fixed cost, A the shared cost per deliverable, B the target-specific cost and D the independent unit cost.

$$C_{\mathrm{ind}}=nmD,\qquad C_{\mathrm{shared}}=F+n(A+mB)$$

$$k(n,m)=\frac{F}{nmD}+\frac{A}{mD}+\frac{B}{D}$$

Savings equal 1 − k. Under constant coefficients, the joint limit as n and m tend to infinity is B/D; the fixed-m limit is (A+mB)/(mD). See [THEORY.md](./THEORY.md) and [LIMITATIONS.md](./LIMITATIONS.md).

### Illustrative PS1/PS2-era Scenario

| Deliverables | Independent USD | MEGCO USD | Savings |
|---:|---:|---:|---:|
| 1 | 4,550 | 3,590 | 21.10% |
| 2 | 9,100 | 5,390 | 40.77% |
| 5 | 22,750 | 10,790 | 52.57% |
| 10 | 45,500 | 19,790 | 56.51% |

Assumptions: F=1790, A=1000, B=400, D=2275, m=2. The A/B split is illustrative, not separately identified. Fixed-m asymptotic savings are approximately 60.44%. These are hypothetical values, not measurements, guaranteed API estimates or commercial-quality guarantees.

### Repository Guide

| File | Purpose |
|---|---|
| [THEORY.md](./THEORY.md) | Mathematical model, convergence, break-even and heterogeneous costs |
| [COST_MODEL.py](./COST_MODEL.py) | Python model, JSON/CSV output and self-tests |
| [SIMULATOR.html](./SIMULATOR.html) | Bilingual standalone browser simulator |
| [METHODOLOGY.md](./METHODOLOGY.md) | Experimental design, quality gates, logging and analysis |
| [LIMITATIONS.md](./LIMITATIONS.md) | Assumptions, nonlinear costs and limitations |
| [TEST_REPORT.md](./TEST_REPORT.md) | Phase 0 verification / 検証報告書 |
| [LICENSE](./LICENSE) | MIT License — 金烏堂 |

### Quick Start

Run from the repository root with Python 3.10+ (standard library only).

~~~bash
python COST_MODEL.py
python COST_MODEL.py --n 100 --m 2 --series --format csv > results.csv
python COST_MODEL.py --self-test
~~~

Download [SIMULATOR.html](./SIMULATOR.html) and open it locally in a browser. It is designed for parameter editing, charting and CSV export without external APIs. GitHub's source view does not execute the simulator.

### Research Status and Roadmap

- [x] Basic theory and illustrative cost model
- [x] Initial Python and HTML implementations
- [x] Experimental protocol, limitations and license
- [x] P0: Implementation verification (reported scope passed; independent reproduction pending)
- [ ] P1: Small original 3D scene comparison
- [ ] P2: Multi-game reuse and cumulative cost evaluation
- [ ] P3: C/C++ cross-platform validation
- [ ] Prior-art review, empirical coefficient estimation and publication

### Phase 0 Verification Results (2026-12-13)

| Test | Result | Evidence |
|---|---|---|
| Python unit tests | 4/4 pass | Historical execution report |
| Fixed-function regression | 7/7 pass | Execution tool result |
| JavaScript regression | 126/126 pass | Execution tool result (simulated DOM) |
| Post-fix Python/Chromium comparison | 119/119 match; one range rejection | Historical execution report |

Two break-even precision defects were fixed using exact BigInt arithmetic (commit `4b3bc9e`). See [TEST_REPORT.md](./TEST_REPORT.md) for details, reproduction instructions and outstanding limitations. Archiving raw logs and executable test scripts and independent reproduction remain future work.

MEGCO is a research prototype. P0 verifies the mathematical implementation, not empirical AI inference savings. Empirical experiments have not been performed. AI generation and orchestration engines are not implemented. Fixed-cost amortization and reuse are established concepts; research novelty remains to be investigated.

### License and Participation

Copyright (c) 2026 金烏堂

The [MIT License](./LICENSE) permits research, personal and commercial use, modification and redistribution, subject to retaining copyright and permission notices. Third-party assets remain subject to their respective rights.

After public release, reproducible experiments, counterexamples, mathematical improvements and implementation feedback are welcome. When citing this work, consider recording the repository URL and referenced commit.
