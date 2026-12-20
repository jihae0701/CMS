# -*- coding: utf-8 -*-
"""CMStory 앞표지의 C 고리 그림을 처음부터 새로 그림(바탕 그림만, 글씨·세로선·로고 없음) (2026-12-20).
python cmstory_ring.py <출력.png> <색 #RRGGBB> [배율=2]
- 사용자: '원 그림을 아예 처음부터 네가 고화질로 그리는 것 어때' + '기본 그림을 따로 그려놓고'.
- 원래 고리(미적분 Ⅰ 표지 그림)는 기울어진 고리 수백 개를 C자 길을 따라 늘어놓은 입체 철사 그림:
  끝에서는 고리가 정면(동그라미), 몸통에서는 옆으로 기울어 타원. 이를 그대로 본떠 그림.
  · C자 길: 가운데 (1391, 1100)(2000px 기준), 각도 90.6°(위 끝) → 360.7°(오른쪽 끝) 시계 반대 방향, 반지름은 원래 그림에서 잰 고리 안·바깥 둘레의 가운데
    (100° 475.8, 180° 458.5, 270° 462.6, 340° 456.5 …, 매끄럽게 이음).
  · 고리: 반지름 ρ 187.6(원래 그림 고리 폭의 반), 길 방향 반지름 = ρ × k, k = 몸통 0.85 → 양 끝 1(끝에서 길 거리 100px 길이로 지수적으로).
  · 고리 300개, 선은 겹칠수록 진해지게(덮임 = 1 − e^(−0.41 × 선 길이 밀도)), 원래 그림과 띠별 진하기를 맞춤
    (아래 몸통 안→밖 15.7·10.2·9.6·12.4% ↔ 새 그림 15.5·10.5·9.6·11.6%).
- 고화질: 4000px(배율 2)에서 선을 직접 그림(선 굵기는 원래와 같은 2000px 기준 약 1px).
"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.interpolate import PchipInterpolator


def render(S=2, N=300, kmid=0.85, L=100.0, alpha=0.41, sigma=0.3, col=(243, 123, 15), size=2000, rho=187.6, kend=1.0, org=(0.0, 0.0)):
    """org: 그림 왼쪽 위 모서리의 2000px 기준 좌표(뒷표지처럼 고리 둘레를 넉넉히 따로 그릴 때)."""
    cx, cy = 1391.0, 1100.0
    P0, P1 = 90.6, 360.7
    pts = [(90.6, 478), (100, 475.8), (110, 474.6), (180, 458.5), (250, 461.9), (270, 462.6), (290, 461.9),
           (310, 459.4), (330, 456.6), (340, 456.5), (360.7, 463)]
    Rf = PchipInterpolator([p[0] for p in pts], [p[1] for p in pts])
    Hs = size * S
    acc = np.zeros((Hs + 2, Hs + 2))
    arc = np.deg2rad(P1 - P0) * 465
    for ph in np.linspace(P0, P1, N):
        d = min(ph - P0, P1 - ph) / (P1 - P0) * arc
        k = kmid + (kend - kmid) * np.exp(-d / L)
        R = float(Rf(ph)); a = np.deg2rad(ph)
        c = np.array([cx + R * np.cos(a), cy - R * np.sin(a)])
        er = np.array([np.cos(a), -np.sin(a)]); et = np.array([-np.sin(a), -np.cos(a)])
        n = int(2 * np.pi * rho * S / 0.25) + 8
        t = np.linspace(0, 2 * np.pi, n, endpoint=False)
        p = (c[None, :] + rho * np.cos(t)[:, None] * er + k * rho * np.sin(t)[:, None] * et - np.array(org)[None, :]) * S
        seg = np.hypot(*(np.roll(p, -1, 0) - p).T)
        x, y = p[:, 0] - 0.5, p[:, 1] - 0.5
        x0 = np.floor(x).astype(int); y0 = np.floor(y).astype(int); fx = x - x0; fy = y - y0
        ok = (x0 >= 0) & (x0 < Hs) & (y0 >= 0) & (y0 < Hs)
        x0, y0, fx, fy, seg = x0[ok], y0[ok], fx[ok], fy[ok], seg[ok]
        for dx, dy, w in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
            np.add.at(acc, (y0 + dy, x0 + dx), w * seg)
    acc = ndi.gaussian_filter(acc[:Hs, :Hs], sigma * S)
    A = 1 - np.exp(-alpha * acc * S)        # 선 길이 밀도(px당)는 배율에 반비례 → S를 곱해 같은 진하기
    return A


if __name__ == "__main__":
    out, hexcol = sys.argv[1], sys.argv[2].lstrip("#")
    S = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    col = tuple(int(hexcol[i:i + 2], 16) for i in (0, 2, 4))
    A = render(S=S, col=col)
    img = 255 - A[..., None] * (255 - np.array(col, float))
    Image.fromarray(img.round().clip(0, 255).astype(np.uint8)).save(out, optimize=True)
    print("→", out, A.shape, "색", col)
