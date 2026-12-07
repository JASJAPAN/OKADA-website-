# -*- coding: utf-8 -*-
"""炭炉庵だより「炭炉庵の毎日」。店の記録（diary_data.txt）をもとに、1日1本ずつ足していくスタッフの日記。
書き方の決まりは DIARY_GUIDE.md。新しい記事は DIARY の先頭に足す（新しい順）。
- slug は hibi-YYYYMMDD（公開日）。date は公開日、src は元にした営業日。
- img は img/ にある写真の名前。body は ("p", 文) と ("h2", 見出し)。
- links は (ページ, 見出しのid, 文字) の組。ページは top / course / room / blog。
"""

DIARY = []
