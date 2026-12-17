# Word library, Lessons 1-9, checked against 初级听力 I (练习与活动) PDF.
# c: core = 生词, name = 专名, cls = 课堂用语, pic = 我也知道 picture words, num = numbers/money
# ic: picture id (None = no picture)
L = []
def add(l, c, rows):
    for r in rows:
        h, p, pos, e = r[:4]
        ic = r[4] if len(r) > 4 else None
        L.append(dict(h=h, p=p, pos=pos, e=e, l=l, c=c, ic=ic))

TITLES = {1:("你好","Nǐ hǎo","Hello"),2:("你是哪国人","Nǐ shì nǎ guó rén","Which country are you from"),
3:("你叫什么名字","Nǐ jiào shénme míngzi","What's your name"),4:("这是什么","Zhè shì shénme","What's this"),
5:("你有几本词典","Nǐ yǒu jǐ běn cídiǎn","How many dictionaries do you have"),6:("苹果多少钱一斤","Píngguǒ duōshao qián yì jīn","How much is half a kilo of apples"),
7:("留学生楼在哪儿","Liúxuéshēng lóu zài nǎr","Where is the international student building"),8:("今天星期几","Jīntiān xīngqī jǐ","What day is it today"),
9:("你每天几点起床","Nǐ měi tiān jǐ diǎn qǐchuáng","When do you get up every day")}

# ---------- Lesson 1 ----------
add(1,'core',[("你","nǐ","pron.","you","you1"),("好","hǎo","adj.","good, well, fine, OK","good"),("你们","nǐmen","pron.","you (plural)","you2"),
 ("您","nín","pron.","you (polite)","you1"),("你好","nǐ hǎo","","hello, how are you","wave"),("您好","nín hǎo","","hello (polite)","wave")])
add(1,'pic',[("马","mǎ","n.","horse","horse"),("虎","hǔ","n.","tiger","tiger"),("鹅","é","n.","goose","goose"),("鱼","yú","n.","fish","fish"),
 ("葡萄","pútao","n.","grapes","grapes"),("桃","táo","n.","peach","peach"),("可口可乐","Kěkǒukělè","n.","Coca-Cola","cola"),
 ("巧克力","qiǎokèlì","n.","chocolate","choc"),("奥林匹克","Àolínpǐkè","n.","Olympic (Games)","olympic"),("芒果","mángguǒ","n.","mango","mango"),
 ("加拿大","Jiānádà","n.","Canada","fl_ca")])
# ---------- Lesson 2 ----------
add(2,'core',[("早上","zǎoshang","n.","morning, early morning","sunrise"),("早上好","zǎoshang hǎo","","good morning","sunrise"),("是","shì","v.","to be (am / is / are)",None),
 ("哪","nǎ","pron.","which, what",None),("国","guó","n.","country, nation","globe"),("人","rén","n.","person, people","person"),("我","wǒ","pron.","I, me","me"),
 ("我们","wǒmen","pron.","we, us","we"),("他","tā","pron.","he, him","man"),("她","tā","pron.","she, her","woman"),("他们","tāmen","pron.","they, them","we"),
 ("老师","lǎoshī","n.","teacher","teacher")])
add(2,'name',[("英国","Yīngguó","","United Kingdom","fl_uk"),("美国","Měiguó","","USA","fl_us"),("中国","Zhōngguó","","China","fl_cn")])
add(2,'cls',[("上课","shàngkè","","Class begins.","classroom"),("跟我读","gēn wǒ dú","","Read after me.",None),("听我发音","tīng wǒ fāyīn","","Listen to my pronunciation.","ear"),
 ("很好","hěn hǎo","","Very good.","good"),("下课","xiàkè","","Class is over.","bell")])
add(2,'pic',[("菠萝","bōluó","n.","pineapple","pineapple"),("草莓","cǎoméi","n.","strawberry","strawberry"),("苹果","píngguǒ","n.","apple","apple"),
 ("袜子","wàzi","n.","socks","socks"),("裤子","kùzi","n.","trousers","trousers"),("衬衫","chènshān","n.","shirt","shirt")])
# ---------- Lesson 3 ----------
add(3,'core',[("姓","xìng","v.","to be surnamed; surname",None),("什么","shénme","pron.","what",None),("叫","jiào","v.","to call, to be called",None),
 ("名字","míngzi","n.","name","nametag"),("呢","ne","part.","…and you? (question particle)",None),("请问","qǐngwèn","v.","may I ask…",None),
 ("请","qǐng","v.","please",None),("问","wèn","v.","to ask","ask"),("贵姓","guìxìng","n.","your (honorable) surname",None)])
add(3,'name',[("山田佑","Shāntián Yòu","","Yu Yamada (Japanese student)",None),("日本","Rìběn","","Japan","fl_jp"),("李美丽","Lǐ Měilì","","Li Meili (American student)",None),("张","Zhāng","","Zhang (a Chinese surname)",None)])
add(3,'cls',[("打开书","dǎkāi shū","","Open the book.","openbook"),("听录音","tīng lùyīn","","Listen to the recording.","ear"),("听清了吗","tīngqīng le ma","","Did you hear it clearly?",None),
 ("有问题吗","yǒu wèntí ma","","Any questions?","ask"),("再念一遍","zài niàn yí biàn","","Please read it again.",None)])
add(3,'num',[("一","yī","num.","one (1)","n1"),("二","èr","num.","two (2)","n2"),("三","sān","num.","three (3)","n3"),("四","sì","num.","four (4)","n4"),("五","wǔ","num.","five (5)","n5"),
 ("六","liù","num.","six (6)","n6"),("七","qī","num.","seven (7)","n7"),("八","bā","num.","eight (8)","n8"),("九","jiǔ","num.","nine (9)","n9"),("十","shí","num.","ten (10)","n10")])
add(3,'pic',[("面包","miànbāo","n.","bread","bread"),("牛奶","niúnǎi","n.","milk","milk"),("鸡蛋","jīdàn","n.","egg","egg"),("鞋","xié","n.","shoes","shoes"),
 ("T恤衫","T xùshān","n.","T-shirt","tshirt"),("毛衣","máoyī","n.","sweater","sweater")])
# ---------- Lesson 4 ----------
add(4,'core',[("这","zhè","pron.","this",None),("书","shū","n.","book","book"),("那","nà","pron.","that",None),("也","yě","adv.","also, too",None),
 ("吗","ma","part.","yes/no question particle",None),("不","bù","adv.","not, no","no"),("面包","miànbāo","n.","bread","bread"),("苹果","píngguǒ","n.","apple","apple"),
 ("咖啡","kāfēi","n.","coffee","coffee"),("茶","chá","n.","tea","tea"),("汽车","qìchē","n.","car","car"),("词典","cídiǎn","n.","dictionary","dict"),
 ("谁","shéi","pron.","who, whom",None),("同学","tóngxué","n.","classmate, schoolmate","we"),("的","de","part.","'s (possessive)",None),("英语","Yīngyǔ","n.","English (language)","fl_uk")])
add(4,'name',[("汉语","Hànyǔ","","Chinese (language)","fl_cn")])
add(4,'pic',[("香蕉","xiāngjiāo","n.","banana","banana"),("西瓜","xīguā","n.","watermelon","watermelon"),("裙子","qúnzi","n.","skirt","skirt"),
 ("短裤","duǎnkù","n.","shorts","shorts"),("帽子","màozi","n.","hat, cap","cap")])
# ---------- Lesson 5 ----------
add(5,'core',[("有","yǒu","v.","to have; there is",None),("几","jǐ","num.","how many (small number)",None),("本","běn","m.","measure word for books","book"),
 ("两","liǎng","num.","two (before a measure word)",None),("都","dōu","adv.","all, both",None),("多少","duōshao","pron.","how many, how much",None),
 ("个","gè","m.","general measure word",None),("朋友","péngyou","n.","friend","friends"),("班","bān","n.","class (group of students)","classroom"),
 ("男","nán","adj.","male","man"),("女","nǚ","adj.","female","woman"),("留学生","liúxuéshēng","n.","international student","student"),("和","hé","conj.","and",None),
 ("件","jiàn","m.","measure word for tops (shirts, sweaters)","shirt"),("条","tiáo","m.","measure word for long things (trousers, roads, rivers)","trousers")])
add(5,'name',[("德国","Déguó","","Germany","fl_de"),("越南","Yuènán","","Vietnam","fl_vn")])
add(5,'num',[("一百","yìbǎi","num.","one hundred (100)","n100")])
add(5,'pic',[("饺子","jiǎozi","n.","dumplings","dumpling"),("橙子","chéngzi","n.","orange","orange"),("包子","bāozi","n.","steamed stuffed bun","baozi"),
 ("盘子","pánzi","n.","plate","plate"),("碗","wǎn","n.","bowl","bowl"),("棉衣","miányī","n.","cotton-padded jacket","jacket"),("黄瓜","huángguā","n.","cucumber","cucumber"),
 ("围巾","wéijīn","n.","scarf","scarf"),("领带","lǐngdài","n.","tie","tie"),("毛巾","máojīn","n.","towel","towel"),("路","lù","n.","road","road"),("河","hé","n.","river","river")])
# ---------- Lesson 6 ----------
add(6,'core',[("钱","qián","n.","money","money"),("斤","jīn","m.","jin (half a kilogram)","scale"),("块","kuài","m.","kuai (yuan, spoken)","money"),("梨","lí","n.","pear","pear"),
 ("买","mǎi","v.","to buy","cart"),("一共","yígòng","adv.","altogether, in all",None),("找","zhǎo","v.","to give change; to look for (L7)","coins"),("西瓜","xīguā","n.","watermelon","watermelon"),
 ("真","zhēn","adv.","really",None),("贵","guì","adj.","expensive","expensive"),("种","zhǒng","m.","kind, type",None),("毛","máo","m.","mao (0.10 yuan)","coins"),
 ("的","de","part.","of ('s)",None),("特别","tèbié","adv.","very, especially",None),("好吃","hǎochī","adj.","tasty, delicious","yum"),("便宜","piányi","adj.","cheap","cheap"),
 ("甜","tián","adj.","sweet","sweet"),("一定","yídìng","adv.","surely, must",None),("元","yuán","m.","yuan (written form)","money"),("分","fēn","m.","fen (0.01 yuan); minute (L9)","coins")])
add(6,'name',[("人民币","Rénmínbì","","RMB, Chinese currency","money")])
add(6,'pic',[("西红柿","xīhóngshì","n.","tomato","tomato"),("荔枝","lìzhī","n.","lychee","lychee"),("猕猴桃","míhóutáo","n.","kiwi fruit","kiwi")])
# ---------- Lesson 7 ----------
add(7,'core',[("吧","ba","part.","let's… (mild suggestion)",None),("楼","lóu","n.","building","building"),("在","zài","v.","to be at (a place)","pin"),
 ("哪儿","nǎr","pron.","where","where"),("前边","qiánbian","n.","front","d_front"),("后边","hòubian","n.","back, behind","d_back"),("东边","dōngbian","n.","east","d_east"),
 ("西边","xībian","n.","west","d_west"),("南边","nánbian","n.","south","d_south"),("北边","běibian","n.","north","d_north"),("里边","lǐbian","n.","inside","d_in"),
 ("外边","wàibian","n.","outside","d_out"),("体育馆","tǐyùguǎn","n.","gymnasium","gym"),("旁边","pángbiān","n.","beside, next to","d_side"),("就","jiù","adv.","exactly, just",None),
 ("一起","yìqǐ","adv.","together","friends"),("去","qù","v.","to go","go"),("学生","xuésheng","n.","student","student"),("认识","rènshi","v.","to know (a person)","handshake"),
 ("很","hěn","adv.","very, quite",None),("高兴","gāoxìng","adj.","happy, pleased","happy"),("超市","chāoshì","n.","supermarket","market"),("那儿","nàr","pron.","there","there"),
 ("看","kàn","v.","to see, to read, to watch","eye"),("这儿","zhèr","pron.","here","here"),("图书馆","túshūguǎn","n.","library","library"),("银行","yínháng","n.","bank","bank"),
 ("商场","shāngchǎng","n.","department store, mall","mall"),("远","yuǎn","adj.","far","far"),("地方","dìfang","n.","place","pin")])
add(7,'name',[("王英","Wáng Yīng","","Wang Ying (Chinese student)",None),("中国银行","Zhōngguó Yínháng","","Bank of China","bank")])
add(7,'pic',[("支","zhī","m.","measure word for pens","pen"),("笔","bǐ","n.","pen","pen"),("张","zhāng","m.","measure word for flat things","paper"),("纸","zhǐ","n.","paper","paper"),
 ("报纸","bàozhǐ","n.","newspaper","newspaper"),("地图","dìtú","n.","map","map"),("画儿","huàr","n.","painting, picture","painting"),("卡","kǎ","n.","card","card"),
 ("光盘","guāngpán","n.","CD, disc","cd"),("桌子","zhuōzi","n.","table, desk","table"),("床","chuáng","n.","bed","bed"),("肉","ròu","n.","meat","meat"),
 ("饼干","bǐnggān","n.","biscuit, cookie","biscuit"),("蛋糕","dàngāo","n.","cake","cake"),("双","shuāng","m.","pair (shoes, socks, chopsticks)","socks"),("筷子","kuàizi","n.","chopsticks","chopsticks")])
# ---------- Lesson 8 ----------
add(8,'core',[("今天","jīntiān","n.","today","cal_today"),("月","yuè","n.","month","calendar"),("号","hào","m.","date (day of the month)","calendar"),("星期","xīngqī","n.","week","week"),
 ("星期一","xīngqīyī","n.","Monday","wd1"),("星期二","xīngqī'èr","n.","Tuesday","wd2"),("星期三","xīngqīsān","n.","Wednesday","wd3"),("星期四","xīngqīsì","n.","Thursday","wd4"),
 ("星期五","xīngqīwǔ","n.","Friday","wd5"),("星期六","xīngqīliù","n.","Saturday","wd6"),("星期天","xīngqītiān","n.","Sunday","wd7"),("星期日","xīngqīrì","n.","Sunday (formal)","wd7"),
 ("明天","míngtiān","n.","tomorrow","cal_tomorrow"),("上午","shàngwǔ","n.","morning (before noon)","morning"),("课","kè","n.","class, lesson, course","classroom"),
 ("没有","méiyǒu","v.","not have; there is no","no"),("妈妈","māma","n.","mother","mother"),("来","lái","v.","to come","come"),("对","duì","adj.","right, correct","right"),
 ("哦","ò","int.","oh (I see)",None),("后天","hòutiān","n.","the day after tomorrow","cal_after"),("下午","xiàwǔ","n.","afternoon","afternoon"),("想","xiǎng","v.","to want to; to think","think"),
 ("书店","shūdiàn","n.","bookshop","bookshop"),("以后","yǐhòu","n.","after, later",None),("时间","shíjiān","n.","time","clock"),("行","xíng","v.","OK, all right","right"),
 ("对不起","duìbuqǐ","v.","sorry","sorry")])
add(8,'cls',[("口语","kǒuyǔ","n.","speaking (class)",None),("综合","zōnghé","n.","comprehensive (class)",None),("听力","tīnglì","n.","listening (class)","ear"),
 ("写字","xiězì","v.","writing characters","pen"),("音乐","yīnyuè","n.","music","music"),("电影","diànyǐng","n.","film, movie","film")])
add(8,'pic',[("馒头","mántou","n.","steamed bun (plain)","mantou"),("米饭","mǐfàn","n.","cooked rice","rice"),("粽子","zòngzi","n.","zongzi (sticky rice dumpling)","zongzi")])
# ---------- Lesson 9 ----------
add(9,'core',[("每天","měi tiān","","every day","calendar"),("每","měi","pron.","every, each",None),("天","tiān","n.","day","sun"),("点","diǎn","m.","o'clock","clock"),
 ("点钟","diǎnzhōng","m.","o'clock","clock"),("起床","qǐchuáng","v.","to get up","getup"),("分钟","fēnzhōng","m.","minute(s)","clock"),("吃","chī","v.","to eat","eat"),
 ("饭","fàn","n.","meal","rice"),("早饭","zǎofàn","n.","breakfast","breakfast"),("午饭","wǔfàn","n.","lunch","lunch"),("晚饭","wǎnfàn","n.","supper, dinner","dinner"),
 ("早餐","zǎocān","n.","breakfast (formal)","breakfast"),("午餐","wǔcān","n.","lunch (formal)","lunch"),("晚餐","wǎncān","n.","dinner (formal)","dinner"),
 ("为什么","wèi shénme","","why",None),("有时候","yǒu shíhou","","sometimes",None),("上课","shàngkè","v.","to go to class; class begins","classroom"),("教室","jiàoshì","n.","classroom","classroom"),
 ("半","bàn","num.","half","t_half"),("现在","xiànzài","n.","now","clock"),("差","chà","v.","to be short of (差五分八点 = 7:55)","t_cha"),("刻","kè","m.","quarter (of an hour)","t_quarter"),
 ("要","yào","aux.","to want to, to need to",None),("裤子","kùzi","n.","trousers","trousers"),("还","hái","adv.","still, also, in addition",None),("经常","jīngcháng","adv.","often",None),
 ("常常","chángcháng","adv.","often",None),("晚上","wǎnshang","n.","evening, night","night"),("学习","xuéxí","v.","to study","study"),("上网","shàngwǎng","v.","to go online","laptop"),
 ("可以","kěyǐ","aux.","can, may",None)])
add(9,'name',[("林小弟","Lín Xiǎodì","","Lin Xiaodi (Chinese student)",None),("韩国","Hánguó","","South Korea","fl_kr")])
add(9,'pic',[("木瓜","mùguā","n.","papaya","papaya"),("石榴","shíliu","n.","pomegranate","pomegranate"),("葡萄酒","pútaojiǔ","n.","wine","wine")])

# ---- merge duplicates: keep first entry, record extra lessons ----
seen = {}; OUT = []
for w in L:
    if w['h'] in seen:
        o = seen[w['h']]
        if o['c'] == 'pic' and w['c'] != 'pic':
            # taught as vocabulary later: that lesson becomes the main one
            o['also'].append(o['l']); o['l'] = w['l']; o['c'] = w['c']; o['pos'] = w['pos'] or o['pos']
        elif w['l'] != o['l'] and w['l'] not in o['also']:
            o['also'].append(w['l'])
        if w['h'] == '张': o['e'] = 'Zhang (surname); measure word for flat things (L7)'
        continue
    w['also'] = []; seen[w['h']] = w; OUT.append(w)
WORDS = OUT

# Lesson that a word is taught in (for writing/quizzes): core lessons take priority over picture sections
for w in WORDS:
    pass

if __name__ == '__main__':
    from collections import Counter
    print(len(WORDS), Counter((w['l'], w['c']) for w in WORDS))
