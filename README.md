# 割り勘＆ドル変換ツール
## 概要
日本円での金額を入力すると、指定した人数1当たりの金額と固定レートでの米ドル換算して表示するCUIツールです。\
-為替レート：USD_RATE = 150\
-端数処理：小数点が出た場合は四捨五入する\

## 実行方法
前提：Python3がインストールされていること（追加パッケージ不要）\
1　リポジトリを取得する（2回目以降は最進化）\
git clone　https://github.com/T126019/presentation_zyousisuzikkenn.git\
cd presentation_zyousisuzikkenn\
git pull origin main\

2　プログラムを実行する\
python3 presentation.py\

3　画面の案内に従って「値段（円）」と「人数」を入力する\
###実行例\
値段（円を入力してください）:\
何人で割りますか：\

1人当たり：1500円\
ドル換算:$20\

##担当表\
メンバー　担当機能　　　　　　　関数名　　　　ブランチ　　　　　　　reviewer\
坂上心優　金額の入力・検証　　　input_yen()  feature-input-yen      小林千咲\
小橋大悟　割り勘計算　　　　　　split_yen()  feature_split-yen      坂上心優\
小林千咲　ドル換算（固定レート）yen_to_usd() feature-yen-to-usd     小橋大吾\

# 進め方(後で消します)
まずAを進めてmergeするのでそれを確認してB、Cを進めてください\
1/8の授業後集まって確認してからB、Cをmergeします\
それまでにB、Cを担当する人は完成させておいてください\
