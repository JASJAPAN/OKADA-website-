# -*- coding: utf-8 -*-
"""四季家のスタッフ日記「白いお部屋から」。店の記録（diary_data.txt）をもとに、1日1本ずつ足していく。
書き方の決まりは DIARY_GUIDE.md。新しい記事は DIARY の先頭に足す（新しい順）。
- slug は hibi-YYYYMMDD（公開日）。date は公開日、src は元にした営業日。
- body は ("p", 文) と ("h2", 見出し)。links は (パス, 文字)。
"""

DIARY = []
