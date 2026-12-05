# PDF to PNG 変換ツール

## 概要
PDFファイルをページごとにPNG画像へ変換するPythonスクリプトです。

## 必要な環境
- Python 3.11以降（`pillow==13.0.0` の要件）
- **Windows の場合**
  - [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases/)
  - `.env` ファイル（Popplerのパス設定用）
- **Linux の場合**
  - `poppler-utils`（例：`sudo apt install poppler-utils`）※ `.env` ファイルは不要です

## インストール
1. 必要なPythonパッケージをインストールします。
   ```sh
   python -m pip install -r requirements.txt
   ```
2. （Windows の場合）Popplerをダウンロードし、任意の場所に解凍します。
   - [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases/) をダウンロードして解凍（例：`poppler-26.09.0\`）
3. （Windows の場合）環境変数ファイルを作成します。
   ```sh
   cp .env.sample .env
   ```
   `.env` ファイルを開き、`POPPLER_BIN_PATH` に Poppler の `bin` ディレクトリのフルパスを設定してください。
   ```env
   POPPLER_BIN_PATH=C:\path\to\poppler-xx.xx.x\Library\bin
   ```

## 使い方
コマンドプロンプト、PowerShell、またはターミナルで以下のように実行します。

```sh
python main.py <PDFファイルパス> [-o 出力ディレクトリ] [--dpi DPI値] [-f フォーマット]
```

### オプション
- `<PDFファイルパス>`: 変換したいPDFファイルのパス（必須）
- `-o`, `--output_parent_dir`: 画像の出力先ディレクトリ（省略時は `output`）
- `--dpi`: 画像変換時のDPI（省略時は `300`）
- `-f`, `--format`: 出力画像フォーマット（`png`, `jpg`, `jpeg`, `webp`, `tiff`, `bmp`、省略時は `png`）

### 例
```sh
python main.py input/1.pdf -o output --dpi 200 -f jpg
```

## 出力
- 指定した出力ディレクトリ内に、PDFファイル名（拡張子なし）のサブディレクトリが作成され、各ページが `page_001.png`, `page_002.png`, ... のように保存されます（`-f` 指定時はその拡張子になります）。

## ファイル構成
```text
.
├── main.py              # メインスクリプト
├── README.md            # このファイル
├── requirements.txt     # Pythonパッケージ依存関係
├── .env.sample          # 環境変数設定ファイルのサンプル
├── .env                 # 環境変数設定ファイル（Windows向け・要作成）
├── input/               # 入力PDFファイル置き場
│   └── 1.pdf
└── output/              # 出力画像ファイル保存先
    └── 1/
        ├── page_001.png
        ├── page_002.png
        └── page_003.png
```

## 注意事項
- `.env` ファイルには環境依存の情報や機密情報が含まれる可能性があるため、Gitリポジトリにコミットしないでください。
- `.env.sample` ファイルを参考に、ご自身の環境に合わせて設定してください。
