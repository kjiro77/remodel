# 改造までの航程

七四式電子観測儀の既存出力で、最高改造までの残りLvを調べます。配布用本体とソースは同じ remodel.html です。ビルドやサーバーは不要です。

## Windowsで使う

1. ZIPを展開し、remodel.html を Edge または Chrome で開きます。「架空データで動作確認」で入力6隻、除外2隻になることを確認できます。
2. 七四式の保存先にある最新の …S@api_start2@getData.json を選びます。ない場合は七四式の「通信内容を保存する」で Response のみを一時的に有効にし、通常起動後に設定を戻します。Request は不要です。ほかの応答に個人情報が含まれることがあります。保存先はリポジトリや共有フォルダーの外にしてください。
3. 艦船グループで全所持艦を表示し、CSV出力で「データ用」「全て出力」を選びます。保存したCSVを選ぶと集計します。表示対象が絞られていると、その艦だけになります。
4. 育成・改造後はCSVを再出力します。改造追加などゲーム更新後はマスターも取り直します。同名ファイルを再読込するときはページを再読み込みして両方選びます。

入力は読み取り専用です。通信、認証、ゲーム操作、入力の永続保存は行いません。実艦隊とWindows実機では未検証です。

## 判定と保守

[七四式の公開ソース](https://github.com/andanteyk/ElectronicObserver/tree/master/ElectronicObserver) の以下を参照しました。別版・仕様変更時はこれらの出力箇所を再確認してください。

- Window/FormShipGroup.cs の ShipCSVHeaderData と出力順。先頭5列は固有ID、艦種、艦名、艦船ID、Lvです。固有IDは個体、艦船IDは形態を表します。汎用CSVの引用符内カンマには対応しません。
- Observer/APIObserver.cs の SaveResponse と Observer/kcsapi/api_start2/getData.cs、Data/ShipDataMaster.cs。api_mst_ship の api_aftershipid と api_afterlv、api_mst_shipupgrade の api_current_ship_id から api_id への api_upgrade_level を統合します。
- remodel.html 内の read がファイルと文字コード、analyze が判定、show が表示を担当します。相互到達できる形態を同段階とみなし、外へ出られない段階への初回到達を最高とします。そこにいる艦は改造先未実装を含め除外します。古いマスターの欠落は検出できない場合があります。
- 分岐は経路ごとに表示します。最終Lvは最後の辺、到達Lvは経路全体の最大値です。例として80→60なら最終60、到達80です。条件の正値が不一致、または正値がないときは不明です。Lv達成だけでは除外しません。アイテムなどの判定は対象外です。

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

## テストと再配布

通常利用にPythonは不要です。自動テストには Python 3 と Playwright が必要です。以下の初回セットアップは開発環境でパッケージを取得します。Chromium導入済みなら環境変数 CHROMIUM_PATH に実行ファイルのパスを指定してブラウザーの導入を省けます。

```powershell
py -m pip install playwright
py -m playwright install chromium
py tests/test_synthetic.py
```

テストはHTML内の架空例で分岐、循環、複数所持、条件不明、登録なし、残りLvを確認し、合成入力をファイル選択欄に渡して文字コードと閲覧用CSVの拒否を検証します。実データは使いません。仕様変更時は合成例を更新し、テスト後に差分を確認してコミットしてください。

```powershell
git add -- remodel.html README.md tests/test_synthetic.py .gitignore
git diff --cached
git commit -m "変更内容を記入"
git bundle create ../remodel-next.bundle main
git bundle verify ../remodel-next.bundle
```

本体・文書・合成テストは [0BSD](https://spdx.org/licenses/0BSD.html) です。複製、改変、配布は自由で無保証です。外部コードや実ゲームデータは同梱しません。入力データの権利は各権利者に帰属します。
