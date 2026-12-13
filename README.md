# 地上には戻れないだけで

人をどこへでも運べるのに、自分の行き先だけがない。

**[目次](https://lockcole6.github.io/chijou-niwa-modorenai-dakede/)** ／ **[第1話「どちらまで？」を読む](https://lockcole6.github.io/chijou-niwa-modorenai-dakede/episodes/01/)**

深夜の東京を走るタクシー運転手、戸川進。午前二時を過ぎると、決まって同じ場所へ向かう客がいる。

## 読み方

第1話は全8ページ。上から下へスクロールし、各ページは右上から読みます。ページ選択メニュー、左矢印キーで次のページ、右矢印キーで前のページに移動できます。[途中のページへのリンク](https://lockcole6.github.io/chijou-niwa-modorenai-dakede/episodes/01/#p4)も使えます。JavaScriptが無効でも本文を読めます。

## 画像

本文は1024×1536pxのまま白黒WebP（品質90、非可逆）に圧縮しました。8ページ合計で元の19,221,727バイトから2,095,830バイトへ89.1％削減。1ページ目は優先読み込み、残りは遅延読み込みです。目次には12,078バイトのサムネイルを使用しています。各ページの容量は [pages.json](pages.json) に記録しています。

## 更新

Python 3.10以降、Pillow、ImageMagick 7（WebP対応）が必要です。01.pngから08.pngまでの原稿を公開フォルダの外に置き、次の順で実行します。

```sh
python -m pip install Pillow
python scripts/build_images.py /path/to/png
python scripts/build_site.py
python scripts/check_site.py
python -m http.server 8000
```

GitHub Pagesで main ブランチのルートを公開しています。

## 制作

[賭けたら起きる。](https://github.com/lockcole6/kaketara-okiru) の閲覧画面を使用。[MangaAgentsStudio-A](https://github.com/potechitakusan/MangaAgentsStudio-A) の手順を参考に、作画と修正に画像生成AIを使用しています。
