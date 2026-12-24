"""High-quality pictures and emoji for the app, embedded (no external links — works in China).
Sources (npm, installed in this folder:  npm install):
  Microsoft Fluent Emoji Flat (MIT)        @iconify-json/fluent-emoji-flat
  Twemoji (CC BY 4.0) — only for flags     @iconify-json/twemoji
What it does:
  1. Writes the emoji SVGs the app uses into src/vendor/icons.js (between /*EMOJI-START*/ and /*EMOJI-END*/).
     svgPic(key) then shows the emoji instead of the old flat drawing; emo(name) draws a UI emoji.
  2. Gives a picture (field "ic") to words in src/data/*.json that have none, using WORD_PIC below.
Run:  cd tools/data/emoji && npm install && python build_emoji.py   (then python build/build.py)"""
import json, os, re, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
NM = os.path.join(HERE, 'node_modules', '@iconify-json')
SETS = {s: json.load(open(os.path.join(NM, s, 'icons.json'), encoding='utf-8')) for s in ('fluent-emoji-flat', 'twemoji')}

# old picture key (field "ic" in data.json) -> emoji.  "tw:" = Twemoji (flags). Keys not listed keep their original drawing.
PIC = {
'you1':'index-pointing-at-the-viewer','good':'thumbs-up','wave':'waving-hand','horse':'horse','tiger':'tiger-face','goose':'goose','fish':'fish',
'grapes':'grapes','peach':'peach','cola':'cup-with-straw','choc':'chocolate-bar','olympic':'sports-medal','mango':'mango','sunrise':'sunrise',
'globe':'globe-showing-asia-australia','person':'person','me':'person-raising-hand','we':'people-hugging','man':'man','woman':'woman','teacher':'teacher',
'classroom':'school','ear':'ear','bell':'bell','pineapple':'pineapple','strawberry':'strawberry','apple':'red-apple','socks':'socks','trousers':'jeans',
'nametag':'name-badge','ask':'person-raising-hand','openbook':'open-book','n1':'keycap-1','n2':'keycap-2','n3':'keycap-3','n4':'keycap-4','n5':'keycap-5',
'n6':'keycap-6','n7':'keycap-7','n8':'keycap-8','n9':'keycap-9','n10':'keycap-10','n100':'hundred-points','bread':'bread','milk':'glass-of-milk','egg':'egg',
'shoes':'mans-shoe','tshirt':'t-shirt','sweater':'coat','book':'closed-book','no':'cross-mark','coffee':'hot-beverage','tea':'teacup-without-handle',
'car':'automobile','dict':'blue-book','banana':'banana','watermelon':'watermelon','skirt':'dress','shorts':'shorts','cap':'billed-cap','friends':'people-hugging',
'student':'student','dumpling':'dumpling','orange':'tangerine','baozi':'dumpling','plate':'fork-and-knife-with-plate','bowl':'bowl-with-spoon','jacket':'coat',
'cucumber':'cucumber','scarf':'scarf','tie':'necktie','road':'motorway','money':'money-with-wings','scale':'balance-scale','pear':'pear','cart':'shopping-cart',
'coins':'coin','expensive':'money-bag','yum':'face-savoring-food','cheap':'label','sweet':'candy','tomato':'tomato','kiwi':'kiwi-fruit',
'building':'office-building','pin':'round-pushpin','where':'world-map','gym':'stadium','go':'person-walking','handshake':'handshake',
'happy':'grinning-face-with-big-eyes','market':'convenience-store','there':'backhand-index-pointing-left','eye':'eyes','here':'backhand-index-pointing-down',
'library':'books','bank':'bank','mall':'department-store','far':'sunrise-over-mountains','pen':'pen','paper':'page-facing-up','newspaper':'newspaper',
'map':'world-map','painting':'framed-picture','card':'credit-card','cd':'optical-disk','bed':'bed','meat':'cut-of-meat','biscuit':'cookie','cake':'birthday-cake',
'chopsticks':'chopsticks','calendar':'calendar','week':'spiral-calendar','morning':'sun-behind-small-cloud','mother':'woman','come':'person-walking',
'right':'check-mark-button','afternoon':'sun','think':'thinking-face','bookshop':'books','clock':'alarm-clock','sorry':'person-bowing','music':'musical-notes',
'film':'clapper-board','rice':'cooked-rice','sun':'sun','getup':'alarm-clock','eat':'fork-and-knife','breakfast':'cooking','lunch':'bento-box',
'dinner':'curry-rice','night':'crescent-moon','study':'woman-student','laptop':'laptop','wine':'wine-glass',
'fl_ca':'tw:flag-canada','fl_uk':'tw:flag-united-kingdom','fl_us':'tw:flag-united-states','fl_cn':'tw:flag-china','fl_jp':'tw:flag-japan',
'fl_de':'tw:flag-germany','fl_vn':'tw:flag-vietnam','fl_kr':'tw:flag-south-korea',
}
# words without a picture (any subject) -> emoji.  Only clear, concrete meanings.
WORD_PIC = {
'猫':'cat-face','狗':'dog-face','牛':'cow-face','马':'horse','老虎':'tiger-face','虎':'tiger-face','鱼':'fish','飞机':'airplane','飞':'airplane','火车':'locomotive',
'出租车':'taxi','自行车':'bicycle','公共汽车':'bus','车':'automobile','汽车':'automobile','手机':'mobile-phone','电脑':'laptop','电视':'television',
'电话':'telephone','打电话':'telephone-receiver','手表':'watch','椅子':'chair','杯子':'cup-with-straw','树':'deciduous-tree','雪':'snowflake','雨':'cloud-with-rain',
'下雨':'umbrella-with-rain-drops','太阳':'sun','日':'sun','月亮':'crescent-moon','星星':'star','火':'fire','山':'mountain','海':'water-wave','森林':'evergreen-tree',
'森':'evergreen-tree','林':'deciduous-tree','游泳':'person-swimming','足球':'soccer-ball','踢足球':'soccer-ball','篮球':'basketball','打篮球':'basketball',
'羽毛球':'badminton','网球':'tennis','跑步':'person-running','跳舞':'woman-dancing','唱歌':'microphone','唱':'microphone','医生':'health-worker',
'医院':'hospital','药':'pill','生病':'face-with-thermometer','出院':'hospital','眼睛':'eyes','手':'raised-hand','心':'red-heart','口':'mouth','蛋糕':'birthday-cake',
'生日':'birthday-cake','面条':'steaming-bowl','面条儿':'steaming-bowl','方便面':'steaming-bowl','米饭':'cooked-rice','茶':'teacup-without-handle',
'咖啡':'hot-beverage','牛奶':'glass-of-milk','奶':'glass-of-milk','果汁':'beverage-box','水':'droplet','热水':'hot-beverage','酒':'wine-glass','鸡蛋':'egg',
'鸡肉':'poultry-leg','羊肉':'cut-of-meat','猪肉':'cut-of-meat','肉':'cut-of-meat','苹果':'red-apple','西瓜':'watermelon','香蕉':'banana','水果':'red-apple',
'瓜':'melon','生菜':'leafy-green','菜':'leafy-green','衣服':'t-shirt','鞋':'mans-shoe','运动鞋':'running-shoe','拖鞋':'thong-sandal','书':'closed-book',
'报纸':'newspaper','铅笔':'pencil','笔':'pen','票':'ticket','门':'door','床':'bed','家':'house','学校':'school','大学':'school','商店':'convenience-store',
'超市':'convenience-store','饭店':'fork-and-knife-with-plate','机场':'airplane-departure','火车站':'station','银行':'bank','天气':'sun-behind-cloud','晴':'sun',
'阴':'cloud','雾':'fog','雷':'cloud-with-lightning','冷':'cold-face','热':'hot-face','钱':'money-with-wings','现金':'dollar-banknote','老师':'teacher',
'学生':'student','孩子':'child','儿子':'boy','女儿':'girl','爸爸':'man','妈妈':'woman','丈夫':'man','妻子':'woman','朋友':'people-hugging','睡觉':'sleeping-face',
'睡懒觉':'sleeping-face','起床':'alarm-clock','吃':'fork-and-knife','吃饭':'fork-and-knife-with-plate','喝':'cup-with-straw','看':'eyes','看见':'eyes','听':'ear',
'说':'speaking-head','说话':'speaking-head','写':'writing-hand','读':'open-book','学习':'books','考试':'memo','买':'shopping-cart','旅游':'luggage','音乐':'musical-notes',
'电影':'clapper-board','爱':'red-heart','笑':'grinning-face','高兴':'grinning-face-with-big-eyes','快乐':'partying-face','新年':'fireworks','时间':'alarm-clock',
'小时':'hourglass-done','星期':'spiral-calendar','礼物':'wrapped-gift','送':'wrapped-gift','中国':'tw:flag-china','美国':'tw:flag-united-states','英国':'tw:flag-united-kingdom',
'日本':'tw:flag-japan','德国':'tw:flag-germany','越南':'tw:flag-vietnam','韩国':'tw:flag-south-korea','加拿大':'tw:flag-canada','北京':'cityscape','长城':'national-park',
'洗':'soap','结婚':'wedding','散步':'person-walking','走':'person-walking','坐':'chair','房间':'bed','衬衫':'t-shirt','帽子':'billed-cap','裤子':'jeans',
'手':'raised-hand','颜色':'artist-palette','红色':'red-circle','白色':'white-circle','蓝色':'blue-circle','黑':'black-circle','白':'white-circle','雨伞':'umbrella',
'服务员':'person-tipping-hand','演员':'performing-arts','菜单':'clipboard','数学':'abacus','汉字':'writing-hand','字':'writing-hand','信':'envelope',
'猫':'cat-face','狗':'dog-face','零':'keycap-0','一':'keycap-1','二':'keycap-2','三':'keycap-3','四':'keycap-4','五':'keycap-5','六':'keycap-6','七':'keycap-7',
'八':'keycap-8','九':'keycap-9','十':'keycap-10','百':'hundred-points','一百':'hundred-points',
}

# HSK 1–4 (My-Laoshi) concrete words
WORD_PIC.update({'冰箱':'ice','冰激凌':'soft-ice-cream','啤酒':'beer-mug','面包':'bread','包子':'dumpling','饺子':'dumpling','蛋糕':'birthday-cake','巧克力':'chocolate-bar',
'饼干':'cookie','月饼':'moon-cake','奶茶':'bubble-tea','汤':'pot-of-food','盐':'salt','糖':'candy','葡萄':'grapes','葡萄酒':'wine-glass','西红柿':'tomato','鸡':'chicken',
'羊':'ewe','熊':'bear','大熊猫':'panda','鸟':'bird','动物':'paw-prints','动物园':'paw-prints','花':'cherry-blossom','鲜花':'bouquet','草':'herb','植物':'potted-plant',
'叶子':'leaf-fluttering-in-wind','云':'cloud','风':'wind-face','冰':'ice','月亮':'crescent-moon','地球':'globe-showing-europe-africa','河':'water-wave','江':'water-wave',
'海洋':'water-wave','桥':'bridge-at-night','船':'ship','地铁':'metro','高铁':'high-speed-train','动车':'high-speed-train','公交车':'bus','大巴':'bus','电动车':'motor-scooter',
'护照':'passport-control','签证':'passport-control','行李':'luggage','箱子':'luggage','背包':'backpack','书包':'backpack','雨伞':'umbrella','伞':'umbrella','钥匙':'key',
'镜子':'mirror','沙发':'couch-and-lamp','电梯':'elevator','楼梯':'ladder','灯':'light-bulb','空调':'snowflake','洗衣机':'soap','牙刷':'toothbrush','牙膏':'toothbrush',
'毛巾':'roll-of-paper','纸巾':'roll-of-paper','垃圾':'wastebasket','盒子':'package','袋子':'shopping-bags','瓶子':'baby-bottle','杯子':'cup-with-straw','勺子':'spoon',
'刀':'kitchen-knife','眼镜':'glasses','帽子':'billed-cap','外套':'coat','大衣':'coat','雨衣':'coat','皮鞋':'mans-shoe','袜子':'socks','短裤':'shorts','衣服':'t-shirt',
'足球':'soccer-ball','排球':'volleyball','网球':'tennis','乒乓球':'ping-pong','钢琴':'musical-keyboard','琴':'violin','歌手':'singer','画家':'artist','警察':'police-officer',
'护士':'health-worker','律师':'judge','厨师':'cook','司机':'automobile','记者':'newspaper','头':'bust-in-silhouette','眼睛':'eyes','耳朵':'ear','鼻子':'nose','嘴':'mouth',
'牙':'tooth','脚':'footprints','腿':'leg','胳膊':'flexed-biceps','头发':'woman-curly-hair','手机':'mobile-phone','电脑':'laptop','相机':'camera','打印机':'printer',
'耳机':'headphone','视频':'video-camera','邮件':'e-mail','信':'envelope','短信':'speech-balloon','礼物':'wrapped-gift','红包':'red-envelope','照片':'framed-picture',
'地图':'world-map','报纸':'newspaper','杂志':'newspaper','小说':'closed-book','词典':'blue-book','黑板':'chart-increasing','药':'pill','医院':'hospital','药店':'pill',
'银行卡':'credit-card','信用卡':'credit-card','现金':'dollar-banknote','钱':'money-with-wings','超市':'shopping-cart','商店':'convenience-store','餐厅':'fork-and-knife-with-plate',
'饭馆':'fork-and-knife-with-plate','宾馆':'hotel','酒店':'hotel','旅馆':'hotel','机场':'airplane-departure','飞机':'airplane','火车':'locomotive','自行车':'bicycle',
'出租车':'taxi','汽车':'automobile','红绿灯':'vertical-traffic-light','加油站':'fuel-pump','房子':'house','家':'house','村':'house-with-garden','城市':'cityscape',
'公园':'national-park','花园':'house-with-garden','学校':'school','操场':'stadium','体育馆':'stadium','电影院':'cinema','电影':'clapper-board','音乐':'musical-notes',
'京剧':'performing-arts','话剧':'performing-arts','跑步':'person-running','游泳':'person-swimming','爬':'person-climbing','骑':'person-biking','跳舞':'woman-dancing',
'哭':'crying-face','笑':'grinning-face','生气':'angry-face','害怕':'fearful-face','累':'tired-face','困':'sleepy-face','饿':'face-savoring-food','渴':'cup-with-straw',
'发烧':'face-with-thermometer','感冒':'face-with-thermometer','咳嗽':'face-with-medical-mask','头痛':'face-with-head-bandage','打针':'syringe','睡觉':'sleeping-face',
'太阳':'sun','雨':'cloud-with-rain','雪':'snowflake','春天':'blossom','夏天':'sun','秋天':'maple-leaf','冬天':'snowman','时间':'alarm-clock','秒':'stopwatch',
'生日':'birthday-cake','新年':'fireworks','过年':'firecracker','节日':'party-popper','聚会':'party-popper','干杯':'clinking-glasses','电视':'television','电话':'telephone'})
# Reading lessons 1-4, class words (25 Dec 2026)
WORD_PIC.update({'松鼠':'chipmunk','在家':'house','上山':'mountain','几只':'paw-prints','燕子':'bird','爷爷':'old-man','奶奶':'old-woman','叔叔':'man','阿姨':'woman','十一月':'tear-off-calendar',
'家人':'tw:family-man-woman-girl-boy','火腿':'bacon','冰水':'cup-with-straw','牛肉':'cut-of-meat','女朋友':'tw:couple-with-heart','开心':'smiling-face-with-smiling-eyes','南瓜':'jack-o-lantern','芒果':'mango','国王':'crown',
'王后':'princess','王子':'prince','开车':'automobile','三文鱼':'sushi','钓鱼':'fishing-pole','上班':'briefcase','期末':'memo','大象':'elephant'})
# emoji used in the interface (topics, buttons, assistant)
UI = ['waving-hand','name-badge','people-hugging','person-raising-hand','red-question-mark','input-numbers','straight-ruler','money-bag','alarm-clock','compass',
 'cityscape','globe-showing-asia-australia','red-apple','steaming-bowl','t-shirt','backpack','bus','panda','sun-behind-rain-cloud','red-heart','soccer-ball',
 'briefcase','graduation-cap','artist-palette','person-running','link','writing-hand','open-book','card-index-dividers','globe-with-meridians','speech-balloon','notebook']

def get(ref):
    s, n = ('twemoji', ref[3:]) if ref.startswith('tw:') else ('fluent-emoji-flat', ref)
    I = SETS[s]['icons']
    if n not in I: return None
    v = I[n]; w = v.get('width', SETS[s].get('width', 32)); h = v.get('height', SETS[s].get('height', 32))
    body = v['body']; pre = re.sub(r'[^a-z0-9]', '', ref)[:10] + str(zlib.crc32(ref.encode()) % 9973)
    body = re.sub(r'id="([^"]+)"', lambda m: f'id="{pre}{m.group(1)}"', body)          # unique ids per emoji
    body = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pre}{m.group(1)})', body)
    body = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pre}{m.group(1)}"', body)
    return f'<svg class="fe" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false">{body}</svg>'

B, K, bad = {}, {}, []
def use(key, ref):
    if ref not in B:
        svg = get(ref)
        if not svg: bad.append(ref); return False
        B[ref] = svg
    K[key] = ref; return True
for k, ref in PIC.items(): use(k, ref)
for n in UI: use('u:' + n, n)
added = 0
for f in ('data.json', 'data_S.json', 'data_R.json', 'data_C.json', 'H1', 'H2', 'H3', 'H4'):
    p = os.path.join(ROOT, 'hsk', f'data_{f}.json') if f[0] == 'H' else os.path.join(ROOT, 'src', 'data', f); d = json.load(open(p, encoding='utf-8')); ch = False
    for w in d['LIB']:
        if str(w.get('ic', '')).startswith('w:'): use(w['ic'], w['ic'][2:])  # already chosen in an earlier run: keep it embedded
        if w.get('ic') or w.get('c') == 'ex': continue
        ref = WORD_PIC.get(w['h'])
        if ref and use('w:' + ref, ref): w['ic'] = 'w:' + ref; ch = True; added += 1
    for q in (d.get('BANK') or {}).get('MC', []) if f == 'data_R.json' else []:  # Reading mock pictures
        if isinstance(q.get('pic'), str): use(q['pic'], q['pic'][2:])
    if ch: open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
if bad: sys.exit('Not found in the emoji sets: ' + ', '.join(sorted(set(bad))))
names = sorted(B); idx = {r: i for i, r in enumerate(names)}
js = ('/*EMOJI-START*/\n/* Emoji: Microsoft Fluent Emoji Flat (MIT), flags: Twemoji (CC BY 4.0). Generated by tools/data/emoji/build_emoji.py — do not edit. */\n'
      'const EMOB=' + json.dumps([B[r] for r in names], ensure_ascii=False) + ';\n'
      'const EMOK=' + json.dumps({k: idx[r] for k, r in K.items()}, ensure_ascii=False) + ';\n'
      "function emo(n){const i=EMOK['u:'+n];return i==null?'':EMOB[i].replace('class=\"fe\"','class=\"fe emo\"')}\n/*EMOJI-END*/\n")
ip = os.path.join(ROOT, 'src', 'vendor', 'icons.js'); t = open(ip, encoding='utf-8').read()
t = re.sub(r'/\*EMOJI-START\*/.*?/\*EMOJI-END\*/\n', '', t, flags=re.S)
old = "function svgPic(id){const b=IC[id]"
assert old in t or 'EMOK[id]' in t, 'svgPic not found in icons.js'
if 'EMOK[id]' not in t:
    t = t.replace(old, "function svgPic(id){if(typeof EMOK!='undefined'&&EMOK[id]!=null)return EMOB[EMOK[id]];const b=IC[id]")
t = js + t
open(ip, 'w', encoding='utf-8').write(t)
print(f'{len(names)} emoji embedded ({round(sum(len(B[r]) for r in names)/1024)} KB), {len(PIC)} picture keys upgraded, pictures added to {added} more words')
