# -*- coding: utf-8 -*-
"""向 HTML 注入画廊条目与项目详情数据"""
import json, os, html

BASE = r"C:\Users\Y\Desktop\个人简历网站资料\作品集网站-Fuel风格"
with open(os.path.join(BASE, "assets", "manifest.json"), encoding="utf-8") as f:
    M = json.load(f)

# slug: (显示名, 分类key, 分类名, 描述)
META = {
 "zuidonghu": ("醉东湖 · 大型餐饮", "canyin", "餐饮空间", "大型商业餐饮效果图项目。统筹大场景空间渲染、灯光氛围与人流动线视觉表达，协调多人分工，按期完成商业级效果图交付，获得甲方与设计方认可。"),
 "baokemeng": ("宝可梦主题全案", "canyin", "主题餐饮", "宝可梦效果图全案，负责视觉统筹与最终定稿。制定整体视觉表现方案，统筹团队出品、光影氛围与终稿品质，项目顺利落地。"),
 "shihao": ("世豪同创 · 厂房办公", "bangong", "办公空间", "千万级厂房办公效果图项目，主创把控与最终定稿。精准还原设计细节与材质质感，完善软装及空间氛围表现，覆盖门头、大堂、办公、会议、庭院与露台等完整空间序列。"),
 "bieshu": ("美式别墅", "sizhai", "高端私宅", "美式风格高端私宅。明亮通透的自然采光、护墙板线条与软装层次表现，注重空间尺度与材质还原。"),
 "chashi": ("茶室", "xiuxian", "休闲空间", "庭院式茶室空间。木构格栅、青砖与绿植光影交织，以克制的材质语言呈现东方禅意氛围。"),
 "dongbei": ("东北菜馆", "canyin", "餐饮空间", "中式围合包间，圆形吊顶灯膜与暖色灯光营造团圆餐桌氛围，木饰面与红色挂画点缀在地烟火气。"),
 "zhongjian": ("中建 · 会议空间", "bangong", "办公空间", "地产配套会议空间。庄重秩序感的长桌布局与红色文化墙表现，把控大空间的灯光均匀度与材质细节。"),
 "jianshen": ("健身房", "xiuxian", "运动空间", "红黑撞色的力量训练区，裸露工业顶面与线性灯光塑造动感氛围，器械布局与动线清晰表达。"),
 "huachuang": ("华创天盛", "bangong", "办公空间", "企业办公前厅与走廊。品牌橙色视觉贯穿空间导视，玻璃隔断与开放工位呈现高效透明的办公氛围。"),
 "taiqiu": ("台球厅", "xiuxian", "运动空间", "极简灰调台球空间。线性灯光、石材墙面与深色木饰面的克制表达，让球桌成为空间主角。"),
 "shanye": ("山野优选", "lingshou", "零售门店", "社区生鲜门店门头与内场。绿色品牌识别、货架陈列与灯光色温的细致把控，传递新鲜与亲和。"),
 "lvshi": ("律师事务所", "bangong", "办公空间", "律所接待与办公区。木饰面、书架墙与暖光营造专业、可信赖的空间气质。"),
 "kuaishan": ("快闪展厅", "qita", "展陈空间", "科技品牌快闪展厅。蓝白基调、发光灯膜与多媒体展项构建未来感展陈叙事。"),
 "moyizi": ("摩亿姿女装店", "lingshou", "零售门店", "女装零售空间。米色基调与曲线陈列道具，柔和灯光下呈现织物质感与逛店动线。"),
 "pulati": ("普拉提馆", "xiuxian", "运动空间", "普拉提训练空间。木色与留白构建安静专注的运动氛围，器械区与训练区层次分明。"),
 "yulin": ("榆林好礼", "lingshou", "零售门店", "城市文创好礼集合店。深色基调、阶梯式陈列与花艺点缀，讲述在地物产的当代表达。"),
 "hanbao": ("汉堡店", "canyin", "餐饮空间", "手作汉堡门店。美式复古招牌、红白配色与街头烟火气，小尺度空间的高识别度表达。"),
 "aidefu": ("爱德福 · 办公接待", "bangong", "办公空间", "新中式办公接待区。木格栅、山水挂画与对称布局，呈现东方秩序感与商务温度。"),
 "dianjing": ("电竞酒店", "qita", "酒店空间", "电竞主题客房。二次元视觉墙绘、竞技设备与氛围灯光的一体化表现，年轻化的住宿体验。"),
 "shengsifan": ("盛思梵美容馆", "qita", "美业空间", "曲线吊顶与粉调灯光，拱形元素与柔和材质构建治愈感的美容空间氛围。"),
 "zhijin": ("知瑾", "lingshou", "零售门店", "木质货架与暖光陈列，安静精致的零售空间质感，材质与灯光的细腻还原。"),
 "zuliao": ("足疗店", "xiuxian", "休闲空间", "休闲会所前厅。蓝色水幕光墙、大理石前台与艺术吊灯，戏剧张力与松弛感并存。"),
}
ORDER = ["zuidonghu","baokemeng","shihao","bieshu","chashi","zuidonghu"]  # placeholder
ORDER = ["zuidonghu","baokemeng","shihao","bieshu","chashi","dongbei","zhongjian",
         "jianshen","huachuang","taiqiu","shanye","lvshi","kuaishan","moyizi",
         "pulati","yulin","hanbao","aidefu","dianjing","shengsifan","zhijin","zuliao"]

gallery, data = [], []
for i, slug in enumerate(ORDER, 1):
    name, cat, catname, desc = META[slug]
    imgs = M[slug]["images"]
    cover = imgs[0]["file"]
    gallery.append(
        f'      <div class="g-item" data-cat="{cat}" data-project="{slug}" data-cursor="view">\n'
        f'        <div class="gi-img"><img src="{cover}" alt="{html.escape(name)}" loading="lazy"></div>\n'
        f'        <div class="gi-cap"><h3>{html.escape(name)}</h3><span class="cat">{catname} / {i:02d}</span></div>\n'
        f'      </div>')
    imgs_html = "\n".join(
        f'      <img src="{im["file"]}" alt="{html.escape(name)} 效果图 {j}" loading="lazy">'
        for j, im in enumerate(imgs, 1))
    data.append(
        f'  <article data-project="{slug}">\n'
        f'    <span class="m-cat">{catname} / {i:02d} — {len(imgs)} 张</span>\n'
        f'    <h3 class="m-title">{html.escape(name)}</h3>\n'
        f'    <p class="m-desc">{html.escape(desc)}</p>\n'
        f'    <div class="m-imgs">\n{imgs_html}\n    </div>\n'
        f'    <div class="m-meta"><span>设计表现：刘乐</span><span>工具：3ds Max / Corona / V-Ray</span><span>© 2026 LIU LE</span></div>\n'
        f'  </article>')

path = os.path.join(BASE, "刘乐作品集.html")
with open(path, encoding="utf-8") as f:
    src = f.read()
import re
src, n1 = re.subn(r'(<div class="g-grid" id="gGrid">).*?(\n    </div>)',
                  lambda m: m.group(1) + "\n" + "\n".join(gallery) + m.group(2), src, count=1, flags=re.S)
src, n2 = re.subn(r'(<div id="projectData">).*?(\n</div>)',
                  lambda m: m.group(1) + "\n" + "\n".join(data) + m.group(2), src, count=1, flags=re.S)
assert n1 == 1 and n2 == 1, (n1, n2)
with open(path, "w", encoding="utf-8") as f:
    f.write(src)
print("injected:", len(gallery), "gallery items,", len(data), "project articles")
print("html size KB:", round(os.path.getsize(path)/1024, 1))