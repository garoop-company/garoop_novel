"""従来のコマンドで、garoop-data の共通テンプレートから共有画像を作る。
macOS で garoop-data の npm ci 実行後、python3 -I scripts/make-og-images.py [設定JSON] [出力先]。
"""
import os
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
data = Path(os.environ.get("GAROOP_DATA", here.parents[1] / "garoop-data" / "public"))
renderer = data.parent / "scripts" / "make-og-images.mjs"
args = sys.argv[1:] or [str(here / "og-images.json")]
os.execvp("node", ["node", str(renderer), *args])
