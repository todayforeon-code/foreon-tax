"""배포한 보유세 계산기 주소로 고해상도 QR 코드(qr_code.png)를 만듭니다.

사용법:
    pip install qrcode pillow
    python generate_qr.py "https://내아이디.github.io/olpa-tax" "올림픽파크포레온"
"""
import sys
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFont

THEME_COLOR = "#0066FF"  # 계산기와 같은 테마색 (1 토스 블루)

# 한글 캡션용 글꼴 후보 (Windows · macOS · Linux)
FONT_CANDIDATES = [
    "C:/Windows/Fonts/malgunbd.ttf",
    "C:/Windows/Fonts/malgun.ttf",
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
    "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
]


def load_font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return None


def make_qr(url, name, out="qr_code.png"):
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=20, border=2)
    qr.add_data(url)
    qr.make(fit=True)
    code = qr.make_image(fill_color=THEME_COLOR, back_color="white").convert("RGB")

    font = load_font(44)
    if font is None:  # 한글 글꼴이 없으면 QR만 저장
        code.save(out)
        return out

    caption = f"{name} 보유세 계산기"
    pad, cap_h = 40, 110
    w, h = code.size
    canvas = Image.new("RGB", (w + pad * 2, h + pad * 2 + cap_h), "white")
    canvas.paste(code, (pad, pad))
    draw = ImageDraw.Draw(canvas)
    tw = draw.textlength(caption, font=font)
    draw.text(((canvas.width - tw) / 2, h + pad + 20), caption, fill="#0f1720", font=font)
    canvas.save(out)
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('사용법: python generate_qr.py "배포URL" "단지명"')
    url = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else "올림픽파크포레온"
    path = make_qr(url, name)
    print(f"✅ QR 코드 생성 완료: {Path(path).resolve()}")
    print(f"🌐 연결 주소: {url}")
