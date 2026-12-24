"""Data for the presentation form "My information" (BANK.ME in data_S.json): names, countries, languages, cities, majors, jobs.

usage: python3 tools/data/speaking/profile.py            -> writes BANK.ME, prints every pinyin for checking
       python3 tools/data/speaking/profile.py jobs OUT    -> also writes audio jobs {"s":{sentence: pinyin}} to OUT
Pinyin comes from pypinyin + FIX. Names are the usual Chinese versions of foreign names.
"""
import json, os, re, sys
from pypinyin import lazy_pinyin, Style
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
P = os.path.join(REPO, 'src/data/data_S.json')
# readings that pypinyin gets wrong in foreign names (checked by hand)
CHARS = {'卜': 'bǔ', '勒': 'lè', '贾': 'jiǎ', '缪': 'miù', '塞': 'sài', '的': 'dì'}
WORDS = {'蒙古': 'měng gǔ', '柏柏': 'bó bó', '尔都': 'ěr dū', '满都': 'mǎn dū', '干达': 'gān dá', '什干': 'shí gān', '什凯': 'shí kǎi', '什哈': 'shí hā', '几内亚': 'jī nèi yà', '利佛': 'lì fó', '护士': 'hù shi'}
SPACED = {'沙特阿拉伯': '沙特 阿拉伯', '突尼斯市': '突尼斯 市', '吉布提市': '吉布提 市', '胡志明市': '胡志明 市', '国际贸易': '国际 贸易', '工商管理': '工商 管理', '市场营销': '市场 营销', '软件工程': '软件 工程', '旅游管理': '旅游 管理', '艺术设计': '艺术 设计', '家庭主妇': '家庭 主妇', '圣彼得堡': '圣 彼得堡', '圣保罗': '圣 保罗'}
def py(h, cap=False):
    if h in SPACED: h = SPACED[h]
    if ' ' in h: return ' '.join(py(x, cap) for x in h.split())
    s = lazy_pinyin(h, style=Style.TONE, v_to_u=True)
    for i, ch in enumerate(h):
        if ch in CHARS: s[i] = CHARS[ch]
    for w, v in WORDS.items():
        i = h.find(w)
        if i >= 0: s[i:i + len(w)] = v.split()
    o = s[0]
    for x in s[1:]: o += ("'" if x[0] in 'aāáǎàoōóǒòeēéěè' else '') + x
    return o[0].upper() + o[1:] if cap else o
# ---- names: Chinese = spellings (first one is shown) ----
M = """穆罕默德=Mohammed,Mohamed,Muhammad,Mohammad,Muhammed|艾哈迈德=Ahmed,Ahmad|阿里=Ali,Aly|奥萨马=Osama,Oussama,Usama|阿卜杜拉=Abdullah,Abdallah,Abdellah,Abdoulaye|优素福=Youssef,Yusuf,Yousef,Yousuf,Yusif,Youssouf|易卜拉欣=Ibrahim,Brahim,Ibrahima|哈桑=Hassan,Hasan,Hassane|侯赛因=Hussein,Hussain,Houssine,Hossein,Husain|奥马尔=Omar,Umar,Oumar,Umer|哈立德=Khalid,Khaled|卡里姆=Karim,Kareem|阿明=Amin,Amine,Ameen|阿尤布=Ayoub,Ayub,Ayyoub|哈姆扎=Hamza,Hamzah|比拉勒=Bilal,Belal|赛义德=Said,Saeed,Sayed,Syed,Saad|拉希德=Rashid,Rachid,Rasheed|萨米尔=Samir,Sameer|亚辛=Yassin,Yassine,Yasin,Yaseen|伊利亚斯=Ilyas,Ilias,Elias,Ilyass|扎卡里亚=Zakaria,Zakariya,Zakariae|阿纳斯=Anas,Anass|伊斯梅尔=Ismail,Ismael,Smail|穆斯塔法=Mustafa,Mostafa,Mustapha|马哈茂德=Mahmoud,Mahmud,Mahmood|塔里克=Tariq,Tarik,Tarek|法赫德=Fahd,Fahad|贾马尔=Jamal,Gamal|纳赛尔=Nasser,Nasir,Nacer|萨利赫=Saleh,Salih,Salah|阿卜杜勒加富尔=Abdelghafour,Abdulghafoor|瓦利德=Walid,Waleed,Oualid|迈赫迪=Mehdi,Mahdi,El Mehdi|伊姆兰=Imran,Imrane|里达=Reda,Rida,Redha|苏莱曼=Suleiman,Soulaimane,Souleymane,Sulaiman,Solomon|阿迪勒=Adil,Adel|奥斯曼=Osman,Usman,Othman,Ousmane,Otmane|伊斯拉姆=Islam,Islame,Eslam|安瓦尔=Anwar,Anouar|哈基姆=Hakim,Hakeem|亚历山大=Alexander,Alexandre,Aleksandr,Alex|伊万=Ivan|德米特里=Dmitry,Dmitri,Dmitrii,Dmitriy|谢尔盖=Sergey,Sergei|安德烈=Andrey,Andrei,Andre|弗拉基米尔=Vladimir|米哈伊尔=Mikhail|尼古拉=Nikolai,Nikolay|尼古拉斯=Nicolas,Nicholas|阿列克谢=Alexey,Aleksei,Aleksey|大卫=David,Daoud|约翰=John,Jean|丹尼尔=Daniel|迈克尔=Michael,Mike|詹姆斯=James|彼得=Peter|保罗=Paul,Paulo,Pablo|马克=Mark,Marc|托马斯=Thomas,Tomas|约瑟夫=Joseph,Josef|凯文=Kevin|帕特里克=Patrick|埃里克=Eric,Erik|塞缪尔=Samuel|马丁=Martin|尼克=Nick"""
W = """法蒂玛=Fatima,Fatma,Fatimah,Fatoumata,Fatima Zahra|阿伊莎=Aisha,Aicha,Ayesha,Aysha,Aïcha|萨拉=Sara,Sarah,Sarra|玛丽亚姆=Maryam,Mariam,Meryem,Meriem,Mariama|娜迪亚=Nadia,Nadya|哈贾尔=Hajar,Hagar|萨尔玛=Salma,Selma|扎赫拉=Zahra,Zohra|泽娜布=Zainab,Zaynab,Zineb,Zeinab|阿米拉=Amira|莱拉=Leila,Layla,Laila|努尔=Nour,Noor,Nur|哈夫萨=Hafsa,Hafasa|伊曼=Iman,Imane,Eman|萨米拉=Samira|拉尼娅=Rania,Raniya|亚斯明=Yasmine,Yasmin,Jasmine,Yasmina|希巴=Hiba,Heba|阿雅=Aya,Ayah|哈迪贾=Khadija,Khadijah|哈娜=Hana,Hanaa,Hannah,Hanna|苏迈娅=Sumaya,Soumaya,Sumayya,Somaya|阿米娜=Amina,Aminata,Ameena|卡丽玛=Karima|马拉克=Malak|多哈=Doha,Duha|安娜=Anna,Ana|玛丽亚=Maria,Mariya|叶卡捷琳娜=Ekaterina,Katerina,Yekaterina|娜塔莎=Natasha,Natalia,Natalya|奥尔加=Olga|伊琳娜=Irina|阿纳斯塔西娅=Anastasia,Anastasiia|达里娅=Daria,Darya|索菲娅=Sofia,Sophia,Sofiya,Sophie|玛丽=Mary,Marie|艾玛=Emma,Asma,Asmae|莎莉=Sally|伊丽莎白=Elizabeth|露西=Lucy,Lucie|艾米丽=Emily,Emilie|格蕾丝=Grace|朱莉娅=Julia,Yulia,Julie|维多利亚=Victoria,Viktoria|戴安娜=Diana,Dayana"""
def names(t): return [[z, py(z, True), [e.strip() for e in s.split(',')]] for z, s in (x.split('=') for x in t.split('|'))]
W = W.replace('Emma,Asma,Asmae', 'Emma') + '|阿斯玛=Asma,Asmae,Asmaa,Assma'
# ---- countries: zh, English name, "I am …", main languages ----
C = """摩洛哥,Morocco,Moroccan,阿 法 柏|阿尔及利亚,Algeria,Algerian,阿 法|突尼斯,Tunisia,Tunisian,阿 法|埃及,Egypt,Egyptian,阿|利比亚,Libya,Libyan,阿|苏丹,Sudan,Sudanese,阿|毛里塔尼亚,Mauritania,Mauritanian,阿 法|也门,Yemen,Yemeni,阿|约旦,Jordan,Jordanian,阿|叙利亚,Syria,Syrian,阿|伊拉克,Iraq,Iraqi,阿|黎巴嫩,Lebanon,Lebanese,阿 法|巴勒斯坦,Palestine,Palestinian,阿|沙特阿拉伯,Saudi Arabia,Saudi,阿|伊朗,Iran,Iranian,波|土耳其,Turkey,Turkish,土|俄罗斯,Russia,Russian,俄|乌克兰,Ukraine,Ukrainian,乌克 俄|白俄罗斯,Belarus,Belarusian,俄|哈萨克斯坦,Kazakhstan,Kazakh,哈 俄|乌兹别克斯坦,Uzbekistan,Uzbek,乌兹 俄|吉尔吉斯斯坦,Kyrgyzstan,Kyrgyz,吉 俄|塔吉克斯坦,Tajikistan,Tajik,塔 俄|土库曼斯坦,Turkmenistan,Turkmen,土库 俄|蒙古国,Mongolia,Mongolian,蒙|巴基斯坦,Pakistan,Pakistani,乌尔 英|印度,India,Indian,印地 英|孟加拉国,Bangladesh,Bangladeshi,孟|斯里兰卡,Sri Lanka,Sri Lankan,英|尼泊尔,Nepal,Nepali,尼|阿富汗,Afghanistan,Afghan,波|泰国,Thailand,Thai,泰|越南,Vietnam,Vietnamese,越|老挝,Laos,Lao,老|柬埔寨,Cambodia,Cambodian,高|缅甸,Myanmar,Burmese,缅|印度尼西亚,Indonesia,Indonesian,印尼|马来西亚,Malaysia,Malaysian,马来 英|菲律宾,Philippines,Filipino,英|韩国,South Korea,Korean,韩|日本,Japan,Japanese,日|法国,France,French,法|意大利,Italy,Italian,意|西班牙,Spain,Spanish,西|德国,Germany,German,德|英国,United Kingdom,British,英|美国,United States,American,英|加拿大,Canada,Canadian,英 法|巴西,Brazil,Brazilian,葡|哥伦比亚,Colombia,Colombian,西|墨西哥,Mexico,Mexican,西|加纳,Ghana,Ghanaian,英|尼日利亚,Nigeria,Nigerian,英|肯尼亚,Kenya,Kenyan,斯 英|坦桑尼亚,Tanzania,Tanzanian,斯 英|埃塞俄比亚,Ethiopia,Ethiopian,英|喀麦隆,Cameroon,Cameroonian,法 英|塞内加尔,Senegal,Senegalese,法|科特迪瓦,Côte d'Ivoire,Ivorian,法|马里,Mali,Malian,法|几内亚,Guinea,Guinean,法|贝宁,Benin,Beninese,法|多哥,Togo,Togolese,法|加蓬,Gabon,Gabonese,法|乍得,Chad,Chadian,法 阿|尼日尔,Niger,Nigerien,法|刚果,Congo,Congolese,法|卢旺达,Rwanda,Rwandan,英 法|布隆迪,Burundi,Burundian,法|乌干达,Uganda,Ugandan,英|赞比亚,Zambia,Zambian,英|津巴布韦,Zimbabwe,Zimbabwean,英|南非,South Africa,South African,英|马达加斯加,Madagascar,Malagasy,法|安哥拉,Angola,Angolan,葡|莫桑比克,Mozambique,Mozambican,葡|索马里,Somalia,Somali,阿|吉布提,Djibouti,Djiboutian,法 阿|科摩罗,Comoros,Comorian,法 阿"""
L = dict(阿='阿拉伯语,Arabic', 法='法语,French', 英='英语,English', 柏='柏柏尔语,Amazigh (Berber)', 西='西班牙语,Spanish', 俄='俄语,Russian', 乌尔='乌尔都语,Urdu', 印地='印地语,Hindi', 波='波斯语,Persian', 土='土耳其语,Turkish', 哈='哈萨克语,Kazakh', 乌兹='乌兹别克语,Uzbek', 吉='吉尔吉斯语,Kyrgyz', 塔='塔吉克语,Tajik', 土库='土库曼语,Turkmen', 乌克='乌克兰语,Ukrainian', 蒙='蒙古语,Mongolian', 孟='孟加拉语,Bengali', 尼='尼泊尔语,Nepali', 泰='泰语,Thai', 越='越南语,Vietnamese', 老='老挝语,Lao', 高='高棉语,Khmer', 缅='缅甸语,Burmese', 印尼='印尼语,Indonesian', 马来='马来语,Malay', 韩='韩语,Korean', 日='日语,Japanese', 葡='葡萄牙语,Portuguese', 意='意大利语,Italian', 德='德语,German', 斯='斯瓦希里语,Swahili')
LK = list(L)
LANG = [[z, py(z, True), e] for z, e in (v.split(',') for v in L.values())]
CTRY = [[z, py(z, True), e, d, [LK.index(k) for k in l.split()]] for z, e, d, l in (x.split(',') for x in C.split('|'))]
CITY = """丹吉尔=Tangier,Tanger|卡萨布兰卡=Casablanca|拉巴特=Rabat|马拉喀什=Marrakesh,Marrakech|非斯=Fes,Fez|阿加迪尔=Agadir|得土安=Tetouan|梅克内斯=Meknes|乌季达=Oujda|米德勒特=Midelt|纳祖尔=Nador|胡塞马=Al Hoceima|盖尼特拉=Kenitra|阿尔及尔=Algiers,Alger|奥兰=Oran|突尼斯市=Tunis|开罗=Cairo|亚历山大=Alexandria|的黎波里=Tripoli|喀土穆=Khartoum|努瓦克肖特=Nouakchott|萨那=Sanaa|亚丁=Aden|安曼=Amman|大马士革=Damascus|巴格达=Baghdad|贝鲁特=Beirut|加沙=Gaza|利雅得=Riyadh|吉达=Jeddah|德黑兰=Tehran|伊斯坦布尔=Istanbul|安卡拉=Ankara|莫斯科=Moscow|圣彼得堡=Saint Petersburg|喀山=Kazan|基辅=Kyiv,Kiev|明斯克=Minsk|阿拉木图=Almaty|阿斯塔纳=Astana|塔什干=Tashkent|撒马尔罕=Samarkand|比什凯克=Bishkek|杜尚别=Dushanbe|阿什哈巴德=Ashgabat|乌兰巴托=Ulaanbaatar|伊斯兰堡=Islamabad|卡拉奇=Karachi|拉合尔=Lahore|白沙瓦=Peshawar|新德里=New Delhi,Delhi|孟买=Mumbai|达卡=Dhaka|吉大港=Chittagong|科伦坡=Colombo|加德满都=Kathmandu|喀布尔=Kabul|曼谷=Bangkok|清迈=Chiang Mai|河内=Hanoi|胡志明市=Ho Chi Minh City|万象=Vientiane|金边=Phnom Penh|仰光=Yangon|曼德勒=Mandalay|雅加达=Jakarta|泗水=Surabaya|吉隆坡=Kuala Lumpur|马尼拉=Manila|首尔=Seoul|釜山=Busan|东京=Tokyo|大阪=Osaka|巴黎=Paris|马赛=Marseille|罗马=Rome|米兰=Milan|马德里=Madrid|巴塞罗那=Barcelona|柏林=Berlin|伦敦=London|纽约=New York|多伦多=Toronto|圣保罗=São Paulo,Sao Paulo|波哥大=Bogotá,Bogota|墨西哥城=Mexico City|阿克拉=Accra|库马西=Kumasi|拉各斯=Lagos|阿布贾=Abuja|内罗毕=Nairobi|达累斯萨拉姆=Dar es Salaam|亚的斯亚贝巴=Addis Ababa|雅温得=Yaoundé,Yaounde|杜阿拉=Douala|达喀尔=Dakar|阿比让=Abidjan|巴马科=Bamako|科纳克里=Conakry|科托努=Cotonou|洛美=Lomé,Lome|利伯维尔=Libreville|恩贾梅纳=N'Djamena,Ndjamena|尼亚美=Niamey|金沙萨=Kinshasa|布拉柴维尔=Brazzaville|基加利=Kigali|布琼布拉=Bujumbura|坎帕拉=Kampala|卢萨卡=Lusaka|哈拉雷=Harare|约翰内斯堡=Johannesburg|开普敦=Cape Town|塔那那利佛=Antananarivo|罗安达=Luanda|马普托=Maputo|摩加迪沙=Mogadishu|吉布提市=Djibouti|莫罗尼=Moroni"""
MAJ = '汉语,Chinese|国际贸易,international trade|经济,economics|金融,finance|会计,accounting|工商管理,business administration|市场营销,marketing|计算机,computer science|自动化,automation|软件工程,software engineering|医学,medicine|法律,law|旅游管理,tourism management|艺术设计,art and design'
JOB = '老师,a teacher|医生,a doctor|司机,a driver|商人,a businessperson|工程师,an engineer|警察,a police officer|护士,a nurse|农民,a farmer|工人,a worker|厨师,a cook|律师,a lawyer|会计,an accountant|公务员,a civil servant|店员,a shop assistant|军人,a soldier|家庭主妇,a housewife'
SUR = '王李张刘陈杨黄赵吴周徐孙马朱胡郭何高林罗郑梁谢宋唐许邓韩冯曹彭曾肖田董袁潘于蒋蔡余杜叶程苏魏吕丁任沈姚卢姜崔钟谭陆汪范金石廖贾夏韦付方白邹孟熊秦邱江尹薛闫段雷侯龙史陶黎贺顾毛郝龚邵万钱严覃武戴莫孔向汤'
GIV = '安宝北斌冰波博才昌超朝晨成诚川春聪达大丹德迪东冬栋恩尔飞菲芬丰枫凤福刚光国海涵航浩豪和恒红宏洪华欢辉慧吉佳家嘉建健江杰洁静晶景俊凯康可兰乐雷蕾立丽利莉力莲亮林琳灵玲龙露路伦美萌梦米敏明铭娜南楠妮宁诺鹏平萍琪奇琦强巧青清晴庆秋然仁荣蓉如瑞瑟森莎珊少诗世书舒思斯松素涛天婷通万薇巍维伟伟文雯希曦霞仙贤香翔晓小笑心欣新星兴秀轩雪雅亚彦艳燕阳洋瑶一依怡义艺毅英莹颖永勇友宇雨玉语元源远月悦云泽哲珍真振正志智中竹子紫自阿艾爱奥巴比查卡拉马玛麦尼帕萨塞沙塔特瓦扎里姆法哈穆罕默优易卜桑因立克基希纳夫伊耶'
CH = {}
for ch in SUR + GIV: CH.setdefault(ch, lazy_pinyin(ch, style=Style.TONE)[0])
CH.update({'曾': 'zēng', '任': 'rén', '朝': 'cháo', '乐': 'lè', '会': 'huì', '贾': 'jiǎ', '石': 'shí', '和': 'hé', '查': 'chá', '万': 'wàn', '覃': 'qín', '尹': 'yǐn', '子': 'zǐ', '塞': 'sài', '卜': 'bǔ', '仙': 'xiān'})
two = lambda t: [[z, py(z), e] for z, e in (x.split(',', 1) for x in t.split('|'))]
def cap(z): return [z, py(z, True)]
ME = {'NM': names(M), 'NW': names(W), 'C': CTRY, 'L': LANG, 'CITY': [cap(z) + [s.split(',')] for z, s in (x.split('=') for x in CITY.split('|'))],
      'MAJ': two(MAJ), 'JOB': two(JOB), 'CH': ' '.join(k + v for k, v in CH.items()), 'SUR': SUR}
ME['MAJ'][0][1] = 'Hànyǔ'
D = json.load(open(P, encoding='utf-8')); D['BANK']['ME'] = ME
AR = '''Fill in your name, age, country, family… once. The app puts them in your talks.=املأ اسمك وعمرك وبلدك وعائلتك… مرة واحدة، والتطبيق يضعها في عروضك.
Fill in what you want, you can leave fields empty.=املأ ما تريد، ويمكنك ترك بعض الخانات فارغة.
Saved only on this device.=تُحفظ المعلومات على هذا الجهاز فقط.
First name=الاسم الشخصي
Chinese name (if you have one)=الاسم الصيني (إن وُجد)
Gender=الجنس
Age=العمر
Birthday=تاريخ الميلاد
Country=البلد
City (home)=المدينة (المنزل)
Time in China=المدة في الصين
Languages I speak=اللغات التي أتحدثها
Future major=التخصص المستقبلي
Hobby 1=الهواية 1
Hobby 2=الهواية 2
Speaking teacher (surname)=أستاذ المحادثة (اللقب)
A good friend (name)=صديق مقرّب (الاسم)
Older brothers=الإخوة الأكبر
Younger brothers=الإخوة الأصغر
Older sisters=الأخوات الأكبر
Younger sisters=الأخوات الأصغر
People in my family=عدد أفراد العائلة
Name=الاسم
Job=المهنة
Favourite food=الطعام المفضل
Favourite drink=المشروب المفضل
A dish I can cook=طبق أستطيع طبخه'''
for x in AR.split('\n'):
    k, v = x.split('=', 1); D['BANK']['PRESAR'][k] = v
json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(ME['NM']), len(ME['NW']), len(CTRY), len(ME['CITY']), 'bytes', len(json.dumps(ME, ensure_ascii=False).encode()))
for k in ('NM', 'NW', 'C', 'L', 'CITY', 'MAJ', 'JOB'): print(k, ' '.join(x[0] + x[1] for x in ME[k]))
print(ME['CH'])
if len(sys.argv) > 2:
    from numpy import arange
    def num(n): z = '零一二三四五六七八九十'; return z[n] if n <= 10 else ('' if n < 20 else z[n // 10]) + '十' + (z[n % 10] if n % 10 else '')
    s = {}
    def a(z): s[z] = None
    for x in ME['NM'] + ME['NW']: s[f'我叫{x[0]}。'] = f'Wǒ jiào {x[1]}.'
    for x in CTRY: s[f'我是{x[0]}人。'] = f'Wǒ shì {x[1]} rén.'
    for n in range(16, 36): a(f'我今年{num(n)}岁。')
    for x in ME['CITY']: s[f'我家在{x[0]}。'] = f'Wǒ jiā zài {x[1]}.'
    for x in ME['MAJ']: s[f'我以后想学习{x[0]}。'] = f'Wǒ yǐhòu xiǎng xuéxí {x[1]}.'
    for t in ('一个月', '两个月', '三个月', '四个月', '半年', '一年', '两年', '三年'): a(f'我来中国{t}了。')
    a('我是男生。'); a('我是女生。'); a('我没有兄弟姐妹。')
    json.dump({'s': s, 'w': {}}, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('jobs', len(s))
