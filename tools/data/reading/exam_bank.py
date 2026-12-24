"""Reading mock exam bank in the real exam format (given to the class on 24 Dec 2026). Writes BANK in src/data/data_R.json.
usage: python3 tools/data/reading/exam_bank.py      (then python3 build/build.py)
7 parts: 1 word-picture true/false · 2 write the pinyin · 3 order the words · 4 sentence-picture · 5 question-response · 6 word bank · 7 reading.
All sentences are our own (no textbook text). Vocabulary: words of the class subjects only (checked below).
"""
import json, os, re, sys
from pypinyin import lazy_pinyin, Style
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SRC = os.path.join(ROOT, 'src', 'data')
PARTS = [
 {'n': '看图判断', 'e': 'Decide whether the words match the pictures', 'k': 5},
 {'n': '写拼音', 'e': 'Write the pinyin for the underlined characters', 'k': 5},
 {'n': '连词成句', 'e': 'Put the words into a sentence', 'k': 5},
 {'n': '看句子选图片', 'e': 'Choose the picture for each sentence', 'k': 5},
 {'n': '问答配对', 'e': 'Choose the question or response for each sentence', 'k': 5},
 {'n': '选词填空', 'e': 'Fill in the blanks with the right words', 'k': 5},
 {'n': '阅读理解', 'e': 'Reading comprehension', 'k': 5}]
for _p, _y in zip(PARTS, ('kàn tú pànduàn', 'xiě pīnyīn', 'lián cí chéng jù', 'kàn jùzi xuǎn túpiàn', 'wèndá pèiduì', 'xuǎn cí tiánkòng', 'yuèdú lǐjiě')): _p['py'] = _y
INTRO = ('This mock follows the 7 parts of your real Reading exam. The teacher did not say how many questions each part has, so we use 5 per part. '
         'Practice shows pinyin and English to help you. The full mock starts without them, like the real exam. Use the two buttons on each question to turn them on or off.')

# --- 1. word | picture | group (a wrong picture always comes from another group)
P1 = '''西瓜|watermelon|food
香蕉|banana|food
苹果|red-apple|food
面包|bread|food
米饭|cooked-rice|food
面条儿|steaming-bowl|food
牛奶|glass-of-milk|food
咖啡|hot-beverage|food
鸡蛋|egg|food
鱼|fish|animal
猫|cat-face|animal
狗|dog-face|animal
马|horse|animal
老虎|tiger-face|animal
牛|cow-face|animal
飞机|airplane|transport
火车|locomotive|transport
自行车|bicycle|transport
公共汽车|bus|transport
出租车|taxi|transport
太阳|sun|sky
月亮|crescent-moon|sky
下雨|umbrella-with-rain-drops|sky
雪|snowflake|sky
星星|star|sky
足球|soccer-ball|sport
篮球|basketball|sport
羽毛球|badminton|sport
游泳|person-swimming|sport
跑步|person-running|sport
衣服|t-shirt|wear
运动鞋|running-shoe|wear
手表|watch|wear
裤子|jeans|wear
电脑|laptop|thing
电视|television|thing
电话|telephone|thing
床|bed|thing
椅子|chair|thing
医生|health-worker|person
学生|student|person
妈妈|woman|person
睡觉|sleeping-face|action
唱歌|microphone|action
生日|birthday-cake|day
结婚|wedding|day
松鼠|chipmunk|animal
鸟|bird|animal
大象|elephant|animal
羊|ewe|animal
雨伞|umbrella|sky
冰|ice|sky
火|fire|sky
山|mountain|sky
芒果|mango|food
南瓜|jack-o-lantern|food
牛肉|cut-of-meat|food
孩子|child|person
家人|tw:family-man-woman-girl-boy|person
爷爷|old-man|person
奶奶|old-woman|person
老师|teacher|person
王子|prince|person
开心|smiling-face-with-smiling-eyes|action
钓鱼|fishing-pole|sport
开车|automobile|transport
手|raised-hand|body
门|door|thing
刀|kitchen-knife|thing'''

# --- 2. sentence with [underlined] word | pinyin | English
P2 = '''我[妹妹]今年八岁。|mèi mei|My younger sister is eight this year.
今天是我的[生日]。|shēng rì|Today is my birthday.
他是我的好[朋友]。|péng you|He is my good friend.
你叫什么[名字]？|míng zi|What is your name?
我妈妈是[医生]。|yī shēng|My mother is a doctor.
我在大学[学习]汉语。|xué xí|I study Chinese at university.
他会说[汉语]。|Hàn yǔ|He can speak Chinese.
我[喜欢]吃西瓜。|xǐ huan|I like eating watermelon.
我买了一个[西瓜]。|xī guā|I bought a watermelon.
你想吃什么[水果]？|shuǐ guǒ|What fruit do you want to eat?
外面[下雨]了。|xià yǔ|It is raining outside.
今天的[月亮]真漂亮。|yuè liang|The moon is really beautiful today.
他坐[火车]去北京。|huǒ chē|He goes to Beijing by train.
我们坐[飞机]去旅游。|fēi jī|We are travelling by plane.
爸爸在[公司]工作。|gōng sī|Dad works at a company.
你们什么时候[结婚]？|jié hūn|When are you getting married?
弟弟很喜欢[篮球]。|lán qiú|My younger brother likes basketball a lot.
她的[眼睛]很大。|yǎn jing|Her eyes are big.
我十一点[睡觉]。|shuì jiào|I go to sleep at eleven.
[桌子]上有一本书。|zhuō zi|There is a book on the table.
请给我一个[杯子]。|bēi zi|Please give me a cup.
我们在[教室]上课。|jiào shì|We have class in the classroom.
李老师[教]我们汉语。|jiāo|Teacher Li teaches us Chinese.
这件[衣服]很漂亮。|yī fu|This piece of clothing is beautiful.
这双鞋很[便宜]。|pián yi|This pair of shoes is cheap.
坐火车很[方便]。|fāng biàn|Taking the train is convenient.
祝你生日[快乐]！|kuài lè|Happy birthday to you!
我喜欢听[音乐]。|yīn yuè|I like listening to music.
明天我们有[考试]。|kǎo shì|We have an exam tomorrow.
我们去[食堂]吃饭吧。|shí táng|Let's go and eat in the canteen.
我的[手表]是新的。|shǒu biǎo|My watch is new.
请给我看一下[菜单]。|cài dān|Please let me have a look at the menu.
你喜欢什么[颜色]？|yán sè|What colour do you like?
他去[商店]买东西。|shāng diàn|He goes to the shop to buy things.
我[觉得]汉语很有意思。|jué de|I think Chinese is interesting.
对不起，我没有[时间]。|shí jiān|Sorry, I don't have time.
星期天我常常[休息]。|xiū xi|I often rest on Sundays.
[昨天]下雪了。|zuó tiān|It snowed yesterday.
我爱喝[牛奶]。|niú nǎi|I love drinking milk.
他在[银行]工作。|yín háng|He works at a bank.
认识你很[高兴]。|gāo xìng|Nice to meet you.
你的[电话]是多少？|diàn huà|What is your phone number?
弟弟[长大]了。|zhǎng dà|My younger brother has grown up.
这条裤子太[长]了。|cháng|These trousers are too long.
我的[同学]是美国人。|tóng xué|My classmate is American.
[服务员]，我要一杯咖啡。|fú wù yuán|Waiter, I'd like a cup of coffee.
我的[家人]都很好。|jiā rén|My family are all well.
今天[天气]很好。|tiān qì|The weather is nice today.
我[每天]七点起床。|měi tiān|I get up at seven every day.
我们[上午]有汉语课。|shàng wǔ|We have a Chinese class in the morning.
[下午]我去图书馆。|xià wǔ|In the afternoon I go to the library.
爸爸九点[上班]。|shàng bān|Dad starts work at nine.
妈妈六点[下班]。|xià bān|Mum finishes work at six.
晚上我在房间[上网]。|shàng wǎng|In the evening I go online in my room.
[中午]我们去食堂吃饭。|zhōng wǔ|At noon we eat in the canteen.
我在[中国]学习汉语。|Zhōng guó|I study Chinese in China.
[周末]我和朋友去看电影。|zhōu mò|At the weekend I go to see a film with a friend.
外面下雨，你有[雨伞]吗？|yǔ sǎn|It's raining outside. Do you have an umbrella?
王老师有两个[孩子]。|hái zi|Teacher Wang has two children.
他[儿子]今年五岁。|ér zi|His son is five this year.
她[女儿]很漂亮。|nǚ ér|Her daughter is very pretty.
我坐[公共汽车]去学校。|gōng gòng qì chē|I take the bus to school.
弟弟骑[自行车]去上课。|zì xíng chē|My younger brother cycles to class.
这个[苹果]很甜。|píng guǒ|This apple is sweet.
今天我很[开心]。|kāi xīn|I'm very happy today.
中午我想吃[牛肉]。|niú ròu|I want to eat beef at noon.
[星期日]你做什么？|xīng qī rì|What are you doing on Sunday?
医生让我多喝[热水]。|rè shuǐ|The doctor told me to drink more hot water.
爷爷在河边[钓鱼]。|diào yú|Grandpa is fishing by the river.
我没看见[老虎]。|lǎo hǔ|I didn't see a tiger.
我[看见]李老师了。|kàn jiàn|I saw Teacher Li.
[期末]我们有考试。|qī mò|We have exams at the end of term.'''

# --- 3. words in the right order + end mark | English | other accepted orders (;)
P3 = '''我/有/两个/妹妹。|I have two younger sisters.|
我妈妈/是/医生/。|My mother is a doctor.|SKIP
他/喜欢/喝/咖啡。|He likes drinking coffee.|
今天/我们/不/上课。|We don't have class today.|我们/今天/不/上课
他/在/商店/买/水果。|He is buying fruit in the shop.|
你/叫/什么/名字？|What is your name?|
我/和/朋友/去/看/电影。|My friend and I are going to see a film.|朋友/和/我/去/看/电影
明天/是/我的/生日。|Tomorrow is my birthday.|我的/生日/是/明天
她/会/说/汉语。|She can speak Chinese.|
我/每天/六点/起床。|I get up at six every day.|每天/我/六点/起床;每天/六点/我/起床
杯子/在/桌子/上。|The cup is on the table.|
这/件/衣服/很/漂亮。|This piece of clothing is beautiful.|
你/想/吃/什么？|What do you want to eat?|
他/昨天/没/去/学校。|He didn't go to school yesterday.|昨天/他/没/去/学校
我的/同学/都/喜欢/音乐。|My classmates all like music.|
今天/外面/下雪/了。|It is snowing outside today.|外面/今天/下雪/了
请/给/我/一杯/水。|Please give me a cup of water.|
他/坐/飞机/去/北京。|He goes to Beijing by plane.|他/去/北京/坐/飞机
你/现在/在/哪儿？|Where are you now?|现在/你/在/哪儿
这个/西瓜/多少/钱？|How much is this watermelon?|多少/钱/这个/西瓜
姐姐/在/教室/学习/汉语。|My older sister is studying Chinese in the classroom.|
我们/一起/去/吃饭/吧。|Let's go and eat together.|
他/觉得/汉语/很/有意思。|He thinks Chinese is interesting.|
晚上/我/常常/听/音乐。|In the evening I often listen to music.|我/晚上/常常/听/音乐;我/常常/晚上/听/音乐
你/是/哪国/人？|What country are you from?|
那/本/书/是/谁的？|Whose book is that?|谁的/书/是/那/本;那/本/是/谁的/书
医院/在/学校/旁边。|The hospital is next to the school.|学校/在/医院/旁边
我/不/想/睡懒觉。|I don't want to sleep in.|
他们/正在/打/篮球。|They are playing basketball.|
你/为什么/不/高兴？|Why are you unhappy?|为什么/你/不/高兴
火车站/离/我家/很/远。|The train station is far from my home.|我家/离/火车站/很/远
我/今年/十九/岁。|I am nineteen this year.|今年/我/十九/岁
我的/家人/都/在/美国。|My family are all in the USA.|
爸爸/每天/九点/上班。|Dad starts work at nine every day.|每天/爸爸/九点/上班
北京/今天的/天气/很/好。|The weather in Beijing is nice today.|
你家/有/几只/猫？|How many cats do you have at home?|
树上/有/三只/松鼠。|There are three squirrels in the tree.|
弟弟/骑/自行车/去/学校。|My younger brother cycles to school.|
王老师/有/两个/孩子。|Teacher Wang has two children.|
周末/我/和/朋友/去/钓鱼。|At the weekend I go fishing with a friend.|我/周末/和/朋友/去/钓鱼;周末/朋友/和/我/去/钓鱼;我/和/朋友/周末/去/钓鱼;朋友/和/我/周末/去/钓鱼;朋友/周末/和/我/去/钓鱼
我们/中午/在/食堂/吃饭。|We eat in the canteen at noon.|中午/我们/在/食堂/吃饭
妈妈/最/喜欢的/水果/是/西瓜。|Mum's favourite fruit is watermelon.|西瓜/是/妈妈/最/喜欢的/水果
这/是/谁的/雨伞？|Whose umbrella is this?|
他/每天/都/很/开心。|He is happy every day.|每天/他/都/很/开心
爷爷/今天/不/在家。|Grandpa is not at home today.|今天/爷爷/不/在家
你/今天/几点/下班？|What time do you finish work today?|今天/你/几点/下班'''

# --- 4. picture | sentence | English | tags (sentences shown together never share a tag)
P4 = '''cat-face|小猫在椅子下面。|The kitten is under the chair.|animal room
dog-face|我家有一条小狗。|We have a little dog at home.|animal
horse|他会骑马。|He can ride a horse.|animal transport
fish|妈妈买了两条鱼。|Mum bought two fish.|animal shop food
sun|今天是晴天，天气很好。|It is sunny today; the weather is nice.|weather sky
umbrella-with-rain-drops|外面下雨了。|It is raining outside.|weather sky
snowflake|昨天下雪了，很冷。|It snowed yesterday; it was cold.|weather sky
hot-beverage|我每天早上喝一杯咖啡。|I drink a cup of coffee every morning.|drink food
glass-of-milk|弟弟每天喝牛奶。|My younger brother drinks milk every day.|drink food
watermelon|这个西瓜很甜。|This watermelon is sweet.|food fruit
banana|我买了一斤香蕉。|I bought half a kilo of bananas.|food fruit shop
bread|早饭我吃面包。|I eat bread for breakfast.|food
steaming-bowl|他喜欢吃面条儿。|He likes eating noodles.|food
cooked-rice|中午我们吃米饭。|We eat rice at noon.|food
airplane|他坐飞机去北京。|He goes to Beijing by plane.|transport
locomotive|我们坐火车去旅游。|We are travelling by train.|transport
bicycle|我骑自行车去学校。|I cycle to school.|transport study
bus|她坐公共汽车去上班。|She takes the bus to work.|transport
soccer-ball|星期六我们去踢足球。|On Saturday we go to play football.|sport
basketball|他们正在打篮球。|They are playing basketball.|sport
person-swimming|我朋友很喜欢游泳。|My friend likes swimming a lot.|sport
person-running|爸爸每天早上跑步。|Dad runs every morning.|sport
sleeping-face|星期天他常常睡懒觉。|He often sleeps in on Sundays.|sleep room
clock:6:30|现在六点半。|It is half past six.|time
clock:8:0|八点了，上课了。|It's eight o'clock; class has started.|time study
musical-notes|姐姐在听音乐。|My older sister is listening to music.|music
microphone|他很喜欢唱歌。|He likes singing a lot.|music
birthday-cake|祝你生日快乐！|Happy birthday to you!|day food
health-worker|我妈妈是医生。|My mother is a doctor.|person sick
books|这些书都是我的。|These books are all mine.|study
telephone|喂，您找谁？|Hello, who are you looking for? (on the phone)|device
laptop|这是我的新电脑。|This is my new computer.|device study
television|晚上我们在家看电视。|In the evening we watch TV at home.|device room
running-shoe|这双运动鞋很便宜。|This pair of sports shoes is cheap.|wear shop sport
t-shirt|这件衣服太小了。|This piece of clothing is too small.|wear
face-with-thermometer|他生病了，没去上课。|He is ill and didn't go to class.|sick person study
shopping-cart|妈妈去超市买东西。|Mum goes to the supermarket to buy things.|shop person
deciduous-tree|学校里有很多大树。|There are many big trees in the school.|nature study
crescent-moon|你看，今天的月亮真漂亮！|Look, the moon is so beautiful today!|sky nature
bed|房间里有一张床。|There is a bed in the room.|room sleep
wedding|他们明天结婚。|They are getting married tomorrow.|day person
watch|我的手表是去年买的。|I bought my watch last year.|wear time shop
chipmunk|树上有一只小松鼠。|There is a little squirrel in the tree.|animal nature
umbrella|这是我新买的雨伞。|This is the umbrella I just bought.|weather wear shop
elephant|这只大象真大！|This elephant is really big!|animal
cut-of-meat|妈妈买了两斤牛肉。|Mum bought a kilo of beef.|food shop
mango|我最喜欢的水果是芒果。|My favourite fruit is mango.|food fruit
jack-o-lantern|这个南瓜很大，也很好看。|This pumpkin is big, and it looks nice too.|food
tw:family-man-woman-girl-boy|这是我的家人。|This is my family.|person
fishing-pole|爷爷在河边钓鱼。|Grandpa is fishing by the river.|sport nature animal
automobile|爸爸开车去上班。|Dad drives to work.|transport
mountain|中国有很多山。|There are many mountains in China.|nature
smiling-face-with-smiling-eyes|今天他非常开心。|He is very happy today.|feeling person
red-apple|苹果五块钱一斤。|Apples are five yuan per half kilo.|food fruit shop
teacher|王老师在教室里上课。|Teacher Wang is teaching in the classroom.|person study'''

# --- 5. question/sentence | response | English of both | category (one per category in a set, so only one answer fits)
P5 = '''你叫什么名字？|我叫李月。|What is your name? — My name is Li Yue.|name
您贵姓？|我姓王。|May I have your surname? — My surname is Wang.|name
你是哪国人？|我是美国人。|What country are you from? — I am American.|nation
现在几点？|现在八点半。|What time is it now? — It is half past eight.|time
你每天几点起床？|我早上六点起床。|What time do you get up? — I get up at six in the morning.|time
今天几号？|今天十二月三十号。|What date is it today? — Today is 30 December.|date
今天星期几？|今天星期三。|What day is it today? — Today is Wednesday.|date
你什么时候来中国的？|去年九月来的。|When did you come to China? — Last September.|date
你今年多大？|我今年十九岁。|How old are you this year? — I am nineteen.|age
你女儿几岁了？|她五岁了。|How old is your daughter? — She is five.|age
苹果多少钱一斤？|五块钱一斤。|How much are the apples per half kilo? — Five yuan.|price
这件衣服多少钱？|一百二十块钱。|How much is this piece of clothing? — 120 yuan.|price
请问，医院在哪儿？|在学校旁边。|Excuse me, where is the hospital? — Next to the school.|place
你看见我的手机了吗？|看见了，在桌子上。|Have you seen my phone? — Yes, it's on the table.|place
你住在哪儿？|我住在学校里。|Where do you live? — I live on campus.|place
谢谢你！|不客气！|Thank you! — You're welcome!|polite
对不起！|没关系。|Sorry! — It's OK.|polite
祝你生日快乐！|谢谢你！|Happy birthday! — Thank you!|polite
你想吃什么？|我想吃面条儿。|What do you want to eat? — I want to eat noodles.|food
你想喝什么？|我想喝果汁。|What do you want to drink? — I want to drink juice.|food
你爸爸做什么工作？|他是医生。|What does your father do? — He is a doctor.|person
那个人是谁？|她是我的汉语老师。|Who is that person? — She is my Chinese teacher.|person
你家有几口人？|我家有四口人。|How many people are in your family? — Four.|family
你怎么去北京？|我坐火车去。|How are you going to Beijing? — By train.|travel
你家离学校远吗？|不远，走路十分钟。|Is your home far from school? — No, a ten-minute walk.|travel place
明天天气怎么样？|明天下雨，很冷。|How is the weather tomorrow? — Rain, and cold.|weather
你昨天为什么没来上课？|因为我生病了。|Why didn't you come to class yesterday? — Because I was ill.|reason
你的爱好是什么？|我喜欢打篮球。|What is your hobby? — I like playing basketball.|hobby
你在做什么呢？|我在看书呢。|What are you doing? — I'm reading.|doing
你会说汉语吗？|会，我会说一点儿汉语。|Can you speak Chinese? — Yes, a little.|ability
我们一起去看电影吧！|好啊，几点去？|Let's go and see a film! — OK, what time?|invite
你买了几本书？|我买了三本。|How many books did you buy? — I bought three.|count
你觉得汉语怎么样？|我觉得汉语很有意思。|What do you think of Chinese? — I think it's interesting.|opinion
你喜欢什么颜色？|我喜欢红色。|What colour do you like? — I like red.|colour
你家有几只猫？|我家有两只猫。|How many cats do you have? — Two.|count
昨天天气怎么样？|昨天很热。|How was the weather yesterday? — It was hot.|weather
你中午在哪儿吃饭？|我在学校食堂吃。|Where do you eat at noon? — In the school canteen.|place food
周末你想做什么？|我想在家休息。|What do you want to do at the weekend? — I want to rest at home.|doing place
你爸爸几点下班？|他晚上七点下班。|What time does your father finish work? — At seven in the evening.|time
你妈妈在家吗？|不在，她去超市了。|Is your mum at home? — No, she has gone to the supermarket.|place person
这是谁的雨伞？|是王老师的。|Whose umbrella is this? — Teacher Wang's.|person name
你今天为什么很开心？|因为今天是我的生日。|Why are you happy today? — Because it's my birthday.|reason date
你喝不喝冰水？|不喝，我喝热水。|Would you like ice water? — No, I drink hot water.|food
你怎么去上班？|我开车去。|How do you go to work? — I drive.|travel
你儿子喜欢什么水果？|他喜欢苹果和芒果。|What fruit does your son like? — Apples and mangoes.|food
你会开车吗？|不会，我坐公共汽车。|Can you drive? — No, I take the bus.|ability travel
汉语难不难？|不太难，很有意思。|Is Chinese difficult? — Not too difficult, it's interesting.|opinion'''

# --- 6. sets: word bank (last word = extra, not used) / 5 sentences with （word） | English
P6 = [
 ('本 喜欢 医生 冷 在 一起', ['我买了一（本）汉语书。|I bought a Chinese book.', '妹妹很（喜欢）听音乐。|My younger sister really likes listening to music.', '他生病了，要去看（医生）。|He is ill and needs to see a doctor.', '今天下雪了，外面很（冷）。|It snowed today; it is cold outside.', '老师（在）教室里。|The teacher is in the classroom.']),
 ('名字 几 漂亮 坐 因为 水果', ['你叫什么（名字）？|What is your name?', '现在（几）点了？|What time is it now?', '你的衣服真（漂亮）！|Your clothes are really beautiful!', '我们（坐）飞机去北京。|We go to Beijing by plane.', '他没来上课，（因为）他生病了。|He didn\'t come to class because he was ill.']),
 ('岁 说 贵 生日 和 手表', ['我弟弟今年十（岁）。|My younger brother is ten this year.', '你会（说）英语吗？|Can you speak English?', '这个电脑太（贵）了，我不买。|This computer is too expensive; I won\'t buy it.', '今天是我的（生日），我们吃蛋糕。|Today is my birthday; we are eating cake.', '我（和）朋友去看电影。|I go to see a film with my friend.']),
 ('件 怎么 旁边 睡觉 已经 公司', ['这（件）衣服多少钱？|How much is this piece of clothing?', '请问，去火车站（怎么）走？|Excuse me, how do I get to the train station?', '商店在学校（旁边）。|The shop is next to the school.', '晚上十一点了，我要（睡觉）了。|It\'s eleven at night; I\'m going to sleep.', '我们（已经）到北京了。|We have already arrived in Beijing.']),
 ('杯 太 洗 时间 但是 高兴', ['我想喝一（杯）牛奶。|I want to drink a cup of milk.', '这件衣服（太）大了。|This piece of clothing is too big.', '妈妈在（洗）衣服。|Mum is washing clothes.', '对不起，我今天没有（时间）。|Sorry, I don\'t have time today.', '这个菜很贵，（但是）不好吃。|This dish is expensive, but it doesn\'t taste good.']),
 ('下雨 离 给 条 最 医院', ['你看，外面（下雨）了！|Look, it\'s raining outside!', '我家（离）学校不远。|My home is not far from school.', '我（给）妈妈打电话。|I phone my mum.', '我买了一（条）鱼。|I bought a fish.', '水果里，我（最）喜欢吃西瓜。|Of all fruits, I like watermelon most.']),
 ('从 别 真 起床 颜色 多少', ['我（从）美国来。|I come from the USA.', '上课了，（别）说话！|Class has started; don\'t talk!', '这个西瓜（真）甜！|This watermelon is really sweet!', '我每天早上七点（起床）。|I get up at seven every morning.', '你喜欢什么（颜色）？|What colour do you like?']),
 ('觉得 快 长 让 有时候 苹果', ['我（觉得）汉语很有意思。|I think Chinese is interesting.', '坐飞机比坐火车（快）。|Flying is faster than taking the train.', '这条裤子太（长）了。|These trousers are too long.', '老师（让）我们写汉字。|The teacher asks us to write characters.', '星期天我（有时候）去游泳，有时候在家看书。|On Sundays I sometimes swim and sometimes read at home.']),
 # words of lessons 1-4 as taught in class
 ('天气 上网 家人 只 中午 期末', ['今天的（天气）真好，我们去散步吧。|The weather is really nice today, let\'s go for a walk.', '晚上我在房间（上网）。|In the evening I go online in my room.', '我常常给（家人）打电话。|I often phone my family.', '树上有三（只）鸟。|There are three birds in the tree.', '（中午）十二点，我们去食堂吃饭。|At twelve noon we go to eat in the canteen.']),
 ('雨伞 自行车 孩子 开心 牛奶 国王', ['下雨了！你没有（雨伞）吗？|It\'s raining! Don\'t you have an umbrella?', '天气好的时候，我骑（自行车）去学校。|When the weather is good I cycle to school.', '李老师的（孩子）今年五岁。|Teacher Li\'s child is five this year.', '今天是我的生日，我很（开心）。|Today is my birthday, I\'m very happy.', '妹妹早上喝一杯（牛奶）。|My younger sister drinks a glass of milk in the morning.']),
 ('上班 下课 明天 中国 几 水果', ['爸爸每天八点去公司（上班）。|Dad goes to work at the company at eight every day.', '老师说：“（下课）！同学们再见！”|The teacher says: "Class is over! Goodbye, everyone!"', '今天星期四，（明天）星期五。|Today is Thursday, tomorrow is Friday.', '我在（中国）学习汉语。|I study Chinese in China.', '你家有（几）口人？|How many people are in your family?']),
 ('公共汽车 昨天 周末 牛肉 没有 太阳', ['我坐（公共汽车）去上班。|I take the bus to work.', '（昨天）是星期一，今天是星期二。|Yesterday was Monday, today is Tuesday.', '星期六和星期天是（周末）。|Saturday and Sunday are the weekend.', '中午我想吃（牛肉）面条儿。|At noon I want to eat beef noodles.', '他（没有）女朋友。|He doesn\'t have a girlfriend.']),
]

# --- 7. text | English | questions: q | right / wrong / wrong | English of the question
P7 = [
 ('我叫大卫，是美国人。我今年二十岁，是大学生。我来中国学习汉语。我每天早上八点上课，下午去图书馆学习。我觉得汉语很有意思。',
  'I\'m David, an American. I\'m twenty and a university student. I came to China to study Chinese. I have class at eight every morning and go to the library to study in the afternoon. I think Chinese is interesting.',
  ['大卫是哪国人？|美国人/英国人/中国人|What country is David from?', '大卫下午去哪儿？|图书馆/商店/医院|Where does David go in the afternoon?', '大卫觉得汉语怎么样？|很有意思/没有意思/太贵了|What does David think of Chinese?']),
 ('今天是星期六，我和妈妈去超市买东西。我们买了苹果、牛奶和面包。苹果五块钱一斤，我们买了两斤。妈妈还买了一条鱼，她说晚上给我们做鱼吃。',
  'Today is Saturday; Mum and I went to the supermarket. We bought apples, milk and bread. Apples were five yuan per half kilo and we bought two. Mum also bought a fish; she said she will cook it for us tonight.',
  ['今天星期几？|星期六/星期天/星期五|What day is it today?', '他们买苹果，一共多少钱？|十块/五块/两块|How much were the apples in total?', '他们晚上吃什么？|鱼/鸡肉/面条儿|What will they eat tonight?']),
 ('我家有五口人：爸爸、妈妈、哥哥、妹妹和我。爸爸是医生，妈妈是老师。哥哥在北京工作。妹妹今年八岁，她很喜欢小猫。',
  'There are five people in my family: Dad, Mum, my older brother, my younger sister and me. Dad is a doctor and Mum is a teacher. My brother works in Beijing. My sister is eight and loves kittens.',
  ['他家有几口人？|五口/四口/六口|How many people are in the family?', '妈妈做什么工作？|老师/医生/服务员|What does Mum do?', '哥哥在哪儿工作？|北京/医院/学校|Where does the older brother work?']),
 ('昨天下雪了，天气很冷。尼克没穿棉衣，今天他生病了。医生让他多喝热水，多休息。他今天没去上课，在房间里睡觉。',
  'It snowed yesterday and was very cold. Nick didn\'t wear a padded coat, and today he is ill. The doctor told him to drink more hot water and rest. He didn\'t go to class today; he is sleeping in his room.',
  ['昨天天气怎么样？|下雪了，很冷/下雨了/很热|How was the weather yesterday?', '尼克为什么生病了？|因为他没穿棉衣/因为他没吃饭/因为他没喝水|Why is Nick ill?', '尼克今天在做什么？|在睡觉/在上课/在打篮球|What is Nick doing today?']),
 ('我的好朋友叫李月。她的眼睛很大，非常漂亮。她喜欢唱歌，也喜欢游泳。星期天我们常常一起去游泳，游泳以后一起吃饭。',
  'My good friend is called Li Yue. Her eyes are big and she is very beautiful. She likes singing and also swimming. On Sundays we often go swimming together and eat together afterwards.',
  ['李月的眼睛怎么样？|很大/很小/很长|What are Li Yue\'s eyes like?', '李月喜欢做什么？|唱歌和游泳/跑步和跳舞/看书和写字|What does Li Yue like doing?', '她们常常星期几去游泳？|星期天/星期一/星期五|On which day do they often go swimming?']),
 ('王老师教我们汉语。她说话不快，我们都能听懂。上课的时候，她常常让我们读书、写汉字。同学们都很喜欢她。',
  'Teacher Wang teaches us Chinese. She doesn\'t speak fast, so we can all understand. In class she often has us read and write characters. All the students like her.',
  ['王老师教什么？|汉语/英语/数学|What does Teacher Wang teach?', '王老师说话怎么样？|不快/很快/听不懂|How does Teacher Wang speak?']),
 ('明天是我朋友的生日。他喜欢蓝色，不喜欢红色。今天我去商店给他买了一件蓝色的衣服，一百二十块钱，不贵。',
  'Tomorrow is my friend\'s birthday. He likes blue and doesn\'t like red. Today I went to the shop and bought him a blue top. It was 120 yuan, not expensive.',
  ['明天是谁的生日？|朋友的/我的/妈妈的|Whose birthday is tomorrow?', '“我”买了什么？|蓝色的衣服/红色的衣服/蓝色的鞋|What did "I" buy?']),
 ('我家离学校不远，走路十分钟就到了。天气好的时候，我走路去学校。下雨的时候，我坐公共汽车去。',
  'My home is not far from school, only a ten-minute walk. When the weather is good I walk to school. When it rains I take the bus.',
  ['下雨的时候，他怎么去学校？|坐公共汽车/走路/骑自行车|How does he go to school when it rains?', '他家离学校远吗？|不远/很远/不知道|Is his home far from school?']),
 ('学校食堂早上有包子、鸡蛋和牛奶，中午和晚上有米饭、面条儿和很多菜。食堂的饭很好吃，也很便宜，同学们都喜欢在那儿吃饭。',
  'In the morning the school canteen has steamed buns, eggs and milk; at noon and in the evening it has rice, noodles and many dishes. The food is tasty and cheap, and the students all like eating there.',
  ['早上，食堂没有什么？|面条儿/包子/鸡蛋|What does the canteen NOT have in the morning?', '食堂的饭怎么样？|好吃，也便宜/不好吃/太贵了|How is the canteen food?']),
 ('我每天早上六点半起床，七点吃早饭，八点上课。中午十二点在食堂吃午饭。晚上我学习两个小时，十一点睡觉。',
  'I get up at 6:30 every morning, eat breakfast at seven and have class at eight. I eat lunch in the canteen at noon. In the evening I study for two hours and go to sleep at eleven.',
  ['他几点吃早饭？|七点/六点半/八点|What time does he eat breakfast?', '他晚上学习多长时间？|两个小时/一个小时/十一个小时|How long does he study in the evening?']),
 ('我家有六口人：爷爷、奶奶、爸爸、妈妈、弟弟和我。爸爸每天开车去上班，妈妈在家。弟弟喜欢猫，我家有两只猫。周末，爷爷和弟弟常常去河边钓鱼。',
  'There are six people in my family: Grandpa, Grandma, Dad, Mum, my younger brother and me. Dad drives to work every day and Mum is at home. My brother likes cats; we have two. At the weekend Grandpa and my brother often go fishing by the river.',
  ['他家有几只猫？|两只/六只/一只|How many cats does the family have?', '爸爸怎么去上班？|开车/坐公共汽车/骑自行车|How does Dad go to work?', '周末爷爷和弟弟常常做什么？|钓鱼/看电影/上网|What do Grandpa and the brother often do at the weekend?']),
 ('今天是星期日。上午外面下雨，我在家上网学习中文。中午我和家人一起吃饭。下午天气很好，我和女朋友去买水果。我们买了苹果、芒果和西瓜。今天我很开心。',
  'Today is Sunday. In the morning it rained outside and I studied Chinese online at home. At noon I ate with my family. In the afternoon the weather was nice and I went to buy fruit with my girlfriend. We bought apples, mangoes and a watermelon. I\'m very happy today.',
  ['上午天气怎么样？|下雨/下雪/天气很好|How was the weather in the morning?', '他上午做什么？|学习中文/看电影/买水果|What did he do in the morning?', '他们没买什么？|香蕉/芒果/西瓜|What did they NOT buy?']),
 ('昨天我和朋友一起上山。山上有很多树，树上有三只小松鼠，真漂亮！我们没看见老虎。朋友说：“老虎不在家！”',
  'Yesterday my friend and I went up the mountain. There are many trees there, and three little squirrels were in the trees. So pretty! We didn\'t see a tiger. My friend said: "The tiger is not at home!"',
  ['他们看见了什么？|松鼠/老虎/大象|What did they see?', '他们什么时候上山的？|昨天/今天上午/周末|When did they go up the mountain?']),
 ('期末到了，李月很忙。她每天上午上课，下午在图书馆学习，晚上也不上网。考试以后，她想和同学一起坐火车去北京旅游。',
  'It is the end of term and Li Yue is busy. Every day she has class in the morning and studies in the library in the afternoon; in the evening she doesn\'t go online either. After the exams she wants to travel to Beijing by train with a classmate.',
  ['下午李月在哪儿学习？|图书馆/教室/家里|Where does Li Yue study in the afternoon?', '考试以后，她想怎么去北京？|坐火车/坐飞机/开车|How does she want to go to Beijing after the exams?']),
]

# ---------- pinyin for the explanations: class word lists first (longest match), then pypinyin ----------
isH = lambda c: '一' <= c <= '鿿'
LEX = {}; ALLOWED = set()
for f in ('data_R', 'data_S', 'data_C', 'data'):
    d = json.load(open(f'{SRC}/{f}.json', encoding='utf-8'))
    for w in d['LIB']:
        if all(isH(c) for c in w['h']): LEX.setdefault(w['h'], w['p'])
        ALLOWED |= set(w['h'])
LEX.update({'喜欢': 'xǐhuan', '有意思': 'yǒu yìsi', '好吃': 'hǎochī', '长大': 'zhǎngdà', '太长': 'tài cháng', '很长': 'hěn cháng', '多长': 'duō cháng', '睡懒觉': 'shuì lǎnjiào', '东西': 'dōngxi',
 '的': 'de', '了': 'le', '得': 'de', '还': 'hái', '教': 'jiāo', '觉得': 'juéde', '都': 'dōu', '银行': 'yínháng', '一个': 'yí ge', '个': 'ge', '不': 'bù', '好': 'hǎo', '为什么': 'wèi shénme', '李': 'Lǐ', '王': 'Wáng',
 '李月': 'Lǐ Yuè', '几': 'jǐ', '那儿': 'nàr', '桌子上': 'zhuōzi shang', '学校里': 'xuéxiào li', '教室里': 'jiàoshì li', '房间里': 'fángjiān li', '水果里': 'shuǐguǒ li', '同学们': 'tóngxuémen', '一条': 'yì tiáo', '一本': 'yì běn',
 '一杯': 'yì bēi', '一斤': 'yì jīn', '一张': 'yì zhāng', '她们': 'tāmen', '他们': 'tāmen', '很好吃': 'hěn hǎochī', '美国人': 'Měiguórén', '英国人': 'Yīngguórén', '中国人': 'Zhōngguórén', '这个': 'zhège', '那个': 'nàge', '每天': 'měitiān', '吃饭': 'chīfàn', '唱歌': 'chànggē', '一件': 'yí jiàn', '一下': 'yíxià', '一百': 'yìbǎi', '不客气': 'bú kèqi', '不去': 'bú qù', '不快': 'bú kuài', '不贵': 'bú guì', '要': 'yào', '小狗': 'xiǎogǒu', '小猫': 'xiǎomāo',
 '晴天': 'qíngtiān', '大树': 'dà shù', '走路': 'zǒulù', '听懂': 'tīngdǒng', '大学生': 'dàxuéshēng', '十一点': 'shíyī diǎn', '十二点': 'shí\'èr diǎn', '十二月': 'shí\'èr yuè', '三十号': 'sānshí hào', '一百二十': 'yìbǎi èrshí', '二十': 'èrshí', '十九': 'shíjiǔ', '九月': 'jiǔ yuè', '一个小时': 'yí ge xiǎoshí', '两个小时': 'liǎng ge xiǎoshí', '十一个小时': 'shíyī ge xiǎoshí', '骑': 'qí', '没有意思': 'méiyǒu yìsi', '国': 'guó', '只': 'zhī', '几只': 'jǐ zhī', '一只': 'yì zhī', '两只': 'liǎng zhī', '三只': 'sān zhī', '六只': 'liù zhī', '不在': 'bú zài', '在家': 'zài jiā', '树上': 'shù shang', '山上': 'shān shang', '河边': 'hé biān', '王老师': 'Wáng lǎoshī', '李老师': 'Lǐ lǎoshī', '不太': 'bú tài', '难不难': 'nán bu nán', '喝不喝': 'hē bu hē', '不会': 'bú huì', '新买的': 'xīn mǎi de', '好看': 'hǎokàn', '时候': 'shíhou', '家里': 'jiāli', '汉语课': 'Hànyǔ kè', '上山': 'shàng shān', '钓鱼': 'diào yú', '看电影': 'kàn diànyǐng', '晚上': 'wǎnshang', '早上': 'zǎoshang', '谁的': 'shéi de', '钱': 'qián', '点': 'diǎn', '便宜': 'piányi'})
PUN = {'，': ', ', '。': '.', '？': '?', '！': '!', '：': ': ', '、': ', ', '“': '"', '”': '"', '（': '(', '）': ')'}
def py(s):
    out = []; i = 0
    while i < len(s):
        c = s[i]
        if not isH(c): out.append(PUN.get(c, c)); i += 1; continue
        for n in range(min(6, len(s) - i), 0, -1):
            if s[i:i + n] in LEX: out.append(' ' + LEX[s[i:i + n]]); i += n; break
        else: out.append(' ' + lazy_pinyin(c, style=Style.TONE)[0]); UNK.add(c); i += 1
    t = re.sub(r'\s+', ' ', ''.join(out)).strip(); t = re.sub(r'" ([^"]+)"', r'"\1"', t)
    t = re.sub(r'\bbù (?=[^aeiouāáǎēéěīíǐōóǒūúǔǖǘǚ ]*[iu]?[àèìòùǜ])', 'bú ', t)  # 不 before a 4th tone
    t = re.sub(r' ([,.?!:])', r'\1', t)
    return re.sub(r'(^|[.?!] )([^A-Z])', lambda m: m[1] + m[2].upper(), t)
UNK = set(); USED = set(); MC = []
def see(s): USED.update(c for c in s if isH(c))
PK = {'horse': 'horse'}
pic = lambda k: ['clock', *map(int, k.split(':')[1:])] if k.startswith('clock') else 'w:' + k
LIBW = set(w['h'] for w in json.load(open(f'{SRC}/data_R.json', encoding='utf-8'))['LIB'])
GL = {}  # answer option -> [pinyin, English] for the Pinyin / English help
def blank(a, b): return re.sub(r'\s+([,.?!:])', r'\1', re.sub(r'\s+', ' ', py(a + '＿' + b).replace('＿', ' ____ '))).strip().replace('yī ____', 'yì ____').replace('" ____', '"____')
OPT = '''美国人=American (person)|英国人=British (person)|中国人=Chinese (person)|很有意思=very interesting|没有意思=not interesting|太贵了=too expensive|十块=10 yuan|五块=5 yuan|两块=2 yuan|五口=five (people)|四口=four (people)|六口=six (people)|下雪了，很冷=it snowed, very cold|下雨了=it rained|很热=very hot|因为他没穿棉衣=because he didn't wear a padded coat|因为他没吃饭=because he didn't eat|因为他没喝水=because he didn't drink water|在睡觉=sleeping|在上课=having class|在打篮球=playing basketball|很大=very big|很小=very small|很长=very long|唱歌和游泳=singing and swimming|跑步和跳舞=running and dancing|看书和写字=reading and writing|不快=not fast|很快=very fast|听不懂=can't be understood|朋友的=a friend's|我的=mine|妈妈的=Mum's|蓝色的衣服=blue clothes|红色的衣服=red clothes|蓝色的鞋=blue shoes|坐公共汽车=by bus|走路=on foot|骑自行车=by bicycle|不远=not far|很远=very far|不知道=don't know|好吃，也便宜=tasty, and cheap too|不好吃=not tasty|七点=seven o'clock|六点半=half past six|八点=eight o'clock|两个小时=two hours|一个小时=one hour|十一个小时=eleven hours|两只=two (animals)|六只=six (animals)|一只=one (animal)|看电影=watching a film|下雪=to snow|天气很好=nice weather|学习中文=studying Chinese|买水果=buying fruit|今天上午=this morning|家里=at home|坐火车=by train|坐飞机=by plane|杯=cup, glass (measure word)|只=(measure word for animals)|本=(measure word for books)|条=(measure word for long things)|件=(measure word for clothes)'''
OPT = dict(x.split('=') for x in OPT.split('|'))
low = lambda z: z if re.match('Běijīng|Zhōngguó|Zhōngwén|Měiguó|Yīngguó|Yīngyǔ|Hànyǔ|Wáng|Lǐ ', z) else z[0].lower() + z[1:]
def gl(s):
    p = py(s); GL[s] = [low(p), OPT.get(s) or EN[s]]
def add(**k):
    if k.get('w') and k['w'] not in LIBW: k.pop('w')
    MC.append(k)

rows = [r.split('|') for r in P1.splitlines()]
EN = {}
for f in ('data_R', 'data_S', 'data_C', 'data'):
    for w in json.load(open(f'{SRC}/{f}.json', encoding='utf-8'))['LIB']: EN.setdefault(w['h'], w['e'])
for i, (h, k, g) in enumerate(rows):
    see(h); x = f"{h} {LEX.get(h) or py(h)} — {EN.get(h, '')}".rstrip(' —')
    add(p=1, t='tf', h=h, pic=pic(k), a=0, x=x, w=h)
    oth = [r for r in rows if r[2] != g]
    for j in (7, 19): add(p=1, t='tf', h=h, pic=pic(oth[(i * 5 + j) % len(oth)][1]), a=1, x=x, w=h)
for r in P2.splitlines():
    s, p, e = r.split('|'); m = re.match(r'(.*)\[(.+)\](.*)', s); see(s); sy = p.split()
    assert len(sy) == len(m[2]), r
    LEXP = LEX.get(m[2]); full = p.replace(' ', '')
    if LEXP and LEXP.replace(' ', '').replace("'", '') == full: full = LEXP
    if LEXP and LEXP.replace(' ', '').replace("'", '').lower() != full.lower(): print('CHECK pinyin', m[2], LEXP, full)
    q = m[1] + m[2] + m[3]; saved = LEX.get(m[2]); LEX[m[2]] = full; sent = py(q); hp = blank(m[1], m[3])
    if saved: LEX[m[2]] = saved
    else: LEX.pop(m[2])
    add(p=2, t='py', hp=hp, he=e, s=[m[1], m[2], m[3]], sy=sy, x=f'{sent} — {e}', w=m[2])
for r in P3.splitlines():
    s, e, alt = r.split('|')
    if alt == 'SKIP': continue
    end = s[-1]; tk = s[:-1].split('/'); see(s); assert end in '。？！' and len(tk) >= 4, r
    al = [a for a in alt.split(';') if a]
    for a in al: assert sorted(a.split('/')) == sorted(tk), r
    for x in tk: GL.setdefault(x, [low(py(x)), EN.get(x, '')])
    add(p=3, t='or', he=e, tk=tk, end=end, alt=[a.replace('/', '') for a in al], x=f"{py(''.join(tk) + end)} — {e}")
for r in P4.splitlines():
    k, s, e, g = r.split('|'); see(s); add(p=4, t='pm', hp=py(s), he=e, pic=pic(k), h=s, g=g.split(), x=f'{py(s)} — {e}')
for r in P5.splitlines():
    q, a, e, g = r.split('|'); see(q + a); e1, e2 = e.split(' — '); GL[q] = [py(q), e1]; GL[a] = [py(a), e2]; add(p=5, t='qa', h=q, r=a, g=g.split(), x=f'{py(q)} — {py(a)}', e=e)
for n, (ws, ss) in enumerate(P6):
    ws = ws.split(); used = []
    for w in ws: gl(w)
    for s in ss:
        s, e = s.split('|'); m = re.match(r'(.*)（(.+)）(.*)', s); see(s); assert m[2] in ws, s; used.append(m[2])
        add(p=6, t='cl', hp=blank(m[1], m[3]), set=n, ws=ws, h=f'{m[1]}（　　）{m[3]}', r=m[2], x=f'{m[1]}{m[2]}{m[3]} {py(m[1] + m[2] + m[3])} — {e}', w=m[2])
    assert sorted(used + ws[-1:]) == sorted(ws), ws
for n, (tx, en, qs) in enumerate(P7):
    see(tx)
    for q in qs:
        q, o, e = q.split('|'); o = o.split('/'); see(q + ''.join(o)); assert len(set(o)) == 3
        for z in o: gl(z)
        add(p=7, t='rd', hp=py(q), he=e, set=n, tx=tx, h=q, o=o, a=0, x=f'{py(q)} — {e}', py=py(tx), e=en)
D = json.load(open(f'{SRC}/data_R.json', encoding='utf-8'))
D['BANK'] = {'V': 2, 'MC': MC, 'PARTS': PARTS, 'INTRO': INTRO, 'GL': GL}
json.dump(D, open(f'{SRC}/data_R.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print({p: sum(1 for q in MC if q['p'] == p) for p in range(1, 8)}, 'total', len(MC))
print('characters not in any class word list:', ' '.join(sorted(USED - ALLOWED)) or 'none')
print('pinyin by fallback:', ' '.join(sorted(UNK)) or 'none')
if '-v' in sys.argv:
    seen = set()
    for q in MC:
        t = q.get('py', '') + ' | ' + q['x']
        if q['p'] > 1 and t not in seen: seen.add(t); print(q['p'], q.get('h') or ''.join(q.get('tk', q.get('s', []))), '|', t.split(' — ')[0].strip(' |') if q['p'] != 5 else q['x'])
