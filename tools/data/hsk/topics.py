"""Step 2: give each HSK word a Library topic (field k). Words from the class app keep their topic.
Rules look at the English meaning; a few words are set by hand in FIX. Prints the counts and the words per topic."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(f'{H}/words.json', encoding='utf-8'))
RULES = [
 ('num',  r'\b(number|numbers|digit|half|times; -fold|ten million|-th|kilogram|kilometre|gram|percent)\b'),
 ('mw',   r'measure word|\bamount\b|quantity'),
 ('q',    r'^(which|where|how|what to do|why|whether|could it be)'),
 ('pro',  r'^(we|they|each|every|oneself|this|that|those|other|another|everyone|all|some)\b'),
 ('time', r'\b(year|month|week|day|daytime|morning|evening|night|winter|summer|spring|autumn|season|century|holiday|vacation|weekday|workday|date|second \(time\)|moment|childhood|future|past|recently|soon|late|on time|in time|timetable|until|before|after|later|then|age|mid-term|end of term|festival|new year)\b'),
 ('ppl',  r'\b(uncle|aunt|grand\w*|mother|father|parents|husband|wife|brothers|sisters|child|children|kids?|boy|girl|man|woman|lady|gentleman|adult|young man|teenager|youth|relative|family|neighbour|friend|girlfriend|boyfriend|guest|people|person|colleague|old people|couple|member|audience|listeners|reader|tourist|traveller|passenger|customer|fan)\b'),
 ('job',  r'\b(job|work|worker|staff|manager|lawyer|nurse|doctor|chef|cook|driver|police|journalist|writer|author|painter|singer|athlete|coach|guide|professor|boss|salary|bonus|income|business|company|department|office|interview|recruit|apply for a job|overtime|occupation|in charge|responsib|meeting|conference|document|file|printer|photocopy|landlord|master \(worker\)|factory|economy|earn)\b'),
 ('cls',  r'\b(school|student|pupil|class|classroom|teacher|teaching|education|study|studies|learn|review|exam|test|grade|grades|marks|score|homework|lesson|text|textbook|course|semester|term|notes|notebook|dictionary|grammar|language|sentence|word|words|essay|composition|article|question|answer|scholarship|tuition|college|campus|university|graduate|degree|master|phd|knowledge|science|research|attendance|mandarin|chinese|spoken|written|read|reading|listening|translate|explain|blackboard|headmaster|dean|gaokao|candidate|foreign language|fluent|characters|writing|page|paragraph|section)\b'),
 ('net',  r'\b(internet|online|offline|website|web|email|e-mail|e-book|mail|message|text message|video|qr|scan|forward|password|phone|signal|computer|laptop|printer|technology|click|app|e-bike|electric|charge|battery|earphones|camera|information|news)\b'),
 ('mon',  r'\b(money|price|cost|fee|pay|bill|cheap|expensive|discount|sell|buy|shopping|shop|goods|product|bank|credit card|cash|change \(money\)|small change|coins|yuan|jiao|red envelope|rent|takeaway|delivery|market|supermarket|free \(of charge\)|pocket money|brand|customer|save)\b'),
 ('trans',r'\b(bus|car|taxi|train|subway|plane|flight|airport|station|ticket|tickets|drive|ride|board|take off|land|transfer|traffic|road|street|highway|expressway|bridge|crossroads|parking|park\b|petrol|luggage|suitcase|passport|visa|travel|trip|tour|tourist|hotel|check in|abroad|destination|scenic|sightseeing|attraction|journey|speed|map|bike|bicycle|boat|ship|bullet)\b'),
 ('plc',  r'\b(place|city|town|village|countryside|country|capital|province|district|area|region|suburbs|address|hospital|pharmacy|restaurant|cinema|theatre|gym|bank|library|museum|zoo|garden|park|campus|hall|lobby|toilet|bathroom|restroom|kitchen|living room|room|courtyard|shop|hotel|stadium|sports ground|court|world|asia|earth|international|entrance|exit|doorway|everywhere)\b'),
 ('dir',  r'\b(east|west|south|north|northeast|northwest|southeast|southwest|left|right \(side\)|inside|outside|above|below|under|on top|middle|between|among|around|nearby|opposite|front|behind|side|direction|ahead|towards|far|near|bottom|corner)\b'),
 ('ctry', r'\b(chinese \(language\)|nationality|ethnic|beijing|asia)\b'),
 ('food', r'\b(food|eat|meal|drink|tea|coffee|beer|milk|soup|rice|noodles|bread|sugar|sweets|salt|salty|sour|spicy|bitter|sweet|delicious|hungry|thirsty|full \(after eating\)|snack|snacks|ice cream|yogurt|baijiu|soda|water|mooncake|chicken|egg|cooking|cook|bake|roast|taste|flavour|kitchen|chopsticks|spoon|bottle|restaurant|dining|fast food|toast|cheers)\b'),
 ('fruit',r'\b(fruit|vegetable|apple|banana|leaf|plant|grass|flower|flowers|tree|trees|seed)\b'),
 ('clo',  r'\b(coat|jacket|overcoat|raincoat|clothes|clothing|shoes|hat|glasses|wear|take off \(clothes\)|top \(clothing\)|t-shirt|dress|skirt|trousers|socks)\b'),
 ('ani',  r'\b(animal|animals|bird|sheep|bear|panda|cat|dog|horse|fish|zoo)\b'),
 ('nat',  r'\b(weather|climate|temperature|cold|warm|hot|cool|cloud|rain|snow|wind|sun|sunshine|ice|sky|air|nature|natural|environment|pollut|ocean|sea|river|mountain|forest|woods|lawn|soil|earth|scenery|celsius|below zero|degree)\b'),
 ('body', r'\b(body|head|hair|face|eye|eyes|ear|nose|mouth|tooth|teeth|arm|leg|foot|feet|hand|skin|stomach|belly|blood|height|weight|tall|short \(height\)|fat|thin|ill|illness|sick|patient|hospital|doctor|medicine|pain|hurt|headache|fever|cold \(illness\)|catch a cold|cough|injur|health|healthy|check-up|sleep|sleepy|tired|rest|wake|exercise|gym|fitness|bath|shower|haircut|toothbrush|toothpaste|tissue|medical|injection)\b'),
 ('hob',  r'\b(sport|sports|ball|football|basketball|volleyball|tennis|table tennis|swim|run|climb|dance|sing|song|singer|music|piano|instrument|guitar|film|movie|cinema|play|game|games|fun|hobby|art|painting|draw|photo|photos|camera|show|performance|perform|stage|opera|kung fu|match|competition|compete|team|captain|fan|win|lose|score|gym|travel|novel|story|joke|party)\b'),
 ('feel', r'\b(happy|happiness|sad|angry|anger|afraid|scared|fear|worry|worried|nervous|excited|surprised|shocked|disappointed|satisfied|dissatisfied|pleased|proud|shy|lonely|bored|boring|interest|interested|interesting|love|like|hate|envy|admire|regret|mood|feel|feeling|feelings|emotion|heart|calm|confident|confidence|patient|patience|kind|kindness|polite|honest|humorous|humour|romantic|brave|clever|stupid|lazy|careful|careless|serious|lively|personality|temper|attitude|character|friendly|enthusiastic|cute|sorry|embarrassed|comfortable|relaxed|annoyed|can.t stand|moving|touching|sympathy|dream|hope|wish|willing|forgive|respect|trust|believe|doubt|thank|congratulate|encourage|praise|criticize|criticism|apologize|miss)\b'),
 ('home', r'\b(home|house|flat|room|furniture|sofa|bed|table|chair|door|window|lamp|light|key|mirror|box|bag|bucket|bin|rubbish|clean|tidy|sweep|wipe|wash|washing machine|fridge|air conditioner|umbrella|knife|cup|bottle|tissue|napkin|stairs|lift|elevator|floor|move house|neighbour|daily|life|live|cook|kitchen|courtyard|housing|toothbrush|toothpaste|plastic|paper|schoolbag|backpack|pocket|tv)\b'),
 ('soc',  r'\b(society|culture|history|law|rule|rules|country|nation|international|world|public|police|government|environmental|tradition|festival|new year|red envelope|beijing opera|opera|famous|celebrity|news|broadcast|advertisement|survey|economy|technology|science|development|develop|protect|safety|safe|danger|dangerous|security|forbid|allow|permission|competition|ethnic|mandarin)\b'),
]
FIX = {  # by hand where the rules are wrong
 '帮忙':'verb','一下':'gram','一些':'gram','一切':'pro','一样':'adj','一起':'gram','上':'dir','下':'dir','只':'gram','还是':'gram','或者':'gram','而且':'gram',
 '但是':'gram','虽然':'gram','因为':'gram','所以':'gram','如果':'gram','要是':'gram','的话':'gram','即使':'gram','尽管':'gram','不但':'gram','不仅':'gram',
 '不过':'gram','然后':'gram','然而':'gram','因此':'gram','于是':'gram','否则':'gram','无论':'gram','不管':'gram','只要':'gram','只有':'gram','除了':'gram',
 '对于':'gram','关于':'gram','根据':'gram','按照':'gram','随着':'gram','通过':'gram','被':'gram','把':'gram','连':'gram','越':'gram','既然':'gram','由于':'gram',
 '并且':'gram','此外':'gram','另外':'gram','总是':'gram','一直':'gram','终于':'gram','竟然':'gram','究竟':'gram','难道':'gram','到底':'gram','也许':'gram','大概':'gram',
 '恐怕':'gram','可能':'gram','好像':'gram','似乎':'gram','几乎':'gram','差不多':'gram','差点儿':'gram','稍微':'gram','十分':'gram','非常':'gram','特别':'gram','尤其':'gram',
 '更加':'gram','比较':'gram','最好':'gram','必须':'gram','应该':'gram','需要':'verb','可以':'gram','能够':'gram','敢':'gram','愿意':'feel','得':'gram','地':'gram',
 '着':'gram','过':'gram','了':'gram','呢':'gram','吧':'gram','啊':'gram','嗯':'gram','咱们':'pro','它们':'pro','她们':'pro','别人':'ppl','自己':'pro','大家':'pro',
 '各':'pro','各位':'pro','这么':'pro','那么':'pro','这样':'pro','那样':'pro','这里':'dir','那里':'dir','这边':'dir','那边':'dir','哪里':'q','这个':'pro','那个':'pro','哪个':'q',
 '怎样':'q','多么':'q','左右':'num','以上':'num','以下':'num','第':'num','倍':'num','千克':'num','公里':'num','克':'num','秒':'time','分钟':'time','小时':'time',
 '春天':'nat','夏天':'nat','秋天':'nat','冬天':'nat','季节':'nat','四季':'nat','季':'nat','笑话':'hob','游戏':'hob','照片':'hob','照相':'hob','拍照':'hob',
 '手机':'net','电脑':'net','打印':'net','打印机':'job','护照':'trans','签证':'trans','行李':'trans','箱子':'trans','身份证':'soc','证件':'soc','密码':'net','银行卡':'mon',
 '信用卡':'mon','红包':'soc','节日':'soc','节假日':'time','过年':'soc','过节':'soc','月饼':'food','京剧':'soc','话剧':'hob','普通话':'cls','汉语':'ctry','中文':'ctry',
 '外语':'cls','口语':'cls','亚洲':'ctry','国籍':'ctry','民族':'soc','国家':'ctry','国际':'soc','世界':'soc','全球':'soc','地球':'nat','西方':'dir','东方':'dir',
 '心情':'feel','心里':'feel','内心':'feel','爱心':'feel','爱情':'feel','友谊':'feel','友情':'feel','感情':'feel','脾气':'feel','性格':'feel','态度':'feel','习惯':'home',
 '生活':'home','日常':'home','家庭':'ppl','家人':'ppl','家长':'ppl','家乡':'plc','老家':'plc','房子':'home','房租':'home','房东':'home','搬家':'home','小区':'home',
 '邻居':'home','做饭':'food','洗澡':'body','睡':'body','醒':'body','累':'body','疼':'body','痛':'body','舒服':'body','难受':'body','锻炼':'body','健身':'body',
 '健身房':'plc','体育':'hob','运动员':'hob','运动会':'hob','比赛':'hob','球迷':'hob','队员':'hob','队长':'hob','球队':'hob','得分':'hob','赢':'hob','输':'hob',
 '打败':'hob','获奖':'hob','奖':'hob','开心':'feel','愉快':'feel','幸福':'feel','高兴':'feel','生气':'feel','难过':'feel','伤心':'feel','着急':'feel','担心':'feel',
 '害怕':'feel','紧张':'feel','激动':'feel','感动':'feel','放心':'feel','放松':'feel','轻松':'feel','满意':'feel','失望':'feel','后悔':'feel','羡慕':'feel','讨厌':'feel',
 '吃惊':'feel','奇怪':'adj','烦':'feel','烦恼':'feel','无聊':'feel','得意':'feel','骄傲':'feel','害羞':'feel','耐心':'feel','细心':'feel','粗心':'feel','认真':'feel',
 '聪明':'feel','笨':'feel','懒':'feel','勇敢':'feel','幽默':'feel','活泼':'feel','诚实':'feel','热情':'feel','礼貌':'feel','客气':'feel','自信':'feel','浪漫':'feel',
 '同意':'verb','反对':'verb','支持':'verb','希望':'feel','梦想':'feel','理想':'feel','梦':'feel','做梦':'feel','新闻':'soc','广播':'soc','广告':'soc','消息':'net',
 '信息':'net','短信':'net','邮件':'net','邮箱':'net','视频':'net','网站':'net','网页':'net','网址':'net','网上':'net','网友':'net','网购':'net','线上':'net','线下':'net',
 '扫码':'net','转发':'net','发送':'net','回复':'net','互联网':'net','电子书':'net','信号':'net','开机':'net','关机':'net','充电':'net','科技':'soc','技术':'job',
 '电梯':'home','楼梯':'home','空调':'home','冰箱':'home','洗衣机':'home','沙发':'home','家具':'home','镜子':'home','钥匙':'home','垃圾':'home','塑料':'home','袋子':'home',
 '桶':'home','盒子':'home','纸巾':'home','雨伞':'home','牙刷':'body','牙膏':'body','打扫':'home','收拾':'home','整理':'home','擦':'home','扫':'home','洗':'home',
 '工资':'job','奖金':'job','收入':'job','赚':'job','生意':'job','经济':'soc','经理':'job','老板':'job','同事':'job','单位':'job','部门':'job','公司':'job','上班':'job',
 '下班':'job','加班':'job','开会':'job','会议':'job','招聘':'job','应聘':'job','面试':'job','职业':'job','工作日':'time','打工':'job','律师':'job','护士':'job','医生':'job',
 '警察':'job','记者':'job','作家':'job','画家':'job','歌手':'job','导游':'job','司机':'job','厨师':'job','师傅':'job','工人':'job','教练':'job','教授':'job','校长':'cls',
 '东':'dir','西':'dir','南':'dir','北':'dir','左':'dir','右':'dir','周围':'dir','附近':'dir','对面':'dir','前面':'dir','底下':'dir','中间':'dir','之间':'dir','面前':'dir',
 '身边':'dir','路边':'dir','门口':'dir','眼前':'dir','里面':'dir','内':'dir','外':'dir','边':'dir','角':'mon','元':'mon','块':'mon','毛':'mon','付':'mon','支付':'mon',
 '结账':'mon','打折':'mon','降价':'mon','价格':'mon','价钱':'mon','高价':'mon','低价':'mon','零钱':'mon','零花钱':'mon','存':'mon','花':'mon','费用':'mon','学费':'cls',
 '收费':'mon','免费':'mon','商品':'mon','货':'mon','购物':'mon','购买':'mon','卖':'mon','外卖':'food','快递':'mon','质量':'mon','牌子':'mon','顾客':'mon',
 '超过':'verb','达到':'verb','增加':'verb','减少':'verb','降低':'verb','提高':'verb','成为':'verb','变成':'verb','发现':'verb','发生':'verb','出现':'verb',
}

FIX2 = '''food:中餐 白酒 饱 包子 葡萄酒 蛋糕 饺子 饼干 馒头 巧克力|gram:当然 才 接着 原来 故意 突然 确实 肯定 实在 正好 本来 相互 互相 有关 自 极 由 者
|nat:摄氏度|mw:段 遍 层 双|ppl:女生 男生|verb:听 看 说 写 养 丢 失去 遇见 起到 交 面对 上门 抬 活 关注 注意 节约 提出 举行 努力 约 表现 像 干 找 上网
|trans:景点 参观 大巴|body:身高 感冒 体温 住院 看病|job:员|soc:竞争|adj:细 轻 关键 光 干净 严重 巧 黄色 黑色 苦 行 够|dir:到处 各地 东部 北部 南部 西部 距离
|ctry:外国|abs:重点 人生 生命 性 结果|time:一生 偶尔 永远|plc:外地 店|home:包|hob:作品 电视剧|cls:博士 词典 本子|feel:可惜|clo:毛衣 短裤 衬衫|fruit:葡萄 西红柿|adj:帅 绿色 合格 流行|plc:使馆|ppl:女性 男性 师生|obj:杂志 日记 座位 说明书 证|body:汗 力气 背|time:平时 当时 今后 半天 好久 目前 提前 来得及|num:多数 少数 许多 好多 大小|cls:成绩 专业 水平 对话 小组 资料|hob:节目 歌声 约会 加油|gram:比如 例如 加上 只能 相比 看来 便于 低于 高于 任何 千万 有点儿 无 该'''
for part in FIX2.replace('\n','').split('|'):
    k, ws = part.split(':'); 
    for h in ws.split(): FIX[h] = k
OBJ_REAL = set('书 东西 事 事情 信 卡 床 手表 报纸 杯子 桌子 椅子 毛巾 烟 电视 电话 盘子 碗 礼物 票 笔 铅笔 门 图 图片 表格 牌'.split())
VALID = set('gr name ppl pro q num mw mon time dir plc ctry fruit food clo obj trans ani nat body hob job cls adj verb gram chars feel home net soc abs'.split())
def guess(h, w):
    if h in FIX: return FIX[h]
    e = w['e'].split(';')[0].lower()
    for k, rx in RULES:
        if re.search(rx, e): return k
    pos = w.get('pos') or []
    if e.startswith('to '): return 'verb'
    if any(p in ('a', 'b', 'z') for p in pos): return 'adj'
    if any(p in ('d', 'c', 'p', 'u', 'y', 'e', 'o', 'f') for p in pos): return 'gram'
    return 'obj'
cnt = {}
for h, w in W.items():
    if w.get('k') and w.get('src') == 'app' and h not in FIX: k = w['k']
    else: k = guess(h, w)
    if k == 'obj' and h not in OBJ_REAL and h not in FIX: k = 'abs'
    assert k in VALID, (h, k)
    w['k'] = k; cnt.setdefault(k, []).append(h)
json.dump(W, open(f'{H}/words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
if '-v' in sys.argv:
    for k, hs in sorted(cnt.items(), key=lambda x: -len(x[1])): print(k, len(hs), ' '.join(hs))
else: print({k: len(v) for k, v in cnt.items()})
