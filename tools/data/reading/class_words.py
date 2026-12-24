"""Reading lessons 1-4: the words taught in class (slides, 24 Dec 2026) that were missing in the Library, with our own example sentences, notes and Arabic.
usage: python3 tools/data/reading/class_words.py     then categories.py, emoji/build_emoji.py, reading/exam_bank.py, build.py   (safe to run again)
The slides belong to the publisher: only the WORD LIST comes from them. Sentences and notes here are our own.
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SRC = os.path.join(ROOT, 'src', 'data'); J = lambda f: json.load(open(os.path.join(SRC, f), encoding='utf-8'))
# words that other subjects already have (meaning, picture, sentences, audio are copied from there)
REUSE = {2: '看见 几 号 来 走 和 大 白 忙 男 爸爸 哥哥 老师 年 星期 点', 3: '星期日 孩子 儿子 热水 苹果 自行车 公共汽车 没有 喜欢 学校', 4: '每天 天气 上午 下午 上班 上网 中午 后天 一起 吃饭 怎么样'}
# new words: lesson | word | pinyin | English | Arabic | 3 x (sentence = English = Arabic)
NEW = '''2|分|fēn|minute|دقيقة|现在八点十分。=It is ten past eight now.=الساعة الآن الثامنة وعشر دقائق.|我五分钟以后到。=I'll be there in five minutes.=سأصل بعد خمس دقائق.|还有三分钟，快走！=Three minutes left, hurry!=بقيت ثلاث دقائق، أسرع!
2|松鼠|sōngshǔ|squirrel|سنجاب|松鼠在树上。=The squirrel is in the tree.=السنجاب على الشجرة.|你看，那儿有一只小松鼠！=Look, there is a little squirrel there!=انظر، هناك سنجاب صغير!|松鼠喜欢吃什么？=What do squirrels like to eat?=ماذا تحب السناجب أن تأكل؟
2|在家|zài jiā|to be at home|يكون في البيت|爸爸今天不在家。=Dad is not at home today.=أبي ليس في البيت اليوم.|星期天我在家休息。=On Sundays I rest at home.=أرتاح في البيت يوم الأحد.|你妈妈在家吗？=Is your mum at home?=هل أمك في البيت؟
2|上山|shàng shān|to go up a mountain|يصعد الجبل|星期六我们一起上山吧。=Let's go up the mountain together on Saturday.=لنصعد الجبل معًا يوم السبت.|爷爷每天早上上山。=Grandpa goes up the mountain every morning.=جدّي يصعد الجبل كل صباح.|上山的路很长。=The way up the mountain is long.=طريق صعود الجبل طويل.
2|几只|jǐ zhī|how many (animals)? 只 = counting word for animals|كم (من الحيوانات)؟ 只 = كلمة عدّ للحيوانات|你家有几只猫？=How many cats do you have at home?=كم قطة لديك في البيت؟|树上有几只鸟？=How many birds are there in the tree?=كم طائرًا على الشجرة؟|那儿有几只老虎？=How many tigers are there?=كم نمرًا هناك؟
2|冰|bīng|ice|ثلج، جليد|河上有冰，别去！=There is ice on the river, don't go!=يوجد جليد على النهر، لا تذهب!|你要冰咖啡吗？=Do you want iced coffee?=هل تريد قهوة مثلجة؟|我不喜欢喝冰的。=I don't like cold drinks.=لا أحب المشروبات الباردة.
2|燕子|yànzi|swallow (bird)|طائر السنونو|燕子飞来了。=The swallows have flown here.=جاءت طيور السنونو.|天上有一只燕子。=There is a swallow in the sky.=يوجد سنونو في السماء.|燕子飞得很快。=Swallows fly very fast.=السنونو يطير بسرعة كبيرة.
2|河|hé|river|نهر|河里有很多鱼。=There are many fish in the river.=يوجد سمك كثير في النهر.|这条河很长。=This river is long.=هذا النهر طويل.|他家在河边。=His home is by the river.=بيته عند النهر.
2|难|nán|difficult|صعب|汉语难吗？=Is Chinese difficult?=هل اللغة الصينية صعبة؟|写汉字很难。=Writing Chinese characters is difficult.=كتابة الرموز الصينية صعبة.|这个考试不太难。=This exam is not too difficult.=هذا الامتحان ليس صعبًا جدًا.
2|爷爷|yéye|grandpa (father's father)|الجد (أبو الأب)|我爷爷今年七十岁。=My grandpa is seventy this year.=جدّي عمره سبعون سنة هذا العام.|爷爷每天早上散步。=Grandpa takes a walk every morning.=جدّي يتمشى كل صباح.|爷爷喜欢喝茶。=Grandpa likes drinking tea.=جدّي يحب شرب الشاي.
2|奶奶|nǎinai|grandma (father's mother)|الجدة (أم الأب)|奶奶做的饭很好吃。=The food Grandma makes is delicious.=الطعام الذي تطبخه جدتي لذيذ.|我奶奶不会说英语。=My grandma can't speak English.=جدتي لا تتحدث الإنجليزية.|奶奶在看电视。=Grandma is watching TV.=جدتي تشاهد التلفاز.
2|叔叔|shūshu|uncle (father's younger brother)|العم|叔叔好！=Hello, uncle!=مرحبًا يا عمي!|我叔叔是医生。=My uncle is a doctor.=عمي طبيب.|那个叔叔是我爸爸的朋友。=That man is my dad's friend.=ذلك الرجل صديق أبي.
2|阿姨|āyí|aunt; a woman of your mother's age|الخالة؛ سيدة في عمر الأم|阿姨好！请问，李月在家吗？=Hello, auntie! Is Li Yue at home, please?=مرحبًا يا خالة! هل لي يويه في البيت من فضلك؟|王阿姨是我妈妈的同学。=Auntie Wang is my mum's classmate.=الخالة وانغ زميلة أمي في الدراسة.|食堂的阿姨很好。=The canteen lady is very nice.=سيدة المطعم لطيفة جدًا.
3|十一月|shíyī yuè|November|نوفمبر|现在是十一月。=It is November now.=نحن الآن في شهر نوفمبر.|我的生日在十一月。=My birthday is in November.=عيد ميلادي في نوفمبر.|十一月天气很冷。=The weather is cold in November.=الطقس بارد في نوفمبر.
3|家人|jiārén|family members|أفراد العائلة|我的家人都很好。=My family are all well.=عائلتي كلها بخير.|我常常给家人打电话。=I often phone my family.=أتصل بعائلتي كثيرًا.|他的家人在美国。=His family is in the USA.=عائلته في أمريكا.
3|火腿|huǒtuǐ|ham|لحم مدخّن (هام)|早上他吃面包和火腿。=In the morning he eats bread and ham.=في الصباح يأكل الخبز واللحم المدخن.|你吃火腿吗？=Do you eat ham?=هل تأكل اللحم المدخن؟|这个火腿多少钱？=How much is this ham?=بكم هذا اللحم المدخن؟
3|冰水|bīngshuǐ|ice water|ماء مثلّج|请给我一杯冰水。=Please give me a glass of ice water.=أعطني كأس ماء مثلج من فضلك.|天气很热，我想喝冰水。=It's hot, I want to drink ice water.=الطقس حار، أريد أن أشرب ماءً مثلجًا.|你喝热水，我喝冰水。=You drink hot water, I drink ice water.=أنت تشرب ماءً ساخنًا وأنا أشرب ماءً مثلجًا.
3|牛肉|niúròu|beef|لحم البقر|牛肉多少钱一斤？=How much is beef per half kilo?=بكم نصف كيلو لحم البقر؟|我想吃牛肉面条儿。=I want to eat beef noodles.=أريد أن آكل نودلز بلحم البقر.|牛肉比鸡肉贵。=Beef is more expensive than chicken.=لحم البقر أغلى من لحم الدجاج.
3|雨伞|yǔsǎn|umbrella|مظلة|这是谁的雨伞？=Whose umbrella is this?=لمن هذه المظلة؟|我的雨伞在教室里。=My umbrella is in the classroom.=مظلتي في الصف.|外面下雨，我去买雨伞。=It's raining outside, I'm going to buy an umbrella.=إنها تمطر في الخارج، سأذهب لشراء مظلة.
3|女朋友|nǚpéngyou|girlfriend|صديقة (حبيبة)|他的女朋友是老师。=His girlfriend is a teacher.=صديقته معلمة.|这是我女朋友。=This is my girlfriend.=هذه صديقتي.|他和女朋友一起去看电影。=He and his girlfriend go to see a film together.=يذهب مع صديقته لمشاهدة فيلم.
3|开心|kāixīn|happy|سعيد|今天我很开心。=I'm very happy today.=أنا سعيد جدًا اليوم.|你为什么不开心？=Why are you unhappy?=لماذا أنت غير سعيد؟|和朋友在一起，我很开心。=I'm happy when I'm with friends.=أكون سعيدًا مع أصدقائي.
3|开心果|kāixīnguǒ|pistachio|فستق|我买了一斤开心果。=I bought half a kilo of pistachios.=اشتريت نصف كيلو فستق.|开心果很好吃，也很贵。=Pistachios are tasty, and expensive too.=الفستق لذيذ وغالٍ أيضًا.|妹妹爱吃开心果。=My little sister loves pistachios.=أختي الصغيرة تحب الفستق.
3|南瓜|nánguā|pumpkin|يقطين (قرع)|这个南瓜真大！=This pumpkin is really big!=هذا اليقطين كبير حقًا!|奶奶做的南瓜很甜。=The pumpkin Grandma cooks is sweet.=اليقطين الذي تطبخه جدتي حلو.|我不喜欢吃南瓜。=I don't like eating pumpkin.=لا أحب أكل اليقطين.
3|芒果|mángguǒ|mango|مانجو|芒果多少钱一斤？=How much are mangoes per half kilo?=بكم نصف كيلو المانجو؟|这个芒果很甜。=This mango is sweet.=هذه المانجو حلوة.|水果里，我最喜欢芒果。=Of all fruits I like mango best.=من بين الفواكه أحب المانجو أكثر شيء.
3|国王|guówáng|king|ملك|国王今天很高兴。=The king is happy today.=الملك سعيد اليوم.|这个国王有三个儿子。=This king has three sons.=هذا الملك له ثلاثة أبناء.|国王住在哪儿？=Where does the king live?=أين يسكن الملك؟
3|王后|wánghòu|queen (the king's wife)|ملكة (زوجة الملك)|王后非常漂亮。=The queen is very beautiful.=الملكة جميلة جدًا.|王后有一个女儿。=The queen has a daughter.=للملكة ابنة واحدة.|国王和王后在吃饭。=The king and the queen are having a meal.=الملك والملكة يتناولان الطعام.
3|王子|wángzǐ|prince|أمير|王子会骑马。=The prince can ride a horse.=الأمير يجيد ركوب الخيل.|王子今年十八岁。=The prince is eighteen this year.=الأمير عمره ثماني عشرة سنة.|王子是国王的儿子。=A prince is the son of a king.=الأمير هو ابن الملك.
3|开车|kāichē|to drive|يقود السيارة|你会开车吗？=Can you drive?=هل تجيد القيادة؟|爸爸开车去上班。=Dad drives to work.=أبي يذهب إلى العمل بالسيارة.|喝酒以后不能开车。=You can't drive after drinking alcohol.=لا يمكنك القيادة بعد شرب الكحول.
3|三文鱼|sānwényú|salmon|سمك السلمون|妈妈买了一条三文鱼。=Mum bought a salmon.=اشترت أمي سمكة سلمون.|三文鱼很贵。=Salmon is expensive.=سمك السلمون غالٍ.|你吃不吃三文鱼？=Do you eat salmon?=هل تأكل السلمون؟
3|钓鱼|diào yú|to go fishing|يصطاد السمك|爷爷喜欢钓鱼。=Grandpa likes fishing.=جدّي يحب صيد السمك.|星期天我们去钓鱼吧。=Let's go fishing on Sunday.=لنذهب لصيد السمك يوم الأحد.|他们在河边钓鱼。=They are fishing by the river.=إنهم يصطادون السمك عند النهر.
4|下班|xiàbān|to finish work|ينتهي من العمل|妈妈六点下班。=Mum finishes work at six.=أمي تنتهي من العمل الساعة السادسة.|你几点下班？=What time do you finish work?=متى تنتهي من العمل؟|下班以后，他去打篮球。=After work he goes to play basketball.=بعد العمل يذهب للعب كرة السلة.
4|中文|Zhōngwén|Chinese (language)|اللغة الصينية|你的中文真好！=Your Chinese is really good!=لغتك الصينية جيدة حقًا!|我们每天学习中文。=We study Chinese every day.=ندرس اللغة الصينية كل يوم.|她会说中文和英语。=She can speak Chinese and English.=تتحدث الصينية والإنجليزية.
4|期末|qīmò|end of term|نهاية الفصل الدراسي|期末我们有很多考试。=We have many exams at the end of term.=لدينا امتحانات كثيرة في نهاية الفصل.|期末考试难吗？=Are the final exams difficult?=هل امتحانات نهاية الفصل صعبة؟|期末我很忙。=I'm busy at the end of term.=أكون مشغولًا في نهاية الفصل.'''
# recognise only (pictographs and extra words of the slides): lesson | word | pinyin | English | Arabic
EX = '''2|笔画|bǐhuà|strokes of a character|ضربات الرمز
2|笔顺|bǐshùn|stroke order|ترتيب الضربات
2|下山|xià shān|to go down a mountain|ينزل من الجبل
3|鸟|niǎo|bird (picture of a bird)|طائر
3|大象|dàxiàng|elephant|فيل
3|羊|yáng|sheep, goat (picture of its horns)|خروف، ماعز
3|虫|chóng|insect, worm|حشرة، دودة
3|龟|guī|turtle|سلحفاة
3|鹿|lù|deer|غزال (أيل)
3|木|mù|tree, wood (picture of a tree)|شجرة، خشب
3|竹|zhú|bamboo (picture of two bamboo leaves)|خيزران
3|耳|ěr|ear|أذن
3|目|mù|eye (old word for 眼睛)|عين
3|足|zú|foot (as in 足球)|قدم
3|门|mén|door (picture of a gate)|باب
3|网|wǎng|net (as in 上网)|شبكة
3|刀|dāo|knife|سكين
3|衣|yī|clothes (as in 衣服)|ملابس
3|舟|zhōu|small boat|قارب صغير
3|火山|huǒshān|volcano (fire + mountain)|بركان
3|雨鞋|yǔxié|rain boots (rain + shoes)|حذاء المطر
3|果酱|guǒjiàng|jam (fruit + sauce)|مربّى
3|人山人海|rénshān-rénhǎi|huge crowds of people|حشود هائلة من الناس
4|甘|gān|sweet (a mouth with something in it)|حلو
4|片|piàn|slice, flat piece (half of a tree)|شريحة، قطعة مسطحة
4|寸|cùn|inch (a mark near the hand)|بوصة صينية'''
EXPIC = {'鸟': 'bird', '大象': 'elephant', '羊': 'ewe', '虫': 'bug', '龟': 'turtle', '鹿': 'deer', '木': 'deciduous-tree', '竹': 'tanabata-tree', '耳': 'ear', '目': 'eye', '足': 'foot', '门': 'door', '刀': 'kitchen-knife', '衣': 't-shirt', '舟': 'canoe', '火山': 'volcano'}
NOTES = {
 '1': [['Do not mix up 四 and 十', '四 sì = 4 (4th tone, falling) · 十 shí = 10 (2nd tone, rising). The order changes the number: 十四 shísì = 14, 四十 sìshí = 40.'],
       ['Questions about strokes', '第三笔 dì sān bǐ = the 3rd stroke. Write the character with your finger, count, then name the stroke. 口: 1 竖 · 2 横折 · 3 横.']],
 '2': [['Numbers 11–100', '11 = 十一 (10 + 1) · 50 = 五十 (5 × 10) · 78 = 七十八 (7 × 10 + 8) · 100 = 一百 yìbǎi.'],
       ['How many animals?', 'Animal + 有 + 几 + 只？ 猫有几只？ Māo yǒu jǐ zhī? = How many cats are there? Answer with the number: 猫有三只。 几 = how many (small numbers), 只 zhī = the counting word for most animals.'],
       ['Dates', 'Big before small: month, then day. 十二月三十号 shí\'èr yuè sānshí hào = 30 December. 号 is spoken, 日 is written.'],
       ['Useful words', '笔画 bǐhuà strokes · 笔顺 bǐshùn stroke order · 笔画数 bǐhuàshù number of strokes.']],
 '3': [['Word families 1', '日 sun, day → 生日 birthday, 星期日 Sunday · 月 moon, month → 月亮 moon, 十一月 November · 人 person → 家人 family · 子 child → 孩子 child, 儿子 son · 火 fire → 火车 train, 火腿 ham, 火山 volcano.'],
       ['Word families 2', '水 water → 热水 hot water, 冰水 ice water, 水果 fruit · 牛 cow → 牛奶 milk, 牛肉 beef · 雨 rain → 下雨 to rain, 雨伞 umbrella · 女 woman → 女朋友 girlfriend, 女儿 daughter · 心 heart → 开心 happy, 开心果 pistachio.'],
       ['Word families 3', '瓜 melon → 西瓜 watermelon, 南瓜 pumpkin · 果 fruit → 苹果 apple, 芒果 mango · 王 king → 国王 king, 王后 queen, 王子 prince · 车 vehicle → 自行车 bicycle, 公共汽车 bus, 开车 to drive · 鱼 fish → 三文鱼 salmon, 钓鱼 to go fishing.'],
       ['Exam trick', 'If you know one character, you can guess the word: 雨 + 伞 must be about rain, 牛 + 肉 must be from a cow. Use it in part 1 (pictures) and part 6 (fill in the blanks).'],
       ['More pictures', '木 tree · 竹 bamboo · 鸟 bird · 羊 sheep · 虫 insect · 龟 turtle · 鹿 deer · 耳 ear · 目 eye · 足 foot · 门 door · 网 net · 刀 knife · 衣 clothes · 舟 boat.']],
 '4': [['天 day: a time line', '昨天 zuótiān yesterday → 今天 jīntiān today → 明天 míngtiān tomorrow → 后天 hòutiān in two days. 每天 měitiān = every day. 天气 tiānqì = weather.'],
       ['上 and 下 pairs', '上午 morning / 下午 afternoon · 上课 class starts / 下课 class ends · 上班 go to work / 下班 finish work. 上网 = go online (no 下 partner).'],
       ['中 and 末', '中 middle → 中午 noon, 中国 China, 中文 Chinese language. 末 end → 周末 weekend, 期末 end of term.'],
       ['大, 天, 太', '大 = a person with open arms: big. 天 = a line above the person: sky, day. 太 = a dot below: too (much).']]}

R = J('data_R.json'); O = [J(f) for f in ('data_C.json', 'data_S.json', 'data.json')]; AR = J('ar.json')
have = {w['h'] for w in R['LIB']}
sys.argv = sys.argv[:1]
import importlib.util
def lexpy():  # the pinyin function of the exam bank (class words first, then pypinyin)
    t = open(os.path.join(ROOT, 'tools/data/reading/exam_bank.py'), encoding='utf-8').read()
    a = t.index('# ---------- pinyin for the explanations'); b = t.index('def see(s)')
    g = {'json': json, 're': re, 'SRC': SRC}; exec('from pypinyin import lazy_pinyin, Style\n' + t[a:b], g); return g
G = lexpy(); py = G['py']; add = []; arw = {}; ars = {}; show = []
def put(l, h, p, e, c, sent=None, ic=None):
    if h in have: return
    add.append({'h': h, 'p': p, 'e': e, 'l': l, 'c': c, 'pos': '', 'ic': ic, 'also': [], 'k': 'chars'}); have.add(h)
    if sent: R['SENT'][h] = sent
rows = [r.split('|') for r in NEW.splitlines()]
for r in rows: G['LEX'].setdefault(r[1], r[2]); G['ALLOWED'].update(r[1]); arw[r[3]] = r[4]
G['LEX'].update({'爷爷': 'yéye', '奶奶': 'nǎinai', '在家': 'zài jiā', '不在': 'bú zài', '分': 'fēn', '分钟': 'fēnzhōng', '只': 'zhī', '几只': 'jǐ zhī', '一只': 'yì zhī', '王阿姨': 'Wáng āyí', '飞得': 'fēi de', '河边': 'hé biān', '树上': 'shù shang', '河上': 'hé shang', '天上': 'tiān shang', '七十': 'qīshí', '十八': 'shíbā', '十分': 'shí fēn', '吃不吃': 'chī bu chī', '不能': 'bù néng', '以后': 'yǐhòu', '后天': 'hòutiān', '长': 'cháng', '还有': 'hái yǒu', '打电话': 'dǎ diànhuà', '一斤': 'yì jīn', '不会': 'bú huì', '不太': 'bú tài', '一条': 'yì tiáo', '树': 'shù', '河里': 'hé li', '很多': 'hěn duō', '有意思': 'yǒu yìsi', '小狗': 'xiǎogǒu'})
for l, ws in REUSE.items():
    for h in ws.split():
        src = next(((d, w) for d in O for w in d['LIB'] if w['h'] == h), None); assert src, h
        s = next((d['SENT'][h] for d in O if h in d['SENT']), None); assert s, h
        put(l, h, src[1]['p'], {'点': "o'clock"}.get(h, src[1]['e']), 'core', s, src[1].get('ic'))
for l, h, p, e, a, *ss in rows:
    S = []
    for s in ss:
        z, en, ar = s.split('='); S.append([z, py(z), en]); ars[en] = ar; show.append(z + ' ' + S[-1][1])
    put(int(l), h, p, e, 'core', S)
for r in EX.splitlines():
    l, h, p, e, a = r.split('|'); arw[e] = a; put(int(l), h, p, e, 'ex', ic=EXPIC.get(h) and 'w:' + EXPIC[h])
R['LIB'] = sorted(R['LIB'] + add, key=lambda w: w['l'])
# inside a lesson: core words first, example characters last
R['LIB'] = [w for l in range(1, 10) for c in (0, 1) for w in R['LIB'] if w['l'] == l and (w['c'] == 'ex') == bool(c)]
for l, ns in NOTES.items():
    old = {n[0] for n in R['NOTES'][l]}; R['NOTES'][l] += [n for n in ns if n[0] not in old]
json.dump(R, open(os.path.join(SRC, 'data_R.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# Arabic: append to the translation tables
A = os.path.join(ROOT, 'tools/data/arabic')
for kind, new, n, k in (('words', arw, 4, 'w'), ('sents', ars, 6, 's')):
    en = [l.rstrip('\n').split('\t') for l in open(f'{A}/{kind}_en.tsv', encoding='utf-8') if l.strip()]; known = {r[2] for r in en}; i = max(int(r[0]) for r in en)
    with open(f'{A}/{kind}_en.tsv', 'a', encoding='utf-8') as f, open(f'{A}/{kind}_ar_{n}.tsv', 'a', encoding='utf-8') as g:
        for e, a in new.items():
            if e in known: continue
            i += 1; f.write(f'{i}\t-\t{e}\n'); g.write(f'{i}\t{a}\n')
print('added', len(add), {l: sum(w['l'] == l for w in add) for l in range(1, 5)}, '| lesson sizes', {l: sum(w['l'] == l and w['c'] != 'ex' for w in R['LIB']) for l in range(1, 10)})
print('unknown pinyin (fallback):', ' '.join(sorted(G['UNK']))); print('chars not in any class list:', ' '.join(sorted({c for s in show for c in s if G['isH'](c)} - G['ALLOWED'])))
print('\n'.join(show))
