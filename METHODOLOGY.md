# MEGCO — Experimental Methodology / 実証実験方法

Version: v0.1.0 — Research Preview | 2026-12-13

[日本語](#日本語) | [English](#english)

## 日本語

### 1. 目的と仮説

共通基盤の再利用と対象別差分生成によって、同等品質の複数対象向け成果物を生成する際の累積AI推論費用を削減できるか検証する。初期構築費、追加成果物の限界費用、対象数の影響を測定し、[THEORY.md](./THEORY.md) のモデルと比較する。削減効果は未実証である。

### 2. 比較群

| 群 | 方法 |
|---|---|
| I | 成果物・対象ごとに独立生成。共通成果物の明示的再利用なし |
| R | 通常の再利用を許容する基準方式。共通コード、標準的なキャッシュ、既存ツールを利用可能 |
| M | MEGCO方式。共通仕様・中間表現・対象別変換・差分生成を明示的に設計 |

全群で同じ要求仕様、モデル、価格体系、ツール利用条件、品質基準、試行予算を設定する。提供者側キャッシュの状態は記録し、可能な限り揃える。R群との比較を主要な実用評価とし、I群は理論比較に用いる。

### 3. 段階的な実験

| 段階 | 対象 | 評価 |
|---|---|---|
| P0 | PythonモデルとHTMLシミュレーター | 数式、境界値、出力の一致 |
| P1 | 小規模なオリジナル3Dシーン | PS1・PS2世代相当の2仕様 |
| P2 | 複数の独立した小規模ゲーム | 共通基盤の再利用と追加費用 |
| P3 | 小規模C/C++アプリケーション | Windows/macOS、利用可能なCPUアーキテクチャ |

P1では同一のシーン仕様、操作、衝突判定、カメラ、アセット要件を固定し、解像度、ポリゴン予算、テクスチャ、描画方式等の対象別制約を事前に定義する。実機互換性を主張する場合は別途実機または適切なエミュレーターで検証する。既存商用ゲームの複製は行わない。

P3では対象OS、SDK、コンパイラ、ABI、テスト要件を固定し、実行環境ごとに検証する。署名・配布費用は必要に応じ別途記録する。

### 4. 実験計画

初期案として n = 1, 2, 5, 10、m = 1, 2（追加対象が実装できた場合は3以上）を評価する。各比較群・条件について独立した実験系列を最低5回実施することを目標とし、予備実験の分散と予算に基づき本試験の反復数を事前決定する。

同一系列では成果物追加時の再利用を許容するが、系列間の生成物は隔離する。各系列の累積観測値は独立標本として扱わない。成果物順序と群の実行順序は可能な限りランダム化または均衡化し、同じ課題セットを各群に割り当てる。モデル更新等で条件が変わった場合は別ブロックとして扱う。

### 5. 品質ゲートと停止条件

事前に受入テスト、描画制約、機能要件、性能基準を固定する。全群で同じ合格条件と最大費用・時間・再試行数を使用する。失敗した試行も除外せず、費用と失敗理由を記録する。

品質評価は自動テストを優先し、主観評価が必要な場合は方式を伏せた評価を可能な範囲で行う。合格率、全試行費用、合格成果物あたりの費用を併記する。合格数がゼロの場合、合格成果物あたりの費用は未定義とする。品質差がある場合は単純な費用削減を成功とみなさない。

### 6. 費用とログ

推論費用は実際の課金区分ごとの使用量と単価の積の合計とし、キャッシュ、再試行、失敗、補助エージェントの費用を含める。定額プランで正確な金額が得られない場合は使用量と推定費用を分離し、推定方法を明記する。総費用にはローカル計算、CI、保守、人手工数を別項目として加える。並列実行による時間短縮は費用削減と区別する。

推奨ログ項目（CSV/JSON）：

```text
run_id, group, block_id, replicate, task_id, target_id,
model_id, model_version, prompt_hash, artifact_commit,
phase, input_tokens, cached_input_tokens, output_tokens,
inference_cost_usd, cost_source, local_compute_cost_usd,
ci_cost_usd, human_minutes, elapsed_seconds, retry_count,
quality_pass, failure_reason, pricing_date
```

課金区分は重複計上しない。固定費F、成果物共通費A、対象別費B、独立生成費Dを工程別ログから集計する。共通基盤の維持・更新費も記録し、必要なら拡張モデルを使用する。秘密情報や個人情報は公開ログから除去する。

### 7. 分析

主要評価は同等の品質条件におけるR群とM群の累積推論費用比および差額とする。I群との比、総費用、合格率、経過時間も報告する。系列単位の対応比較を優先し、平均・中央値・ばらつき・可能な場合は95%信頼区間を示す。信頼区間の計算は独立系列単位で行い、小標本では不確実性を明示する。

固定係数モデルは工程別測定または複数のn,m条件から推定する。m固定の合計費用だけではAとBを分離できない。推定用と検証用の課題を分け、予測誤差と残差を報告する。モデルに合わない結果、費用増加、品質低下も公開する。仮想PS1/PS2費用は実測値として使用しない。

### 8. 再現性と公開

実験前に仕様、プロンプト、評価基準、停止条件、分析計画をコミットする。モデル識別子、価格取得日、乱数シード（利用可能な場合）、OS、ツール・依存関係の版、ハードウェア、成果物のコミットを記録する。AI出力の完全一致は保証しない。

予定ディレクトリ（未作成）：

```text
experiments/
  protocols/
  specifications/
  prompts/
  logs/
  results/
  artifacts/
```

公開時には権利を確認した成果物と匿名化したログ、集計手順を提供する。

### 9. 実施状況

本書は実験計画案であり、実験結果ではない。反復数・対象仕様・予算は予備実験後に確定する。P0の報告結果は [TEST_REPORT.md](./TEST_REPORT.md) を参照する。独立再現と試験証跡の保存は今後の課題とし、次にP1の仕様と評価基準を確定する。

---

## English

### 1. Objective and hypothesis

Test whether shared infrastructure and target-specific incremental generation reduce cumulative AI inference costs for multi-target deliverables of equivalent quality. Measure setup costs, marginal costs, and target-count effects against [THEORY.md](./THEORY.md). Savings remain unvalidated.

### 2. Comparison groups

| Group | Method |
|---|---|
| I | Independent generation per deliverable and target, without explicit reuse of shared deliverables |
| R | Conventional reuse-enabled baseline, allowing shared code, standard caching and existing tools |
| M | MEGCO with explicitly designed shared specifications, intermediate representations, target transformations and incremental generation |

Use equivalent requirements, models, pricing, tool access, quality criteria and trial budgets. Record provider-side cache state and match it where feasible. R is the primary practical baseline; I is the theoretical comparator.

### 3. Experimental stages

| Stage | Scope | Evaluation |
|---|---|---|
| P0 | Python model and HTML simulator | Formula, boundary and output consistency |
| P1 | Small original 3D scene | Two PS1/PS2-era-inspired specifications |
| P2 | Multiple independent small games | Infrastructure reuse and marginal costs |
| P3 | Small C/C++ application | Windows/macOS and available CPU architectures |

For P1, fix scene specifications, controls, collisions, camera and asset requirements; predefine target resolution, polygon budgets, textures and rendering constraints. Actual hardware compatibility requires separate hardware or suitable emulator validation. Do not reproduce commercial games.

For P3, fix OS targets, SDKs, compilers, ABI and test requirements; validate on each target environment. Record signing and distribution costs separately where relevant.

### 4. Experimental design

Initially evaluate n = 1, 2, 5, 10 and m = 1, 2 (3 or more when additional targets are implemented). Aim for at least five independent experimental series per group and condition; determine the final replication count before the main experiment using pilot variance and budget.

Allow reuse within a series but isolate generated artifacts between series. Cumulative observations within one series are not independent samples. Randomize or balance task and group execution order where feasible and assign the same task set to each group. Treat model updates or changed conditions as separate blocks.

### 5. Quality gates and stopping rules

Predefine acceptance tests, rendering constraints, functional and performance requirements. Apply equal pass criteria and maximum cost, time and retry budgets. Retain failed trials and record their costs and failure reasons.

Prefer automated tests and blind subjective assessments to the method where feasible. Report pass rates, all-attempt costs and costs per accepted deliverable. The latter is undefined when no deliverable passes. Cost reduction alone is not success when quality differs.

### 6. Costs and logs

Inference cost is the sum of actual billed usage multiplied by applicable rates, including cache charges, retries, failures and auxiliary agents. When subscription pricing prevents exact attribution, report usage separately from estimated costs and document estimation methods. Track local compute, CI, maintenance and human labor separately for total-cost analysis. Distinguish parallel speedups from cost reductions.

Recommended CSV/JSON fields are listed in the Japanese section above. Avoid double-counting billing categories. Aggregate F, A, B and D from phase-level logs. Record infrastructure maintenance and updates, extending the model where needed. Remove secrets and personal data from published logs.

### 7. Analysis

Primary outcomes are cumulative inference cost ratios and differences between R and M under equivalent quality criteria. Also report comparisons with I, total cost, pass rates and elapsed time. Prefer paired series-level comparisons and report means, medians, dispersion and 95% confidence intervals where appropriate. Compute intervals at the independent-series level and acknowledge small-sample uncertainty.

Estimate constant coefficients using phase-level measurements or multiple n,m conditions. Fixed-m aggregate costs alone cannot identify A and B separately. Separate calibration and validation tasks and report prediction errors and residuals. Publish deviations, cost increases and quality failures as well as favorable results. Do not treat hypothetical PS1/PS2 costs as measurements.

### 8. Reproducibility and publication

Commit specifications, prompts, evaluation criteria, stopping rules and analysis plans before experiments. Record model identifiers, pricing dates, seeds when available, OS, tool and dependency versions, hardware and artifact commits. Identical AI outputs are not guaranteed.

The proposed experiments directory structure is listed above and has not yet been created. Publish rights-cleared artifacts, anonymized logs and aggregation procedures.

### 9. Status

This is a proposed experimental protocol, not a report of completed experiments. Replication counts, target specifications and budgets will be finalized after pilot work. See [TEST_REPORT.md](./TEST_REPORT.md) for reported P0 results. Independent reproduction and archiving test evidence remain future work; next, finalize P1 specifications and acceptance criteria.

---

[README](./README.md) | [THEORY](./THEORY.md) | [Python model](./COST_MODEL.py) | [Simulator](./SIMULATOR.html)
