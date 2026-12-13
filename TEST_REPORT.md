# MEGCO Phase 0 Test Report / 検証報告書

Date / 日付: 2026-12-13  
Version / 版: v0.1.0 — Research Preview

## 日本語

### 1. 目的と判定

P0は数理モデルの実装整合性とHTMLシミュレーターの基本動作を確認する段階である。AI推論費用の実測や削減効果の実証ではない。

対象: [COST_MODEL.py](./COST_MODEL.py)、[SIMULATOR.html](./SIMULATOR.html)、[THEORY.md](./THEORY.md)。

修正コミット: `4b3bc9ea4b0915a839d221fd2c459a6ac48b1d27`。
Python blob: `1b1a91931f5d6d7131d0086eaaad2582811b2030`。
修正後HTML blob: `d8e114ef75ba0beeca421bde10802370952a1a76`。

判定: 記録された試験範囲では合格。ただし、下記のブラウザ・Python試験は対話中の報告に基づくものであり、生ログ・試験スクリプトは本リポジトリに未収録である。独立再現による確認を今後の課題とする。

### 2. 試験結果

| 試験 | 結果 | 証跡区分 |
|---|---|---|
| Python unittest | 4/4 合格 | 過去の実行報告 |
| 修正前 Python/HTML照合 | 117/119 一致、範囲超過1件 | 過去の実行報告 |
| 修正関数の回帰試験 | 7/7 合格 | 実行ツール結果 |
| 修正後 JavaScript回帰試験 | 126/126 合格 | 実行ツール結果、模擬DOM |
| 修正後 Python/Chromium照合 | 119/119 一致、範囲超過1件 | 過去の実行報告 |
| 実ブラウザ機能・CSV・テーマ | 合格 | 過去の実行報告 |

報告された環境: Python 3.13.5、Chromium 144.0.7559.96、Playwright、Linux。ブラウザ試験はHTML全文を読み込む方式。file://直接起動は未確認。

修正後の模擬DOM試験は120件の新規整数パラメーターケース、2件の境界値、リセット、言語切替、CSV生成、不正入力の計126件。整数演算による期待値と照合したもので、Python直接実行との照合ではない。費用比・削減率の許容絶対誤差は1e-12。SVG文字列のNaNも検査した。

### 3. 不具合と修正

| ID | 条件 | 修正前 | 修正後 |
|---|---|---|---|
| BUG-001 | F=0.3, A=B=0, D=0.1, m=1 | 3 | 4 |
| BUG-002 | F=1, A=B=0, D=1e-20, m=1 | 100000000000000000000 | 100000000000000000001 |

JavaScript Numberによる丸めと整数精度の問題を、入力文字列からBigIntで十進数を共通スケールに変換する厳密な損益分岐点計算で修正した。外部依存は追加していない。IMP-003（成果物数への用語統一）も対応済み。

### 4. 標準ケース

F=1790, A=1000, B=400, D=2275, m=2。すべて仮定値。

| n | 独立生成 USD | 共通基盤 USD | 削減率 |
|---:|---:|---:|---:|
| 1 | 4550 | 3590 | 21.10% |
| 2 | 9100 | 5390 | 40.77% |
| 5 | 22750 | 10790 | 52.57% |
| 10 | 45500 | 19790 | 56.51% |

### 5. 再現方法

```sh
python COST_MODEL.py --self-test
python COST_MODEL.py --n 10 --m 2
python COST_MODEL.py --n 10 --m 2 --series --format csv
```

SIMULATOR.htmlをブラウザで開き、標準値、上記2境界値、言語切替、CSV、リセット、不正入力を確認する。報告されたブラウザ照合は20個別ケースと乱数シード42の100ケース（許容誤差1e-12）だが、完全な入力一覧と生成コードは未保存であり、同一試験の厳密な再現は未確立。

### 6. 残課題

Firefox/Safari、Python 3.10互換性、file://起動、極端な数値範囲、アクセシビリティの定量評価は未検証。IMP-001（数値範囲エラー）、002（モバイル文字）、004（ダーク配色）、005（エラー色）、006（手動テーマ）は保留。報告上、320/390/768/1280pxのライト・ダーク表示を確認済み。スクリーンショットと生ログは未収録。今後は再実行可能な試験コードとログを保存し、P1以降で実測費用と品質を評価する。

## English

### 1. Scope and verdict

P0 checks mathematical implementation consistency and simulator functionality, not empirical AI inference savings. See the source files and commit/blob identifiers above.

Verdict: pass within the reported test scope, subject to independent reproduction. Historical Python and browser results are conversation-reported; raw logs and test scripts have not been archived in this repository.

### 2. Results and evidence

| Test | Result | Evidence |
|---|---|---|
| Python unit tests | 4/4 pass | Historical execution report |
| Pre-fix Python/HTML comparison | 117/119 match; one range rejection | Historical execution report |
| Fixed-function regression | 7/7 pass | Execution tool result |
| JavaScript regression | 126/126 pass | Execution tool result, simulated DOM |
| Post-fix Python/Chromium comparison | 119/119 match; one range rejection | Historical execution report |
| Browser functionality, CSV, themes | Pass | Historical execution report |

Reported environment: Python 3.13.5, Chromium 144.0.7559.96, Playwright, Linux. HTML was loaded into the browser; direct file:// startup remains unverified.

The 126-case regression used 120 newly generated integer parameter cases, two boundary cases and four functional checks (reset, language, CSV generation, invalid input). It compared against independent integer arithmetic, not a live Python execution. Ratio and savings absolute tolerance was 1e-12; SVG strings were checked for NaN.

### 3. Fixes

BUG-001 and BUG-002 are documented in the Japanese table above. Both arose from JavaScript Number precision. Exact decimal scaling with BigInt now determines the first strictly cheaper integer n. No external dependency was introduced. IMP-003 terminology was also updated.

### 4. Reference results and reproduction

The reference table above uses hypothetical coefficients, not measured costs. Run the Python commands above and open SIMULATOR.html to check the reference case, both boundary cases and UI controls.

The reported browser comparison used 20 specified cases and 100 seeded cases (seed 42, tolerance 1e-12). The complete input list and generator were not archived; exact reproduction of that suite is not yet established.

### 5. Limitations and next steps

Firefox, Safari, Python 3.10, direct file startup, extreme numerical ranges and quantitative accessibility remain unverified. Five low-priority UI improvements (IMP-001, 002, 004, 005, 006) remain open. Light/dark layouts at 320, 390, 768 and 1280 px were reported checked. Screenshots and raw logs are not included here. Archive executable tests and logs in future work, and evaluate measured cost and equivalent quality in P1 and later phases.

See [METHODOLOGY.md](./METHODOLOGY.md) and [LIMITATIONS.md](./LIMITATIONS.md).
