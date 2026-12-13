# MEGCO — Theory / 基礎理論

**Version:** v0.1.0 — Research Preview  
**Date:** 2026-12-13

[日本語](#日本語) | [English](#english)

## 日本語

### 1. 基本仮説

複数の技術世代・プラットフォーム向けに成果物を生成する場合、共通仕様、中間表現、コード、アセットを再利用し、対象固有の差分のみを生成することで、独立生成に比べて累積AI推論費用を削減できる可能性がある。

固定費の償却や規模の経済そのものは既知の概念であり、本研究はそれらを複数対象向け生成AI開発に適用し、検証するものである。

### 2. 基本モデル

成果物（タイトル等）の数を $n\geq1$、対象世代・プラットフォーム数を $m\geq1$ とする。

| 記号 | 定義 |
|---|---|
| $F$ | 共通生成基盤の初期構築費 |
| $A$ | 成果物ごとの共通生成費 |
| $B$ | 成果物・対象の組ごとの差分生成費 |
| $D$ | 成果物・対象の組ごとの独立生成費 |
| $k$ | 共通基盤方式と独立生成方式の累積費用比 |

各費用は同一通貨・同一評価範囲で計測する。$F,A,B\geq0$、$D>0$ とし、基本モデルでは各係数が一定と仮定する。

独立生成方式：

$$C_{\mathrm{ind}}(n,m)=nmD$$

共通基盤方式：

$$C_{\mathrm{shared}}(n,m)=F+n(A+mB)$$

累積費用比：

$$k(n,m)=\frac{C_{\mathrm{shared}}}{C_{\mathrm{ind}}}=\frac{F}{nmD}+\frac{A}{mD}+\frac{B}{D}$$

削減率は $S(n,m)=1-k(n,m)$。$k<1$ のとき共通基盤方式が有利である。

### 3. 収束と損益分岐

対象数 $m$ を固定すると、

$$k(n,m)=\alpha_m+\frac{\beta_m}{n},\quad \alpha_m=\frac{A+mB}{mD},\quad \beta_m=\frac{F}{mD}$$

$$\lim_{n\to\infty}k(n,m)=\frac{A+mB}{mD}$$

連続変数への拡張では $\partial k/\partial n=-F/(n^2mD)$。実際の整数ステップでは $k(n+1,m)-k(n,m)=-F/[mDn(n+1)]$ となる。

また、係数一定の仮定のもとでは、

$$\lim_{m\to\infty}k(n,m)=\frac{B}{D}$$

$$\lim_{n,m\to\infty}k(n,m)=\frac{B}{D}$$

損益分岐条件：

$$n[m(D-B)-A]>F$$

$m(D-B)-A>0$ の場合、厳密な費用削減が始まる最小整数は

$$n_{\min}=\left\lfloor\frac{F}{m(D-B)-A}\right\rfloor+1$$

である。分母がゼロ以下なら、非負の固定費を前提に厳密な削減は成立しない。

### 4. PS1・PS2世代相当の仮想ケース

以下はオリジナルRPGを想定した説明用の仮定値（USD）であり、実測値・API見積保証・商用品質の達成保証ではない。

| 項目 | 仮定値 |
|---|---:|
| PS1世代相当の独立生成 | $1,650 |
| PS2世代相当の独立生成 | $2,900 |
| 2対象の独立生成合計 | $4,550 |
| 共通基盤方式の初回合計 | $3,590 |
| 共通基盤方式の追加タイトルあたり | $1,800 |
| 推定初期固定費（差額） | $1,790 |

対象別費用が異なるため、この例では独立生成費の合計を直接用いる。

$$C_{\mathrm{ind}}(n)=4550n$$

$$C_{\mathrm{shared}}(n)=1790+1800n$$

$$k(n)=\frac{1800}{4550}+\frac{1790}{4550n}\approx0.395604+\frac{0.393407}{n}$$

$$\lim_{n\to\infty}k(n)=\frac{1800}{4550}\approx39.56\%$$

理論上の漸近削減率は約60.44%（仮定した係数に限定）。

| タイトル数 | 独立生成 USD | 共通基盤 USD | 削減率 |
|---:|---:|---:|---:|
| 1 | 4,550 | 3,590 | 21.10% |
| 2 | 9,100 | 5,390 | 40.77% |
| 5 | 22,750 | 10,790 | 52.57% |
| 10 | 45,500 | 19,790 | 56.51% |

この例から $A$ と $B$ を個別に同定することはできない。また、独立生成側も再利用を行う場合は別の比較モデルが必要となる。

### 5. 不均一な対象への一般化

成果物 $i$、対象 $j$ ごとに費用が異なる場合：

$$C_{\mathrm{ind}}= \sum_{i=1}^{n}\sum_{j=1}^{m}D_{ij}$$

$$C_{\mathrm{shared}}=F+\sum_{i=1}^{n}\left(A_i+\sum_{j=1}^{m}B_{ij}\right)$$

分母が正である場合に費用比を定義する。基盤保守、互換性対応、対象間の相互依存などがある場合は追加項を計測する。この一般形では一定係数モデルの収束値は自動的には成立しない。

### 6. 実装原則と検証

共通仕様・中間表現 → 対象別変換 → ビルド・検証 → 成果物、という構造を想定する。決定論的に処理できる部分はコンパイラ、ローカル変換ツール、テストへ委譲する。

推論費用は入力・出力・キャッシュ済みトークン等の実際の課金区分、再試行、失敗分を含めて計測する。総費用の評価ではローカル計算資源、CI、保守、人手による修正・検証も別途集計する。並列実行による時間短縮と推論費用削減は区別する。

比較実験では同等の要求仕様・品質基準・対象範囲を設定し、独立生成、再利用を許容した基準方式、MEGCO方式を比較する。複数回の試行、環境・モデル・価格の記録、成果物のバージョン管理を行う。

### 7. 限界

本理論は現段階では仮説である。対象間の共通性が低い場合、変換や検証の負担が増える場合、基盤維持費が増大する場合には費用削減が成立しない可能性がある。数式は新規性や実証済みの性能を主張するものではない。

---

## English

### 1. Hypothesis

When generating deliverables for multiple technology generations or platforms, reusing shared specifications, intermediate representations, code, and assets while generating target-specific differences may reduce cumulative AI inference costs relative to independent generation.

Fixed-cost amortization and economies of scale are established concepts. MEGCO investigates their application to multi-target generative AI development.

### 2. Basic model

Let $n\geq1$ be the number of deliverables (e.g., titles) and $m\geq1$ the number of target generations or platforms.

| Symbol | Definition |
|---|---|
| $F$ | Initial shared infrastructure cost |
| $A$ | Shared generation cost per deliverable |
| $B$ | Target-specific generation cost per deliverable-target pair |
| $D$ | Independent generation cost per deliverable-target pair |
| $k$ | Ratio of cumulative shared to independent generation costs |

All costs use the same currency and evaluation scope. Assume constant coefficients with $F,A,B\geq0$ and $D>0$.

$$C_{\mathrm{ind}}(n,m)=nmD$$

$$C_{\mathrm{shared}}(n,m)=F+n(A+mB)$$

$$k(n,m)=\frac{F}{nmD}+\frac{A}{mD}+\frac{B}{D}$$

The savings rate is $S(n,m)=1-k(n,m)$. Shared generation is cheaper when $k<1$.

### 3. Convergence and break-even

For fixed $m$,

$$k(n,m)=\alpha_m+\frac{\beta_m}{n},\quad \alpha_m=\frac{A+mB}{mD},\quad \beta_m=\frac{F}{mD}$$

$$\lim_{n\to\infty}k(n,m)=\frac{A+mB}{mD}$$

For the continuous extension, $\partial k/\partial n=-F/(n^2mD)$. For integer increments, $k(n+1,m)-k(n,m)=-F/[mDn(n+1)]$.

Under constant coefficients,

$$\lim_{m\to\infty}k(n,m)=\lim_{n,m\to\infty}k(n,m)=\frac{B}{D}$$

Strict savings require

$$n[m(D-B)-A]>F$$

If $m(D-B)-A>0$, the smallest integer achieving strict savings is

$$n_{\min}=\left\lfloor\frac{F}{m(D-B)-A}\right\rfloor+1$$

Otherwise, strict savings are impossible under the nonnegative fixed-cost assumption.

### 4. Illustrative PS1- and PS2-era case

The following hypothetical USD values describe an original RPG scenario. They are not measurements, guaranteed API estimates, or guarantees of commercial-quality output.

| Item | Assumed cost |
|---|---:|
| Independent PS1-era generation | $1,650 |
| Independent PS2-era generation | $2,900 |
| Combined independent generation | $4,550 |
| First shared-generation title | $3,590 |
| Each additional shared-generation title | $1,800 |
| Implied initial fixed cost | $1,790 |

Because target costs differ, the example uses their combined independent cost directly.

$$C_{\mathrm{ind}}(n)=4550n$$

$$C_{\mathrm{shared}}(n)=1790+1800n$$

$$k(n)=\frac{1800}{4550}+\frac{1790}{4550n}\approx0.395604+\frac{0.393407}{n}$$

$$\lim_{n\to\infty}k(n)\approx39.56\%$$

The asymptotic savings rate is approximately 60.44%, conditional on these assumptions.

| Titles | Independent USD | Shared USD | Savings |
|---:|---:|---:|---:|
| 1 | 4,550 | 3,590 | 21.10% |
| 2 | 9,100 | 5,390 | 40.77% |
| 5 | 22,750 | 10,790 | 52.57% |
| 10 | 45,500 | 19,790 | 56.51% |

The example does not identify $A$ and $B$ separately. A baseline that also reuses assets or code requires a different comparison model.

### 5. Heterogeneous targets

For deliverable $i$ and target $j$ with differing costs,

$$C_{\mathrm{ind}}=\sum_{i=1}^{n}\sum_{j=1}^{m}D_{ij}$$

$$C_{\mathrm{shared}}=F+\sum_{i=1}^{n}\left(A_i+\sum_{j=1}^{m}B_{ij}\right)$$

Define the cost ratio when the denominator is positive. Additional terms may be required for infrastructure maintenance, compatibility work, and target interdependencies. The constant-coefficient convergence results do not automatically apply.

### 6. Implementation and validation

The proposed pipeline is shared specification and intermediate representation → target-specific transformation → build and validation → deliverable. Deterministic operations should be delegated to compilers, local transformation tools, and tests where appropriate.

Inference costs should include actual billing categories (input, output, cached tokens, etc.), retries, and failed attempts. Total-cost evaluations should separately account for local compute, CI, maintenance, and human correction and validation. Parallel execution speedups must be distinguished from inference cost reductions.

Experiments should compare independent generation, a reuse-enabled baseline, and MEGCO under equivalent requirements, quality criteria, and target scope. Repeated trials, recorded environments, models and prices, and version-controlled deliverables are required.

### 7. Limitations

The theory is currently hypothetical. Savings may disappear when targets share little commonality, transformation or validation is expensive, or infrastructure maintenance grows. The equations do not establish novelty or experimentally demonstrated performance.

---

[Back to README / READMEへ戻る](./README.md)
