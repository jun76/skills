---
name: project-wide-refactor
description: Explicit-invocation-only workflow for controlled repository-wide or phase-based refactors with full-codebase inspection, ownership-oriented directory/module restructuring, standard unused-definition and DB-schema inventory artifacts, traceability, verification, and phase commits. Use only when the user explicitly invokes `$project-wide-refactor`, names `project-wide-refactor`, or directly asks to use the project-wide refactor skill. Do not use for ordinary requests to inspect a project, analyze a codebase, plan a refactor, review architecture, perform broad cleanup, or consider future refactoring unless the user explicitly names this skill.
---

# Project-Wide Refactor

## Trigger Gate

- この skill は明示呼び出し専用である。ユーザーの最新依頼に `$project-wide-refactor`、`project-wide-refactor`、または「project-wide-refactor skill を使う」という直接指定がない場合は、この skill のワークフローを開始しないこと。
- 「プロジェクトを解析して」「コードベース全体を見て」「大きめのリファクタを検討して」「影響範囲を調べて」などの広い依頼だけでは、この skill を使わないこと。通常の Codex ワークフローで必要な範囲を調査し、必要なら提案に留めること。
- 誤ってこの本文がロードされた場合でも、明示指定がなければ `docs/refactor/YYYYMMDDHHMM/` の作成、後方互換性確認、フェーズ計画、コミットループを開始しないこと。

大規模リファクタを場当たり的な整理ではなく、制御された実行ワークフローとして進めること。
対象範囲を絞る前にリポジトリ全体を調査し、作業範囲を明示し、実装内容を文書上のエビデンスと結びつけること。

各実行ごとに `docs/refactor/YYYYMMDDHHMM/` の新しいタイムスタンプ付きディレクトリを使用すること。

## 運用ルール

- コード編集前に、次の運用条件をユーザーに確認すること:
  - 後方互換性が必要か
- ユーザーが最新依頼または直前の計画承認で、後方互換性不要、DB reset 前提などの運用条件を明示している場合、その条件は確認済みとして扱い、同じ内容を再確認して停止しないこと。
- 運用条件の確認済みと、計画承認は別物として扱うこと。`後方互換性不要`、`DB reset 前提`、`自律的に進めて`、`リファクタリングお願い`、`よろしく` は、それだけでは実装フェーズ開始の承認にならない。
- 後方互換性が必要な場合は、互換レイヤーを残し、DB のマイグレーションについても考慮すること。
- 後方互換性が不要な場合は、中途半端な互換レイヤーを残すより不要コードの削除を優先すること。
- 下記の 001 - 007 を書き出し、008 の draft を作成した時点で、必ず計画承認ゲートに入ること。計画承認ゲートでは、このまま各フェーズ改修 -> 検証 -> 008 更新 -> コミットのループに突入してよいかユーザーに確認すること。なお、以下の指摘が想定されるため予めセルフチェックすること。
  - 004 のマトリクスに書き出した項目に対して 005 の改修項目が網羅的に書き出されていない。
  - 006 / 007 の棚卸し結果に対して、005 の cleanup 項目または保持理由が対応していない。
- 計画承認ゲートは、この skill の自律実行ルール、no-return ルール、フェーズコミット継続ルールより優先する。計画承認ゲート通過前に、product source、tests、`docs/spec`、schema、environment files、generated artifacts を編集してはいけない。計画承認ゲート通過前にコミットを作成してはいけない。ただし、`docs/refactor/YYYYMMDDHHMM/` 配下の 001 - 008 planning artifacts、読取専用調査、ユーザー質問への回答、計画修正は行ってよい。
- 計画承認済みとして扱えるのは、ユーザーが `計画承認。実装とコミットまで進めてください`、`refactor docs 作成後は確認不要で全フェーズの実装・検証・コミットまで進めて` のように、計画または refactor docs 作成後の実装開始とコミットループ実行を明示した場合だけである。
- `自律的に進めて`、`一気にやって`、`後方互換不要`、`DB reset 前提` などの表現は、運用条件または進め方の希望として扱い、計画承認済みとは扱わない。
- 最初の product source / tests / `docs/spec` / schema / environment files / generated artifacts 編集、または最初のコミットの直前に、計画承認ゲートを通過済みか自己確認すること。通過済みなら、根拠となるユーザーの承認文言を作業メモまたは commentary に 1 行で記録すること。通過していない場合は編集・コミットせずユーザー承認待ちに戻ること。
- 計画承認ゲート通過後は、ブロックされている場合または明示的に求められた場合を除き、次にユーザーに制御を渡すのは全フェーズ改修完了後とする。途中経過の完了報告は行わないこと。
- 1 フェーズ分の `implement -> verify -> 008 更新 -> commit` が終わっても、それは停止条件ではない。**コミット直後に次フェーズの再読込と実装へ進むこと。**
- 禁止事項として、次の形でユーザーに制御を返してはいけない:
  - 「Phase N をコミットしました。続けてよければ進めます」
  - 「ここまでで一区切りです。次は Phase N+1 です」
  - 「Phase N まで完了したので、以降は確認後に進めます」
- 計画承認ゲート通過後にユーザーへ制御を返してよい条件は次に限定する:
  - 全フェーズ完了
  - ユーザーが明示的に停止・方針変更を要求した
  - ユーザー判断なしでは解消不能な blocker が発生した
- 「対象が大きいため」「段階的に移行するため」という理由で今回のリファクタのスコープ外としないこと。大規模な修正を行うために複数フェーズ分割の戦略を用意している。

## 品質基準

- この skill の目的は、既存ファイルをその場で薄く割ることではない。現行 contract と責務所有者に合わせて、package / directory / module tree から正本構造を組み直すこと。
- ファイル分割を検討するときは、先に「この責務の所有者はどの package / feature / capability か」を決めること。置き場が曖昧な helper は、近い既存ファイルへ逃がさず、責務名が説明できる module または package を作ること。
- 後方互換性が不要な場合、旧 import path、旧 protocol 名、旧 helper surface、将来設計用の未参照定義を残さないこと。互換 shim は作らず、tests / specs / callers を新しい正本 path へ合わせること。
- 公開 API、HTTP route、agent-visible tool name、frontend feature-facing API、framework decorator、protocol / abstract method、runtime-dispatched dunder は「後方互換レイヤー」ではなく現行 contract になり得る。削除する前に entrypoint 性を確認し、残す場合は棚卸しや報告に理由を記録すること。
- OpenAPI / GraphQL schema / JSON schema / typed client / generated API docs などの契約成果物は、実行時参照が見えなくても現行 contract になり得る。route、handler、serializer、client 生成物、spec の対応を確認してから削除・rename すること。
- 大規模な責務分離では、参照のない実装を「後で使うかもしれない」として温存しないこと。静的 reachability、`rg`、manual review、tests、framework entrypoint 確認を組み合わせ、削除対象と保持対象を棚卸しすること。
- 未参照定義を削除する場合、言語構造を理解する到達性調査を必ず行うこと。既存の静的解析、compiler API、AST script、call graph tool、dependency analyzer のいずれかを使い、単なる全文検索だけを削除根拠にしないこと。
- DB schema は、ユーザーが DB reset 前提を許可した場合、互換 migration ではなく正本 schema と store adapter を整理すること。未使用 field / table は migration DDL、store SQL、model、generated summary、schema summary、DB contract、spec、tests を同時に揃えること。
- spec / trace がある repository では、実装移動の完了条件に spec / trace の更新を含めること。trace を更新できない分割は、所有権がまだ曖昧だとみなして再検討すること。

## 標準成果物

`docs/refactor/YYYYMMDDHHMM/` 配下に次のファイルを作成すること:

- `001_プロジェクト概要.md`
- `002_フェーズ計画.md`
- `003_リファクタ観点一覧.md`
- `004_トレーサビリティマトリクス.md`
- `005_リファクタ項目一覧.md`
- `006_未参照定義棚卸し.md`
- `007_DBスキーマフィールド棚卸し.md`
- `008_改修報告書.md`

## ワークフロー

### 1. まずリポジトリ全体を調査する

- 変更方針を提案する前に、リポジトリ構造を読み取ること。
- 主要なアプリケーション、パッケージ、サービス、ライブラリ、エントリーポイント、テスト領域を特定すること。
- top-level directory、nested repository、package boundary、feature directory、generated / unmanaged area を識別し、どこまで tree を動かせるかを把握すること。
- `docs/spec`、`clients/docs/spec`、API schema、typed client、DB schema summary、DB contract、route map、traceability docs が存在する場合は、実装の正本 evidence として扱うこと。存在する正本 evidence のファイルパスと、存在しない場合の判断も `001_プロジェクト概要.md` に記録すること。
- アーキテクチャ概要と主な結合点を `001_プロジェクト概要.md` に記録すること。

### 2. 実行単位を決める

- 一括で進めるか、複数フェーズに分けるかを決めること。
- 分割判断は、結合度、影響範囲、責務境界、テスト容易性を基準に行うこと。
- フェーズ境界は「今あるファイル」ではなく「責務所有権」と「commit / repository 境界」で決めること。`clients/` など nested repository がある場合は、それぞれの commit 単位を計画に明記すること。
- 後方互換性不要、未参照定義 cleanup、DB reset 前提などの運用条件は、Phase 0 または最初の計画フェーズで明文化すること。
- 判断結果、フェーズ境界、根拠を `002_フェーズ計画.md` に記録すること。

### 3. 明示的な観点でコードベースを評価する

- 対象範囲を次の観点から評価すること:
  - readability: コードの構造、命名、コメント、ドキュメントの質を評価すること。
  - maintainability: コードのモジュール性、結合度、責務分離、テストカバレッジを評価すること。
  - extensibility: コードの柔軟性、拡張ポイント、将来の変更に対する適応性を評価すること。
  - DRY: コードの重複、共通化の可能性、抽象化の適切さを評価すること。
  - testability: コードのテスト容易性、モック可能性、テストカバレッジを評価すること。
  - performance: コードの効率性、リソース使用、スケーラビリティを評価すること。
  - security: コードのセキュリティリスク、悪用経路、信頼境界に基づいて評価すること。
  - ownership: directory / package / module が現行責務と一致しているか、責務名で説明できない置き場がないかを評価すること。
  - dead surface: 未参照の関数、method、class、定数、type、DB field、将来設計用 placeholder が残っていないかを評価すること。
- 追加観点は、コードベース上の必然性がある場合のみ加えること。
- 調査結果を `003_リファクタ観点一覧.md` に記録すること。

### 4. トレーサビリティマトリクスを作る

- `submodule or feature x refactor perspective` のマトリクスを作成すること。
- フェーズ分割している場合は、フェーズごとに記載する章を区切ること。
- 重要な領域を見落としていないことの確認にこのマトリクスを使うこと。
- 結果を `004_トレーサビリティマトリクス.md` に記録すること。

### 5. 具体的な改修項目へ展開する

- マトリクスの各セル単位で関連コードを再読込すること。
- 各論点を、実装と検証ができる粒度の具体的な改修項目へ落とし込むこと。
- 選択したフェーズ内では、項目一覧を網羅的に保つこと。
- 「責務分離」は、単なるファイル分割ではなく、必要に応じて directory / package の新設、module rename、旧 path 削除、import surface 更新、spec trace 更新までを同一項目または連続項目として書くこと。
- 未参照定義を扱う場合は、次を項目に含めること:
  - entrypoint 一覧
  - 到達性調査の方法とコマンド
  - `rg` による補助確認
  - manual review の対象
  - 削除候補と保持候補の分類基準
  - tests / typecheck / framework route check などの検証方法
- DB field / table を扱う場合は、次を項目に含めること:
  - 正本 schema / migration DDL / store adapter / model / schema summary / DB contract の所在
  - フィールドごとの読取・書込・公開 contract・テスト参照
  - 削除候補と保持候補の分類基準
  - DB reset 前提か、互換 migration 前提か
- 実行可能な項目一覧を `005_リファクタ項目一覧.md` に記録すること。

各項目には次を含めること:

- 対象領域
- 問題点
- 予定する変更内容
- 検証方法
- 必要であれば対象フェーズ

### 6. 未参照定義と DB schema を棚卸しする

- `006_未参照定義棚卸し.md` と `007_DBスキーマフィールド棚卸し.md` は標準成果物として必ず作成すること。対象 repository に DB schema が存在しない場合でも、`007` に調査範囲と「対象なし」の根拠を記録すること。
- 既存の静的解析、language server、compiler API、call graph tool、schema inspection tool が使える場合は優先して使うこと。足りない場合は repository-local な監査 script を作成してよい。
- 監査 script は skill の固定 asset として汎用化しすぎず、対象 repository の language、framework、entrypoint、schema 定義に合わせて生成・調整すること。雛形として必要なのは処理の責務であり、特定 project の path や table 名を持ち込まないこと。
- 監査 script を作る場合は、原則として次の責務に分けること:
  - CLI 引数: `--root` と `--output` を受け取り、成果物 Markdown を deterministic に生成する。
  - scope: source / tests / spec / generated / dependency / nested repo の対象・除外を定数または設定として明示する。
  - extraction: 言語構造や schema 構造を parser / AST / compiler API / SQL parser / structured regex で抽出し、単なる全文検索だけにしない。
  - classification: active、candidate、dynamic/public review、not applicable などの状態と理由を一貫した表で出力する。
  - verification: 再実行できるコマンド、限界、false positive / false negative の扱いを成果物に書く。
- `006_未参照定義棚卸し.md` には次を含めること:
  - 対象 language / directory / entrypoint / 除外範囲
  - 到達性調査の方法と実行コマンド
  - Summary: definitions、references、deletion candidates、dynamic/public review items、static active items
  - 削除候補一覧: language、kind、symbol、path、line、reference evidence
  - 保留・動的参照リスク一覧: framework route、decorator、protocol / abstract method、dunder、frontend export、CLI、generated contract などの保持理由
  - 後続フェーズで削除・保持判断をどう閉じるかの方針
- `007_DBスキーマフィールド棚卸し.md` には次を含めること:
  - migration DDL / canonical schema / store adapter / model / generated summary / DB contract / spec / tests の所在
  - table / field inventory: table、field、schema source、status、product refs、table-context refs、model refs、spec refs、test refs
  - Status semantics: active、active-name-only、review、candidate、not applicable など
  - DB reset 前提か、互換 migration 前提か
  - candidate / review / active-name-only を後続フェーズでどう閉じるかの方針
- `006` と `007` の candidate / review item は、`005_リファクタ項目一覧.md` の cleanup 項目へ反映するか、保持理由を明示すること。
- 初回棚卸しは実装前に行い、最終フェーズで必ず再実行すること。最終状態は削除候補 0 件、または具体的 contract に基づく保持理由付きであること。

### 7. 実装と報告を同期させる

- 計画済みの改修項目を実装すること。
- 必要に応じて既存テストを更新し、新たに導入したロジックにはテストを追加すること。
- `008_改修報告書.md` は最後にまとめて書かず、実装と同期させ続けること。
- 計画項目と報告項目の対応は、1対1または十分に追跡可能な形で維持すること。
- 実装時は、対象ファイルを割る前に、そのファイルが属する package / feature / capability の周辺 tree を再読込すること。近場の helper file へ逃がすのではなく、責務所有者に合う tree を選ぶこと。
- 後方互換性不要の場合、呼び出し元・tests・spec を新 path / 新 name に揃え、旧 path re-export や deprecated alias を残さないこと。
- 未参照定義を削除するときは、静的参照 0 件だけで判断しないこと。framework decorator、protocol implementation、abstract method override、dunder dispatch、frontend export、CLI entrypoint、OpenAPI / GraphQL / JSON schema、typed client、serialization schema としての利用可能性を確認すること。
- 削除候補ごとに manual review を行い、削除・保持の理由を `006_未参照定義棚卸し.md`、`007_DBスキーマフィールド棚卸し.md`、または `008_改修報告書.md` へ残すこと。保持理由が「将来使うかもしれない」だけの場合は保持理由として扱わないこと。
- DB field を削除するときは、migration DDL だけでなく、store adapter、model、schema summary、DB contract、tests、棚卸し report を同時に更新すること。該当 artifact が存在しない場合は、存在しないこと自体を報告に記録すること。

各報告項目には次を記録すること:

- status: `completed`, `pending`, `blocked`
- 何を変更したか、または変更できなかった理由
- 関連するソースファイル、テスト、ドキュメントへのエビデンスパス

### 8. 計画との整合を検証する

- `005_リファクタ項目一覧.md` の全項目を、実際のソースツリー、`006_未参照定義棚卸し.md`、`007_DBスキーマフィールド棚卸し.md`、`008_改修報告書.md` に照らして再確認すること。
- リポジトリ内の具体的エビデンスなしに完了扱いへしてはいけない。
- 未完了の項目は、完了させるか、理由付きで `pending` または `blocked` のまま残すこと。
- tree / module の移動があった場合は、旧 path の残存、旧 name の alias、不要になった helper、stale spec trace、stale tests を `rg` で確認すること。
- `006` / `007` の棚卸しは、最終フェーズで必ず再実行し、削除候補 0 件または保持理由付きの状態にすること。

### 9. フェーズ境界でコミットする

- このステップは計画承認ゲート通過後にのみ実行すること。
- 検証済みの各フェーズ境界でコミットを作成すること。
- フェーズ単位の実装だけ済ませて中間要約で止めず、先にフェーズコミットを作ること。
- **フェーズコミットは区切りであって停止点ではない。** コミット後は「次フェーズを開始した」という commentary を短く出すのはよいが、ユーザー確認待ちに入ってはならない。
- フェーズ分割している場合、次フェーズへ進む前に1フェーズ分のミニサイクルを完了させること:
  1. refine phase-specific items
  2. implement
  3. verify
  4. update `006_未参照定義棚卸し.md` / `007_DBスキーマフィールド棚卸し.md` when inventory state changes, and update `008_改修報告書.md`
  5. commit
  6. immediately start the next phase unless one of the allowed stop conditions is met

フェーズコミット直後の自己確認:

- 今のメッセージが「完了報告 + 続行可否確認」になっていないか
- 次に取る行動が「ユーザー待ち」ではなく「次フェーズの再読込」になっているか
- 停止理由がある場合、それが上記の許可条件 3 つのいずれかに該当しているか

## その他の注意点

- 形骸化した薄い資料ではなく、十分な情報量を持つ文書を書くこと。
- `005_リファクタ項目一覧.md` と `008_改修報告書.md` は直接追跡できる程度に粒度を揃えること。`006` / `007` の candidate / review item は、005 と 008 のどちらからも追跡できるようにすること。
- 未完了項目は理由を明示すること。
- ソースコードは 1 ファイル 500 行前後が目安。
- AGENTS.md のルールと矛盾する場合は AGENTS.md を優先すること。
- 計画承認ゲート通過後は、くれぐれも全フェーズ完了までユーザーに制御を渡さないこと。pending のまま残して良いのは、ユーザーによる特権操作が必要等の理由により自律続行が不可能な場合のみ。そうでない場合は原則的に completed になるまで実装を続けること。
- 典型的な失敗パターンは「Phase 1 のコミット後に達成感で止まる」こと。この skill ではそれを **ルール違反** とみなす。フェーズ完了のたびに、停止可否ではなく「次フェーズの入力読込」に即移ること。
