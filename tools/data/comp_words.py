# HSK Standard Course 1 (lessons 1–15) and 2 (stored as lessons 16–30). (hanzi | pinyin | English)
W = []
def add(l, s, c='core'):
    for line in s.strip().split('\n'):
        h, p, e = [x.strip() for x in line.split('|')]
        W.append((h, p, e, l, c))
TITLES = {
 1: ['你好', 'Nǐ hǎo', 'HSK 1 · L1 · Hello'], 2: ['谢谢你', 'Xièxie nǐ', 'HSK 1 · L2 · Thank you'],
 3: ['你叫什么名字', 'Nǐ jiào shénme míngzi', 'HSK 1 · L3 · What\'s your name?'], 4: ['她是我的汉语老师', 'Tā shì wǒ de Hànyǔ lǎoshī', 'HSK 1 · L4 · She is my Chinese teacher'],
 5: ['她女儿今年二十岁', 'Tā nǚ\'ér jīnnián èrshí suì', 'HSK 1 · L5 · Her daughter is 20 this year'], 6: ['我会说汉语', 'Wǒ huì shuō Hànyǔ', 'HSK 1 · L6 · I can speak Chinese'],
 7: ['今天几号', 'Jīntiān jǐ hào', 'HSK 1 · L7 · What\'s the date today?'], 8: ['我想喝茶', 'Wǒ xiǎng hē chá', 'HSK 1 · L8 · I\'d like some tea'],
 9: ['你儿子在哪儿工作', 'Nǐ érzi zài nǎr gōngzuò', 'HSK 1 · L9 · Where does your son work?'], 10: ['我能坐这儿吗', 'Wǒ néng zuò zhèr ma', 'HSK 1 · L10 · Can I sit here?'],
 11: ['现在几点', 'Xiànzài jǐ diǎn', 'HSK 1 · L11 · What time is it now?'], 12: ['明天天气怎么样', 'Míngtiān tiānqì zěnmeyàng', 'HSK 1 · L12 · What will the weather be like tomorrow?'],
 13: ['他在学做中国菜呢', 'Tā zài xué zuò Zhōngguó cài ne', 'HSK 1 · L13 · He is learning to cook Chinese food'], 14: ['她买了不少衣服', 'Tā mǎile bù shǎo yīfu', 'HSK 1 · L14 · She bought quite a few clothes'],
 15: ['我是坐飞机来的', 'Wǒ shì zuò fēijī lái de', 'HSK 1 · L15 · I came by plane'],
 16: ['九月去北京旅游最好', 'Jiǔ yuè qù Běijīng lǚyóu zuì hǎo', 'HSK 2 · L1 · September is the best time to visit Beijing'], 17: ['我每天六点起床', 'Wǒ měitiān liù diǎn qǐchuáng', 'HSK 2 · L2 · I get up at six every day'],
 18: ['左边那个红色的是我的', 'Zuǒbian nàge hóngsè de shì wǒ de', 'HSK 2 · L3 · The red one on the left is mine'], 19: ['这个工作是他帮我介绍的', 'Zhège gōngzuò shì tā bāng wǒ jièshào de', 'HSK 2 · L4 · He helped me get this job'],
 20: ['就买这件吧', 'Jiù mǎi zhè jiàn ba', 'HSK 2 · L5 · Just buy this one'], 21: ['你怎么不吃了', 'Nǐ zěnme bù chī le', 'HSK 2 · L6 · Why did you stop eating?'],
 22: ['你家离公司远吗', 'Nǐ jiā lí gōngsī yuǎn ma', 'HSK 2 · L7 · Is your home far from the company?'], 23: ['让我想想再告诉你', 'Ràng wǒ xiǎngxiang zài gàosu nǐ', 'HSK 2 · L8 · Let me think and tell you later'],
 24: ['题太多，我没做完', 'Tí tài duō, wǒ méi zuòwán', 'HSK 2 · L9 · Too many questions, I didn\'t finish'], 25: ['别找了，手机在桌子上呢', 'Bié zhǎo le, shǒujī zài zhuōzi shang ne', 'HSK 2 · L10 · Stop looking, the phone is on the table'],
 26: ['他比我大三岁', 'Tā bǐ wǒ dà sān suì', 'HSK 2 · L11 · He is three years older than me'], 27: ['你穿得太少了', 'Nǐ chuān de tài shǎo le', 'HSK 2 · L12 · You\'re wearing too little'],
 28: ['门开着呢', 'Mén kāizhe ne', 'HSK 2 · L13 · The door is open'], 29: ['你看过那个电影吗', 'Nǐ kànguo nàge diànyǐng ma', 'HSK 2 · L14 · Have you seen that film?'],
 30: ['新年就要到了', 'Xīnnián jiù yào dào le', 'HSK 2 · L15 · New Year is coming'],
}
add(1, '''你|nǐ|you
好|hǎo|good, fine
您|nín|you (polite)
你们|nǐmen|you (plural)
对不起|duìbuqǐ|sorry
没关系|méi guānxi|it doesn't matter''')
add(2, '''谢谢|xièxie|thank you
不|bù|no, not
不客气|bú kèqi|you're welcome
再见|zàijiàn|goodbye''')
add(3, '''叫|jiào|to be called
什么|shénme|what
名字|míngzi|name
我|wǒ|I, me
是|shì|to be
老师|lǎoshī|teacher
吗|ma|(question particle)
学生|xuésheng|student
人|rén|person
中国|Zhōngguó|China
美国|Měiguó|USA''')
add(4, '''她|tā|she, her
谁|shéi|who
的|de|(possessive particle)
汉语|Hànyǔ|Chinese language
哪|nǎ|which
国|guó|country
呢|ne|(question particle: and …?)
他|tā|he, him
同学|tóngxué|classmate
朋友|péngyou|friend''')
add(5, '''家|jiā|home, family
有|yǒu|to have; there is
口|kǒu|(measure word for family members)
女儿|nǚ'ér|daughter
几|jǐ|how many
岁|suì|years old
了|le|(particle: change / completion)
今年|jīnnián|this year
多|duō|how (old/tall…); many
大|dà|big; old (age)''')
add(6, '''会|huì|can, know how to
说|shuō|to speak, to say
妈妈|māma|mom
菜|cài|dish, food
很|hěn|very
好吃|hǎochī|delicious
做|zuò|to do, to make
写|xiě|to write
汉字|Hànzì|Chinese character
字|zì|character
怎么|zěnme|how
读|dú|to read''')
add(7, '''请|qǐng|please
问|wèn|to ask
今天|jīntiān|today
号|hào|date (day of month)
月|yuè|month
星期|xīngqī|week
昨天|zuótiān|yesterday
明天|míngtiān|tomorrow
去|qù|to go
学校|xuéxiào|school
看|kàn|to look, to read
书|shū|book''')
add(8, '''想|xiǎng|to want, would like
喝|hē|to drink
茶|chá|tea
吃|chī|to eat
米饭|mǐfàn|cooked rice
下午|xiàwǔ|afternoon
商店|shāngdiàn|shop
买|mǎi|to buy
个|gè|(general measure word)
杯子|bēizi|cup
这|zhè|this
多少|duōshao|how many, how much
钱|qián|money
块|kuài|yuan (spoken)
那|nà|that''')
add(9, '''小|xiǎo|small, little
猫|māo|cat
在|zài|to be at; in, at
那儿|nàr|there
狗|gǒu|dog
椅子|yǐzi|chair
下面|xiàmiàn|under, below
哪儿|nǎr|where
工作|gōngzuò|to work; job
儿子|érzi|son
医院|yīyuàn|hospital
医生|yīshēng|doctor
爸爸|bàba|dad''')
add(10, '''桌子|zhuōzi|table, desk
上|shàng|on, above
电脑|diànnǎo|computer
和|hé|and
本|běn|(measure word for books)
里|lǐ|inside
前面|qiánmiàn|front
后面|hòumiàn|back, behind
这儿|zhèr|here
没有|méiyǒu|not have; there isn't
能|néng|can, may
坐|zuò|to sit; to take (a vehicle)''')
add(11, '''现在|xiànzài|now
点|diǎn|o'clock
分|fēn|minute
中午|zhōngwǔ|noon
吃饭|chī fàn|to have a meal
时候|shíhou|time, moment
回|huí|to go back
我们|wǒmen|we, us
电影|diànyǐng|film, movie
住|zhù|to live, to stay
前|qián|before
北京|Běijīng|Beijing''')
add(12, '''天气|tiānqì|weather
怎么样|zěnmeyàng|how is it?
太|tài|too, extremely
热|rè|hot
冷|lěng|cold
下雨|xià yǔ|to rain
小姐|xiǎojiě|Miss, young lady
来|lái|to come
身体|shēntǐ|body, health
爱|ài|to love
些|xiē|some
水果|shuǐguǒ|fruit
水|shuǐ|water''')
add(13, '''喂|wéi|hello (on the phone)
也|yě|also, too
学习|xuéxí|to study
上午|shàngwǔ|morning
睡觉|shuìjiào|to sleep
电视|diànshì|television
喜欢|xǐhuan|to like
给|gěi|to give; to, for
打电话|dǎ diànhuà|to make a phone call
吧|ba|(suggestion particle)''')
add(14, '''东西|dōngxi|thing, stuff
一点儿|yìdiǎnr|a little
苹果|píngguǒ|apple
看见|kànjiàn|to see
先生|xiānsheng|Mr., sir
开|kāi|to drive; to open
车|chē|car, vehicle
回来|huílai|to come back
分钟|fēnzhōng|minute
后|hòu|after, later
衣服|yīfu|clothes
漂亮|piàoliang|beautiful, pretty
啊|a|(exclamation particle)
少|shǎo|few, little
不少|bù shǎo|quite a lot
这些|zhèxiē|these
都|dōu|all, both''')
add(15, '''认识|rènshi|to know (a person)
年|nián|year
大学|dàxué|university
饭店|fàndiàn|restaurant; hotel
出租车|chūzūchē|taxi
一起|yìqǐ|together
高兴|gāoxìng|happy, glad
听|tīng|to listen
飞机|fēijī|airplane''')
# ---------------- HSK 2 ----------------
add(16, '''旅游|lǚyóu|to travel
觉得|juéde|to think, to feel
最|zuì|most
为什么|wèi shénme|why
运动|yùndòng|sport, exercise
踢足球|tī zúqiú|to play football
要|yào|to want; will
新|xīn|new
它|tā|it
眼睛|yǎnjing|eye''')
add(17, '''生病|shēngbìng|to be ill
每|měi|every
早上|zǎoshang|early morning
跑步|pǎobù|to run, to jog
起床|qǐchuáng|to get up
药|yào|medicine
出院|chūyuàn|to leave hospital
高|gāo|tall, high
米|mǐ|metre
知道|zhīdào|to know
休息|xiūxi|to rest
忙|máng|busy
时间|shíjiān|time''')
add(18, '''手表|shǒubiǎo|wristwatch
千|qiān|thousand
报纸|bàozhǐ|newspaper
送|sòng|to deliver; to give (as a gift)
一下|yíxià|(do) a bit, once
牛奶|niúnǎi|milk
房间|fángjiān|room
丈夫|zhàngfu|husband
旁边|pángbiān|beside
真|zhēn|really
颜色|yánsè|colour
左边|zuǒbian|left side
红色|hóngsè|red''')
add(19, '''生日|shēngrì|birthday
快乐|kuàilè|happy
接|jiē|to answer (a call); to pick up
晚上|wǎnshang|evening
非常|fēicháng|very, extremely
开始|kāishǐ|to begin
已经|yǐjīng|already
长|cháng|long
两|liǎng|two
帮|bāng|to help
介绍|jièshào|to introduce''')
add(20, '''外面|wàimiàn|outside
准备|zhǔnbèi|to prepare; to plan
就|jiù|just, simply
鱼|yú|fish
件|jiàn|(measure word for clothes, matters)
还|hái|still; also; fairly
可以|kěyǐ|can; not bad
不错|búcuò|not bad, pretty good
考试|kǎoshì|exam
意思|yìsi|meaning
咖啡|kāfēi|coffee
对|duì|right, correct; to, towards
以后|yǐhòu|after, later''')
add(21, '''门|mén|door
外|wài|outside
自行车|zìxíngchē|bicycle
羊肉|yángròu|mutton, lamb
面条|miàntiáo|noodles
打篮球|dǎ lánqiú|to play basketball
因为|yīnwèi|because
所以|suǒyǐ|so, therefore
游泳|yóuyǒng|to swim
经常|jīngcháng|often
公斤|gōngjīn|kilogram
姐姐|jiějie|older sister''')
add(22, '''教室|jiàoshì|classroom
机场|jīchǎng|airport
路|lù|road
离|lí|away from
公司|gōngsī|company
远|yuǎn|far
公共汽车|gōnggòng qìchē|bus
小时|xiǎoshí|hour
慢|màn|slow
快|kuài|fast; soon
过|guò|to spend, to celebrate
走|zǒu|to walk; to leave
到|dào|to arrive''')
add(23, '''再|zài|again; then
让|ràng|to let, to ask
告诉|gàosu|to tell
等|děng|to wait
找|zhǎo|to look for
事情|shìqing|thing, matter
服务员|fúwùyuán|waiter
白|bái|white
黑|hēi|black
贵|guì|expensive''')
add(24, '''错|cuò|wrong
从|cóng|from
跳舞|tiàowǔ|to dance
第一|dì-yī|first
希望|xīwàng|to hope
问题|wèntí|question, problem
欢迎|huānyíng|to welcome
上班|shàngbān|to go to work
懂|dǒng|to understand
完|wán|to finish
题|tí|question (on a test)''')
add(25, '''课|kè|class, lesson
帮助|bāngzhù|to help
别|bié|don't
哥哥|gēge|older brother
鸡蛋|jīdàn|egg
西瓜|xīguā|watermelon
正在|zhèngzài|in the middle of (doing)
手机|shǒujī|mobile phone
洗|xǐ|to wash''')
add(26, '''唱歌|chàng gē|to sing
男|nán|male
女|nǚ|female
孩子|háizi|child
右边|yòubian|right side
比|bǐ|than (comparison)
便宜|piányi|cheap
说话|shuōhuà|to speak, to talk
可能|kěnéng|maybe, possibly
去年|qùnián|last year
姓|xìng|surname; to be surnamed''')
add(27, '''得|de|(complement particle)
妻子|qīzi|wife
雪|xuě|snow
零|líng|zero
度|dù|degree
穿|chuān|to wear
进|jìn|to enter
弟弟|dìdi|younger brother
近|jìn|near''')
add(28, '''着|zhe|(particle: ongoing state)
手|shǒu|hand
拿|ná|to take, to hold
铅笔|qiānbǐ|pencil
班|bān|class
笑|xiào|to laugh, to smile
往|wǎng|towards
路口|lùkǒu|crossing
一直|yìzhí|straight; all along''')
add(29, '''过|guo|(particle: experience)
有意思|yǒu yìsi|interesting
但是|dànshì|but
虽然|suīrán|although
次|cì|time(s)
玩儿|wánr|to play, to have fun
晴|qíng|sunny
阴|yīn|cloudy
百|bǎi|hundred''')
add(30, '''新年|xīnnián|New Year
票|piào|ticket
火车站|huǒchēzhàn|railway station
大家|dàjiā|everybody
更|gèng|even more
妹妹|mèimei|younger sister''')
