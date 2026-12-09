# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"C:\Users\Y\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.skills\html\scripts")
from shot import open_page

PATH = r"C:\Users\Y\Desktop\个人简历网站资料\作品集网站-Fuel风格\刘乐作品集.html"
EXPECT = {"bieshu": 13, "shihao": 29, "dianjing": 17, "zuidonghu": 11, "chashi": 7}
with open_page(PATH, width=1440, height=900) as pg:
    pg.wait_for_timeout(3200)  # 等预加载结束
    for slug, n in EXPECT.items():
        pg.evaluate(f'document.querySelector(\'.g-item[data-project="{slug}"]\').click()')
        pg.wait_for_timeout(900)
        got = pg.evaluate('document.querySelectorAll("#mBody .m-imgs img").length')
        title = pg.evaluate('document.querySelector("#mBody .m-title")?.textContent')
        visible = pg.evaluate('getComputedStyle(document.querySelector("#modal")).display')
        print(slug, "expect", n, "got", got, "modal", visible, "title", title, "OK" if got == n and visible == "block" else "FAIL")
        pg.evaluate('document.querySelector("#mClose").click()')
        pg.wait_for_timeout(700)
    # 堆叠卡点击也验证一次
    pg.evaluate('document.querySelector(\'.stack-card[data-project="baokemeng"]\').click()')
    pg.wait_for_timeout(900)
    print("stack baokemeng got", pg.evaluate('document.querySelectorAll("#mBody .m-imgs img").length'))
    print("errors:", pg.errors)