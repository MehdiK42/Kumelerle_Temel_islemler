#%% PROJE 1
import json
import time


dosya = open("veriler.json", "r", encoding="utf-8")
veri = json.load(dosya)
dosya.close()


kume1 = set(veri["liste1"])
kume2 = set(veri["liste2"])

sonuclar = {}

# Birleşim
basla = time.time()
birlesim = list(kume1 | kume2)   
bitis = time.time()
sonuclar["birlesim"] = birlesim
sonuclar["birlesim_sure"] = bitis - basla

# Kesişim
basla = time.time()
kesisim = list(kume1 & kume2)
bitis = time.time()
sonuclar["kesisim"] = kesisim
sonuclar["kesisim_sure"] = bitis - basla

# Fark 
basla = time.time()
fark = list(kume2 - kume1)
bitis = time.time()
sonuclar["fark"] = fark
sonuclar["fark_sure"] = bitis - basla


cikis = open("sonuclar.json", "w", encoding="utf-8")
json.dump(sonuclar, cikis, ensure_ascii=False, indent=4)
cikis.close()






