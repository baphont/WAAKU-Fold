# WAAKU Fold · WAAKU 方折體

[![WAAKU Fold SemiBold · 方折體、简体中文、カタカナ、한글](specimen.png)](https://waaku.jc-factory.net/)

**[JC.WAAKU 首頁 · Live preview](https://waaku.jc-factory.net/)**　·　[字體試打 · Type tester](https://waaku.jc-factory.net/fonts/)　·　[OFL 1.1](OFL.txt)

WAAKU 方折體是 JC.WAAKU 製作的開源字型。平頂的 A、收細的 W 中段與 U 底部的兩個切角，適合用在介面標題、數字標示和多語短句。歡迎在個人與商業作品中使用。

WAAKU Fold is a multilingual display face by JC.WAAKU. A flat-topped A, lighter inner strokes on W and a chamfered U give the Latin capitals a distinctive rhythm alongside CJK text.

## 下載 · Downloads

**SemiBold 600 · v0.225**　[桌面版 TTF](https://github.com/baphont/WAAKU-Fold/raw/refs/heads/main/WAAKUFold-SemiBold.ttf)　·　[網頁版 WOFF2](https://github.com/baphont/WAAKU-Fold/raw/refs/heads/main/WAAKUFold-SemiBold.woff2)

安裝 TTF 後，在軟體搜尋 **WAAKU Fold** 或 **WAAKU 方折體**。舊文件若使用 JC Four B 600，請手動改選新字型。0.225 讓大寫 S 與數字 5 在型號和小字中更容易辨認。S 採用斜中筆與左下切角，5 保留平頂和水平中筆。全形 Ｓ、５ 同步更新，所有字寬與字距保持不變。

[![WAAKU Fold mixed-case samples](lowercase.png)](https://waaku.jc-factory.net/)

Version 0.225 distinguishes capital S from the digit 5 in model numbers and short labels. S has a diagonal spine and a cut lower terminal. The 5 has a flat top and a horizontal middle stroke. Fullwidth Ｓ and ５ follow the same design. Advance widths and kerning are unchanged.

The font covers 35,879 Unicode code points and contains 51,721 glyphs, including Traditional and Simplified Chinese, Bopomofo, Japanese, Korean and Latin. Traditional Chinese is the default for shared Han characters. Set the text language to select regional forms in applications that support OpenType `locl`.

```css
@font-face {
  font-family: "WAAKU Fold";
  src: url("./WAAKUFold-SemiBold.woff2") format("woff2");
  font-style: normal;
  font-weight: 600;
  font-display: swap;
}
.title {
  font-family: "WAAKU Fold", sans-serif;
  font-weight: 600;
}
```

```html
<h1 class="title" lang="zh-Hant">方折體　ㄓㄨˋ ㄧㄣ</h1>
<p class="title" lang="zh-Hans">简体中文</p>
<p class="title" lang="ja">日本語のデザイン</p>
<p class="title" lang="ko">한글 디자인</p>
```

## 從原始檔建置 · Build from source

原始資料已包含完整輪廓與排版表，可離線重新建置。使用 Python 3.11，在此目錄執行下列指令。輸出位於 `build/`。

The editable master includes the final outlines and OpenType layout data. You can rebuild both fonts without downloading any additional typefaces.

```sh
python -m pip install -r requirements.txt
python build.py
python release.py build
```

- [layout.ttx](layout.ttx) contains glyph order, names, Unicode mappings, metrics, kerning and localized substitutions in fontTools XML.
- [release.json](release.json) lists the version, pinned URLs, byte counts and SHA-256 hashes of the TTF, WOFF2 and license. The optional final command regenerates this file in the build directory. For a release, update the version in layout.ttx first. Use the manifest at build time and bundle the verified font for offline use.
- [outlines.jsonl.xz](outlines.jsonl.xz) contains one JSON record per glyph. To edit, decompress it to `outlines.jsonl` next to [build.py](build.py). The builder uses that file when present. Each contour is a series of `[x, y, on_curve]` points. A component uses `[glyph_name, x_offset, y_offset, flags]`.
- 修改前可用以下指令解壓字形。第三個數字為 1 時是輪廓上的點，0 代表二次曲線控制點。修改字寬時請同步調整 `layout.ttx` 中的 `hmtx`。

```sh
python -c "import lzma, pathlib; p=pathlib.Path('outlines.jsonl.xz'); p.with_suffix('').write_bytes(lzma.decompress(p.read_bytes()))"
```

## 授權與來源 · License and credits

字型採 [SIL Open Font License 1.1](OFL.txt)，可商用、嵌入、修改與再散布。請保留版權及授權文字，衍生字型須沿用 OFL，也請遵守保留名稱限制。字型本身不得單獨販售。

The CJK outlines are modified from [Noto Sans CJK](https://github.com/notofonts/noto-cjk) via [TC](https://github.com/google/fonts/tree/main/ofl/notosanstc), [SC](https://github.com/google/fonts/tree/main/ofl/notosanssc), [JP](https://github.com/google/fonts/tree/main/ofl/notosansjp) and [KR](https://github.com/google/fonts/tree/main/ofl/notosanskr). JC.WAAKU adapted the outlines, cuts, regional forms and metrics and developed the Latin design from its JC Display drawings. Copyright notices and the upstream reserved name are included in [OFL.txt](OFL.txt).

## 回報字形 · Report a glyph

尚未逐字完成目視校對。若發現缺字或字形異常，請在 [Issues](https://github.com/baphont/WAAKU-Fold/issues) 附上實際文字、所選語言、軟體名稱與截圖。Please include the text, language, application and a screenshot when reporting a rendering issue.
