# MEGCO — Applicability and Limitations / 適用条件・理論的限界

Version: v0.1.0 — Research Preview | 2026-12-13

[日本語](#日本語) | [English](#english)

## 日本語

### 1. 位置づけ

MEGCOは複数対象向け生成AI開発の費用最適化に関する研究仮説である。本書は [THEORY.md](./THEORY.md) の成立条件と限界を明示する。現時点で実証済みの削減率、商用品質、既存手法に対する優位性を保証するものではない。

### 2. 適用条件

- 対象間または成果物間に再利用可能な仕様、コード、アセット、中間表現が存在する。
- 共通部分と対象固有部分を分離でき、対象別変換と検証の費用を計測できる。
- 成果物の要求仕様、品質、機能、評価範囲を比較方式間で揃えられる。
- 初期構築費と継続的な保守費を含め、十分な再利用機会が見込まれる。
- 再利用する成果物、依存関係、学習・生成サービスについて必要な利用権限がある。

単一成果物・単一対象でも適用は可能だが、経済的な利点は保証されない。

### 3. 数理モデルの成立条件

基本モデルでは正整数 n, m、非負の F, A, B、正の D を仮定し、各係数は一定とする。費用比は

$$k(n,m)=\frac{F}{nmD}+\frac{A}{mD}+\frac{B}{D}$$

である。厳密な費用削減の必要十分条件は

$$n[m(D-B)-A]>F$$

である。固定した m に対して m(D-B)-A がゼロ以下の場合、成果物数を増やしても厳密な削減は成立しない。B が D 以上なら、非負の A, F のもとで基本モデルによる削減は成立しない。

固定 m での極限は (A+mB)/(mD)、n,m をともに無限大にした極限は B/D である。これらは一定係数という仮定に依存し、有限規模での達成値や実際の削減率の上限を一般的に保証するものではない。

### 4. 規模拡大と非線形費用

対象数や成果物数が増えると、互換性、依存関係、テスト行列、基盤保守、仕様変更、再生成の費用が増える可能性がある。追加費用 H(n,m) を非負とし、独立生成側の費用を基本モデルのままとした例では、

$$C_{\mathrm{shared}}^*=F+n(A+mB)+H(n,m)$$

$$k^*=k+\frac{H(n,m)}{nmD}$$

となる。H/(nm) がゼロに収束しなければ、元の漸近値は維持されない場合がある。独立生成側にも追加費用がある場合は分母も拡張する。この式は拡張の例であり、現行シミュレーターには実装していない。

### 5. 費用削減が成立しにくいケース

| 条件 | 想定される問題 |
|---|---|
| 対象間の共通性が低い | 差分生成費 B が増大する |
| 小規模・短期間の開発 | 初期固定費 F を回収できない |
| 対象固有の機能が多い | 共通抽象化が複雑化する |
| 頻繁な仕様・SDK変更 | 保守・再生成費が増加する |
| 厳格な品質・安全要件 | 検証・認証費が削減効果を相殺する |
| 既存方式が高度に最適化済み | 比較対象との差が小さくなる |

### 6. 技術的制約

決定論的変換は入力、ツール、設定、依存関係が固定され、変換自体が決定論的である場合に限り再現性を期待できる。AI生成の完全一致は保証しない。共通基盤の欠陥が複数対象へ伝播するリスクもあるため、対象別の受入テストと回帰テストが必要である。

PS1・PS2世代相当の表現は描画制約を模したものであり、実機互換性を意味しない。Windows/macOSやCPUアーキテクチャ間の移植では、ABI、OS固有API、SDK、署名、配布、実行環境での検証を別途考慮する。共通化によって対象固有の最適化や機能を失う可能性もある。

### 7. 費用測定と比較の限界

AI推論費用と総開発費用は異なる。トークン単価、キャッシュ、モデル更新、再試行、定額契約、ローカル計算資源、人手工数によって評価結果は変動する。並列化による時間短縮は推論費用削減を意味しない。

独立生成だけでなく通常の再利用を許容する基準方式との比較が必要である。品質差や失敗率を無視した費用比較は不適切である。固定 m の合計費用だけでは A と B を個別に同定できない。仮想PS1/PS2ケースの数値は実測値ではなく、他の対象やモデルへの外挿は未検証である。

### 8. 現行実装の限界

- COST_MODEL.py と SIMULATOR.html は基本モデルを中心とした初期実装であり、生成AIの実行・制御や実際の課金計測を行わない。
- Python版は不均一費用モデルも扱うが、HTML版は一定係数モデルのみを扱う。
- 極端な入力、数値精度、ブラウザ互換性、両実装の一致について追加検証が必要である。
- P0のPythonセルフテストとHTML実ブラウザ試験の報告結果、および模擬DOMでのJavaScript回帰試験結果は [TEST_REPORT.md](./TEST_REPORT.md) を参照する。生ログ・試験コードの保存と独立再現、Firefox/Safari、Python 3.10互換性、file://直接起動、極端な数値範囲の検証は今後の課題である。

### 9. 権利・研究上の制約

既存ソフトウェアやアセットの移植、再配布、販売には著作権、ライセンス、契約条件等の確認が必要である。MEGCOはこれらの権利を付与しない。固定費償却、キャッシュ、再利用等は既知の概念であり、本研究の新規性や先行研究との差異は別途調査・検証する。

### 10. 今後の検証

[METHODOLOGY.md](./METHODOLOGY.md) に従い、同等品質での比較、失敗試行の記録、係数推定、独立した検証課題による予測精度評価を行う。仮説に反する結果も報告し、必要に応じモデルを修正する。

---

## English

### 1. Scope

MEGCO is a research hypothesis concerning cost optimization in multi-target generative AI development. This document defines the assumptions and limitations of [THEORY.md](./THEORY.md). It does not guarantee validated savings, commercial quality, or superiority over existing methods.

### 2. Applicability

- Reusable specifications, code, assets or intermediate representations exist across targets or deliverables.
- Shared and target-specific work can be separated, with measurable transformation and validation costs.
- Requirements, quality, functionality and evaluation scope can be matched across comparison methods.
- Expected reuse opportunities justify considering setup and ongoing maintenance costs.
- Necessary rights and permissions exist for reused artifacts, dependencies and generation services.

Single-deliverable or single-target use is possible but does not guarantee economic benefits.

### 3. Mathematical assumptions

The basic model assumes positive integers n and m, nonnegative F, A and B, positive D, and constant coefficients.

$$k(n,m)=\frac{F}{nmD}+\frac{A}{mD}+\frac{B}{D}$$

The necessary and sufficient condition for strict savings is

$$n[m(D-B)-A]>F$$

For fixed m, if m(D-B)-A is nonpositive, increasing n cannot produce strict savings. If B is at least D, strict savings are impossible under the basic model with nonnegative A and F.

The fixed-m limit is (A+mB)/(mD); the joint limit as n and m tend to infinity is B/D. These depend on constant coefficients and do not generally guarantee finite-scale performance or an upper bound on real-world savings.

### 4. Scaling and nonlinear costs

Compatibility, dependencies, test matrices, maintenance, specification changes and regeneration may increase costs as the number of targets or deliverables grows. With a nonnegative additional cost H(n,m) and an unchanged independent baseline, an illustrative extension is

$$C_{\mathrm{shared}}^*=F+n(A+mB)+H(n,m)$$

$$k^*=k+\frac{H(n,m)}{nmD}$$

If H/(nm) does not converge to zero, the original asymptotic ratio may not hold. Extend the denominator as well when independent generation incurs additional costs. This extension is illustrative and is not implemented in the current simulator.

### 5. Cases unfavorable to savings

| Condition | Potential consequence |
|---|---|
| Low commonality | Higher target-specific cost B |
| Small or short-lived projects | Setup cost F may not be recovered |
| Many target-specific features | More complex shared abstractions |
| Frequent specification or SDK changes | Higher maintenance and regeneration costs |
| Strict quality or safety requirements | Validation and certification may offset savings |
| Highly optimized existing workflows | Smaller incremental advantage |

### 6. Technical constraints

Deterministic transformations can support reproducibility only when inputs, tools, settings and dependencies are controlled and the transformations themselves are deterministic. Identical AI outputs are not guaranteed. Defects in shared infrastructure may propagate across targets; target-specific acceptance and regression tests are necessary.

PS1/PS2-era-inspired graphics constraints do not imply actual console compatibility. Windows/macOS and CPU architecture ports require consideration of ABI, OS-specific APIs, SDKs, signing, distribution and validation on target environments. Shared abstractions may sacrifice target-specific optimization or functionality.

### 7. Measurement and comparison limitations

AI inference cost differs from total development cost. Token prices, caching, model updates, retries, subscriptions, local compute and human labor can change outcomes. Parallel speedups do not imply reduced inference costs.

Compare against both independent generation and conventional reuse-enabled workflows. Cost comparisons that ignore quality differences or failures are inappropriate. Fixed-m aggregate costs cannot identify A and B separately. Hypothetical PS1/PS2 costs are not measurements, and extrapolation to other targets or models is unvalidated.

### 8. Current implementation limitations

- COST_MODEL.py and SIMULATOR.html are initial cost-model implementations, not AI execution, orchestration or billing measurement systems.
- Python also supports heterogeneous costs; HTML supports only the constant-coefficient model.
- Extreme inputs, numerical precision, browser compatibility and cross-implementation consistency require further validation.
- See [TEST_REPORT.md](./TEST_REPORT.md) for reported P0 Python self-tests and real-browser tests, and JavaScript regression results using a simulated DOM. Archiving raw logs and test scripts, independent reproduction, Firefox/Safari, Python 3.10 compatibility, direct file:// startup and extreme numerical ranges remain future work.

### 9. Rights and research limitations

Porting, redistribution or sale of existing software and assets requires review of copyright, licenses and contractual terms. MEGCO grants no such rights. Fixed-cost amortization, caching and reuse are established concepts; novelty and differentiation from prior work require separate investigation.

### 10. Future validation

Follow [METHODOLOGY.md](./METHODOLOGY.md) to compare equivalent-quality outputs, record failed trials, estimate coefficients and evaluate predictive accuracy on independent validation tasks. Report unfavorable findings and revise the model where necessary.

---

[README](./README.md) | [THEORY](./THEORY.md) | [METHODOLOGY](./METHODOLOGY.md)
