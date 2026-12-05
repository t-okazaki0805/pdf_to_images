# ===== 標準ライブラリ =====
import os
import argparse
import platform
from pathlib import Path

# ===== サードパーティライブラリ =====
from dotenv import load_dotenv
from pdf2image import convert_from_path
from PIL import Image

# ===== グローバル定数 =====
PIL_MAX_IMAGE_PIXELS = 1000000000
DEFAULT_DPI = 300
DEFAULT_OUTPUT_BASE_DIR = "output"
DEFAULT_OUTPUT_FORMAT = "png"
SUPPORTED_FORMATS = {
    "png": "PNG",
    "jpg": "JPEG",
    "jpeg": "JPEG",
    "webp": "WEBP",
    "tiff": "TIFF",
    "bmp": "BMP",
}

# ===== 実行環境設定 =====
def configure_pillow():
    """Pillowの画像サイズ制限を拡張"""
    Image.MAX_IMAGE_PIXELS = PIL_MAX_IMAGE_PIXELS

def configure_poppler_path():
    """Windows環境でPopplerのパスをPATHに追加"""
    if platform.system() == "Windows":
        os.environ['PATH'] += os.pathsep + os.environ.get("POPPLER_BIN_PATH")

def configure_runtime():
    """環境変数と依存ライブラリの初期設定を行う"""
    load_dotenv()
    configure_pillow()
    configure_poppler_path()

# ===== PDF→画像変換クラス =====
class PDFToImageConverter:
    def __init__(self, dpi=DEFAULT_DPI, output_format=DEFAULT_OUTPUT_FORMAT):
        normalized_format = output_format.lower()
        if normalized_format not in SUPPORTED_FORMATS:
            raise ValueError(f"Unsupported output format: {output_format}")
        self.dpi = dpi
        self.output_format = normalized_format

    def _convert_pdf_to_images(self, pdf_path):
        """PDFをPIL画像リストに変換"""
        return convert_from_path(pdf_path, dpi=self.dpi, fmt="png")

    def _build_pdf_output_dir(self, pdf_path, output_base_dir):
        """PDFファイル名に基づく出力先ディレクトリパスを生成"""
        return Path(output_base_dir) / Path(pdf_path).stem

    def _prepare_image_for_format(self, page_image, pillow_format):
        """出力フォーマットに合わせて画像のカラーモードを調整"""
        if pillow_format == "JPEG" and page_image.mode != "RGB":
            return page_image.convert("RGB")
        return page_image

    def _save_page_image(self, page_image, output_dir, page_number, page_digits):
        """1ページ分の画像を指定フォーマットで保存"""
        pillow_format = SUPPORTED_FORMATS[self.output_format]
        prepared_image = self._prepare_image_for_format(page_image, pillow_format)
        output_image_path = output_dir / f"page_{page_number:0{page_digits}d}.{self.output_format}"
        prepared_image.save(output_image_path, format=pillow_format)

    def _save_page_images(self, page_images, output_dir):
        """画像リストを指定フォーマットで保存"""
        output_dir.mkdir(parents=True, exist_ok=True)
        page_digits = max(3, len(str(len(page_images))))
        for page_number, page_image in enumerate(page_images, start=1):
            self._save_page_image(page_image, output_dir, page_number, page_digits)

    def convert(self, pdf_path, output_base_dir):
        """PDFをページごとに画像として保存"""
        page_images = self._convert_pdf_to_images(pdf_path)
        pdf_output_dir = self._build_pdf_output_dir(pdf_path, output_base_dir)
        self._save_page_images(page_images, pdf_output_dir)

# ===== コマンドライン引数パース =====
def parse_cli_args():
    parser = argparse.ArgumentParser(description='PDFを画像に変換するプログラム')
    parser.add_argument('pdf_path', metavar='input_pdf_path', help='入力PDFファイル名')
    parser.add_argument('-o', '--output_parent_dir', dest='output_base_dir', default=DEFAULT_OUTPUT_BASE_DIR, help='出力ディレクトリ')
    parser.add_argument('--dpi', type=int, default=DEFAULT_DPI, help='DPI設定')
    parser.add_argument(
        '-f', '--format',
        dest='output_format',
        type=str.lower,
        choices=SUPPORTED_FORMATS.keys(),
        default=DEFAULT_OUTPUT_FORMAT,
        help='出力画像フォーマット',
    )
    return parser.parse_args()

# ===== メイン処理 =====
def main(pdf_path, output_base_dir, dpi, output_format=DEFAULT_OUTPUT_FORMAT):
    configure_runtime()
    converter = PDFToImageConverter(dpi=dpi, output_format=output_format)
    converter.convert(pdf_path, output_base_dir)

if __name__ == "__main__":
    cli_args = parse_cli_args()
    main(
        cli_args.pdf_path,
        cli_args.output_base_dir,
        dpi=cli_args.dpi,
        output_format=cli_args.output_format,
    )
