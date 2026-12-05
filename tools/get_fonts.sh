#!/bin/sh
# 書体の元ファイル（OFL）を Google Fonts の GitHub から取る。使い方：tools/get_fonts.sh /tmp/fonts
set -e
d="${1:-/tmp/fonts}"; mkdir -p "$d"; b=https://raw.githubusercontent.com/google/fonts/main/ofl
curl -fsSL -o "$d/ShipporiMinchoB1-Regular.ttf" "$b/shipporiminchob1/ShipporiMinchoB1-Regular.ttf"
curl -fsSL -o "$d/ZenKakuGothicNew-Regular.ttf" "$b/zenkakugothicnew/ZenKakuGothicNew-Regular.ttf"
curl -fsSL -o "$d/ZenKakuGothicNew-Bold.ttf" "$b/zenkakugothicnew/ZenKakuGothicNew-Bold.ttf"
ls -l "$d"
