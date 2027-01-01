# 改造までの航程

最高改造までの残りLvを調べます。航海日誌拡張版では艦娘一覧に列を追加できます。七四式電子観測儀では従来どおり単体の remodel.html を使えます。どちらもビルドやサーバーは不要です。

## 航海日誌拡張版で使う

1. [にしくま氏メンテ版](https://github.com/Nishisonic/logbook) の logbook.jar と同じ場所にある script フォルダーへ、[ship_remodel_final.js](script/ship_remodel_final.js) だけをコピーします。既存の ship_remodel.js と utils.js は残してください。
2. 航海日誌を起動し直して艦娘一覧を開きます。JSONの選択やCSV出力は不要です。追加列を外すには、航海日誌を終了し、追加したファイルだけを script フォルダーの外へ移して再起動します。

| 追加列 | 表示内容 |
|---|---|
| 最高改造 | 改造先を順にたどって到達する艦名。循環する場合は最初に入った形態 |
| 最終Lv | 最後の改造に必要なLv |
| 到達Lv | 経路上で最も高い必要Lv。循環内の変更は含めません |
| 残りLv | 到達Lvから現在Lvを引いた値。達成済みなら0 |
| 改造判定 | 育成中、Lv達成・未改造、要確認 |

現在Lv1と最高段階の艦は一覧に残り、追加5列が空欄になります。マスターの改造先や必要Lvが不明なら「要確認」とし、計算できない数値は空欄にします。資材や設計図などの所持状況は判定しません。検索・並べ替えには航海日誌側の機能を使います。

### 航海日誌版のテスト

リポジトリ直下からPowerShellで実行します。下記のパスを航海日誌の設置先に合わせてください。同梱のJavaとNashorn、utils.js、ShipInfoDtoを使い、改造先の検索を架空データに置き換えます。ゲームへの接続は不要です。

```powershell
$repo = $PWD.Path
Push-Location 'C:\tools\pv\win-x64-ex'
try {
    & .\runtime\bin\java.exe "-Dfile.encoding=UTF-8" -cp "logbook.jar;logbook_lib/*" org.openjdk.nashorn.tools.Shell "$repo\script\ship_remodel_final.js" "$repo\tests\test_logbook.js"
} finally {
    Pop-Location
}
```

## HTML版をWindowsで使う

1. ZIPを展開し、remodel.html を Edge または Chrome で開きます。「架空データで動作確認」で入力6隻、除外2隻になることを確認できます。
2. 「① 改造マスターのフォルダーを選択」で、七四式の …S@api_start2@getData.json があるフォルダーを指定します。ない場合は七四式の「通信内容を保存する」で Response のみを一時的に有効にし、通常起動後に設定を戻します。Request は不要です。ほかの応答に個人情報が含まれることがあります。保存先はリポジトリや共有フォルダーの外にしてください。
3. 艦船グループで全所持艦を表示し、CSV出力で「データ用」「全て出力」を選びます。「② 所持艦CSVのフォルダーを選択」で出力先を指定すると集計します。表示対象が絞られていると、その艦だけになります。
4. 育成・改造後はCSVを再出力します。改造追加などゲーム更新後はマスターも取り直します。同じフォルダーに保存して「再読み込み」を押すか、HTMLを開き直します。ファイル名が変わっても再選択は不要です。

### 保存先の記憶と自動読み込み

前の版でファイルを記憶していた場合も、更新後の初回だけ両方のフォルダーを指定してください。同じフォルダーも指定できます。フォルダーへの読み取り権限が必要なため、CSVには専用の出力先を推奨します。

- 起動時と「再読み込み」時に各フォルダーの直下だけを調べます。選択したファイル名と更新日時を表示します。
- マスターは末尾が `S@api_start2@getData.json` のファイルが対象です。ほかの通信記録の内容は読みません。
- CSVは更新日時の新しい順に先頭部分を確認し、先頭5列が「固有ID,艦種,艦名,艦船ID,Lv」のものを使います。閲覧用CSVは飛ばします。
- 最新の判定にはファイルの更新日時を使い、同時刻ならファイル名の降順で選びます。選択したファイルが壊れている場合はエラーを表示します。

保存先への参照はブラウザーのIndexedDBに記憶します。同じブラウザープロファイルで開くと、読み取り許可が残っていれば自動集計します。許可ボタンが表示されたら保存先を確認して押してください。

「記憶を解除」で両方の参照と表示結果を消せます。元ファイルは削除しません。ブラウザー側のアクセス許可は別途管理してください。「今回だけファイルを選ぶ」では記憶を変更せず、一時的に別の2ファイルを使えます。記憶機能を利用できない環境でもこの方法で使えます。

入力は読み取り専用です。外部通信、ゲーム操作、ファイル内容の永続保存は行いません。

## 一覧の使い方

- 現在Lv1の艦は集計時に先に除外します。入力総数には含め、最高段階の除外数とは別に表示します。
- 「艦娘検索」に現在の艦名の一部を入力すると、該当する艦の全候補を表示します。空欄に戻すと絞り込みを解除できます。
- 列見出しをクリックすると昇順、同じ見出しをもう一度クリックすると降順になります。Lvが不明の行はどちらの順でも末尾に表示します。

## 判定と保守

[七四式の公開ソース](https://github.com/andanteyk/ElectronicObserver/tree/master/ElectronicObserver) の以下を参照しました。別版・仕様変更時はこれらの出力箇所を再確認してください。

- Window/FormShipGroup.cs の ShipCSVHeaderData と出力順。先頭5列は固有ID、艦種、艦名、艦船ID、Lvです。固有IDは個体、艦船IDは形態を表します。汎用CSVの引用符内カンマには対応しません。
- Observer/APIObserver.cs の SaveResponse と Observer/kcsapi/api_start2/getData.cs、Data/ShipDataMaster.cs。`api_mst_ship` の `api_aftershipid` を改造先、`api_afterlv` を必要Lvとして使います。`api_mst_shipupgrade` は経路にも必要Lvにも使用しません。
- remodel.html 内の read がファイルと文字コード、analyze が判定、show が表示を担当します。相互到達できる形態を同段階とみなし、外へ出られない段階への初回到達を最高とします。そこにいる艦は改造先未実装を含め除外します。古いマスターの欠落は検出できない場合があります。
- 最終Lvは最後の改造条件、到達Lvは経路全体の最大値です。例として80→60なら最終60、到達80です。途中に必要Lvが正の整数でない改造がある場合や、艦船IDがマスターにない場合は到達Lvと残りLvを「?」とし、要確認と表示します。Lv達成だけでは除外しません。アイテムなどの判定は対象外です。

## 履歴の復元と次の変更

展開したフォルダーで Git for Windows の PowerShell から実行します。履歴を含む作業ツリーが新しい remodel フォルダーにできます。

```powershell
git clone -b main ./remodel.bundle remodel
cd remodel
git remote remove origin
git status --short --branch
git log --oneline
```

origin はローカルのbundleへの参照です。削除後も履歴は残ります。以後はこの作業ツリーで編集します。実データをコミットしないよう .gitignore は許可リスト方式です。新規ソースを追加するときは個別に許可してください。

## HTML版のテストと再配布

通常利用にPythonは不要です。自動テストには Python 3 と Playwright が必要です。以下の初回セットアップは開発環境でパッケージを取得します。Chromium導入済みなら環境変数 CHROMIUM_PATH に実行ファイルのパスを指定してブラウザーの導入を省けます。

```powershell
py -m pip install playwright
py -m playwright install chromium
$env:PYTHONIOENCODING = "utf-8"
py tests/test_synthetic.py
```

テストはHTML内の架空例で循環、複数所持、条件不明、登録なし、残りLvを確認し、合成入力をファイル選択欄に渡して必要Lvと改造段階の区別、Lv1除外、検索、ソート、文字コード、閲覧用CSVの拒否を検証します。実データは使いません。仕様変更時は合成例を更新し、テスト後に差分を確認してコミットしてください。

```powershell
git add -- remodel.html README.md tests/test_synthetic.py .gitignore
git diff --cached
git commit -m "変更内容を記入"
git bundle create ../remodel-next.bundle main
git bundle verify ../remodel-next.bundle
```

本体・文書・合成テストは [0BSD](https://spdx.org/licenses/0BSD.html) です。複製、改変、配布は自由で無保証です。外部コードや実ゲームデータは同梱しません。入力データの権利は各権利者に帰属します。

## 必要Lvの判定修正

旧版では同じ改造先の api_afterlv と api_upgrade_level が異なると「?」になりました。現行版では、例えば api_afterlv が20、api_upgrade_level が1なら必要Lvは20です。元のJSONとCSVをそのまま選び直してください。

## 旧版 v1.1.0 への更新（履歴）

単体版は remodel-v1.1.0.html を開き、見出しの版を確認し、元のJSONとCSVを選び直します。入力の編集は不要です。

初版の履歴を復元済みなら、新しいZIPを別フォルダーに展開し、既存の remodel フォルダーで次を実行します。パスは展開先に合わせます。main 以外、未保存の変更あり、または履歴が分岐した場合は上書きせずに差分を確認します。

```powershell
git status -sb
git fetch ../remodel-v1.1.0/remodel.bundle main
git merge --ff-only FETCH_HEAD
```

[公開マスター例](https://github.com/kcwiki/kancolle-data/blob/master/api/api_start2.json)では api_mst_shipupgrade の392行中109行で api_current_ship_id と api_upgrade_level がともに0でした。初版で同じエラーを再現しました。個別の実ファイルで同じ原因とは限りません。七四式の ShipDataMaster.cs は api_aftershipid を文字列から整数に変換し、getData.cs は改造元・先・Lvを整数として扱います。

v1.1.0 では改造先が正の整数で、改造元とLvがともに0または未設定（空白、空文字、null、欠落）の行は経路を作らず件数だけ表示します。正の整数は数値と数字列に対応します。異常な改造先は要確認の経路に残し、改造元が判別できない異常行は暫定結果の警告を表示します。再発時は「マスター診断」の項目・型・件数だけをお知らせください。画面全体、ファイル名、JSON・CSVの共有は不要です。公開例は同梱していません。
