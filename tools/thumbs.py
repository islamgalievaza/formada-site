#!/usr/bin/env python3
"""Уменьшенные копии фото (-800.jpg) для карточек сайта — делает недостающие перед каждой сборкой (зовёт tools/deploy.sh).
Без копии карточка статьи показывала пустую рамку со знаком вопроса (18.12.2026). Сайт и сам подставит исходник, если копии нет."""
import pathlib, shutil, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent / "public" / "images"
ff = shutil.which("ffmpeg") or str(pathlib.Path.home() / ".local/bin/ffmpeg")
made = 0
for d in ("zhurnal", "zal", "people"):
    for f in sorted((ROOT / d).glob("*.jpg")) if (ROOT / d).exists() else []:
        if f.stem.endswith("-800"): continue
        out = f.with_name(f"{f.stem}-800.jpg")
        if out.exists(): continue
        try:
            subprocess.run([ff, "-loglevel", "error", "-y", "-i", str(f), "-vf", "scale='min(800,iw)':-2", "-q:v", "4", str(out)], check=True)
            made += 1
        except Exception as e:
            print(f"копия не сделана: {f.name}: {e}", file=sys.stderr)
print(f"копии фото 800: сделано {made}")
