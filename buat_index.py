#!/usr/bin/env python3
"""Buat index.html lengkap dari file Perfusion Calculator asli.

Pemakaian:  python buat_index.py file_asli.html
Hasil:      index.html (di folder yang sama)
"""
import re, sys

src = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(src, encoding="utf-8").read()

HEADER = r'''<header class="bg-[#0F172A] text-white"><div class="max-w-7xl mx-auto px-4 py-2.5 flex items-center justify-between gap-3">
 <div class="flex items-center gap-3 min-w-0">
  <span class="flex-none bg-white rounded-lg px-2 py-1 shadow-sm"><img src="logo-rsua.png" alt="Logo UNAIR Rumah Sakit" class="h-8 sm:h-10 w-auto block"></span>
  <span class="hidden sm:block w-px self-stretch bg-slate-600 my-1"></span>
  <div class="min-w-0">
   <p class="text-[10px] sm:text-xs font-bold uppercase tracking-widest text-teal-300 leading-tight">Instalasi Anestesi</p>
   <a href="#" class="block text-lg sm:text-2xl font-extrabold leading-tight truncate">Perfusion Calculator</a>
   <p class="hidden sm:block text-xs text-slate-300">Alat bantu hitung perfusi klinis · 17 modul otomatis</p>
  </div>
 </div>
 <div class="flex items-center gap-2"><span id="hbadge" class="hidden md:inline-block text-xs bg-slate-800 border border-slate-700 rounded-lg px-3 py-1.5 text-teal-300 font-semibold"></span><button id="dk" class="rounded-lg bg-slate-800 border border-slate-600 px-3 text-xs font-bold min-h-[2.75rem]"></button></div>
</div></header>'''

KOP = r'''const kop=()=>`<div style="display:flex;align-items:center;gap:12px;border-bottom:3px double #000;padding-bottom:6px;margin-bottom:8px"><img src="logo-rsua.png" alt="Logo UNAIR Rumah Sakit" style="height:44px;width:auto"><div style="line-height:1.25"><div style="font-size:15px;font-weight:800">Instalasi Anestesi</div><div style="font-size:11px">UNAIR Rumah Sakit</div></div></div>`;
'''

def once(text, old, new, name):
    n = text.count(old)
    if n != 1:
        sys.exit(f"GAGAL di '{name}': pola ditemukan {n}x (seharusnya 1x). File asli mungkin sudah berubah.")
    return text.replace(old, new)

s, n = re.subn(r'<header class="bg-\[#0F172A\] text-white">.*?</header>',
               lambda m: HEADER, s, count=1, flags=re.S)
if n != 1:
    sys.exit("GAGAL di 'header': blok <header> tidak ditemukan.")

s = once(s, "function printAll(ret){", KOP + "function printAll(ret){", "fungsi kop")
s = once(s, 'const html=`<h1 class="text-xl font-bold text-center">Perfusion Calculator · Ringkasan',
            'const html=`${kop()}<h1 class="text-xl font-bold text-center">Perfusion Calculator · Ringkasan', "kop ringkasan")
s = once(s, "$('#paper').innerHTML=`<h1 class=\"text-xl font-bold text-center\">Perfusion Calculator</h1>",
            "$('#paper').innerHTML=`${kop()}<h1 class=\"text-xl font-bold text-center\">Perfusion Calculator</h1>", "kop modul")
s = once(s, '${cv?`<div style="', "${cv?'':kop()}${cv?`<div style=\"", "kop lembar gabungan")

open("index.html", "w", encoding="utf-8").write(s)
print("Selesai: index.html dibuat. Letakkan logo-rsua.png di folder yang sama.")
