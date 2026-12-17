# Reading (乐读 Book 1) word library. (h, p, e, lesson, c)  c: core = write ×15 word; ex = example character (recognise)
W = []
def add(l, c, s):
    for line in s.strip().split('\n'):
        h, p, e = [x.strip() for x in line.split('|')]
        W.append((h, p, e, l, c))
add(1,'core','''一|yī|one
二|èr|two
三|sān|three
四|sì|four
五|wǔ|five
六|liù|six
七|qī|seven
八|bā|eight
九|jiǔ|nine
十|shí|ten
百|bǎi|hundred
千|qiān|thousand
万|wàn|ten thousand''')
add(2,'core','''人|rén|person
口|kǒu|mouth; (measure word for family members)
好|hǎo|good
弟弟|dìdi|younger brother
很|hěn|very
课|kè|lesson, class
买|mǎi|to buy
又|yòu|again
习|xí|to practise (学习)
我|wǒ|I, me
飞|fēi|to fly
子|zǐ|child; (noun suffix -zi)
那|nà|that
水|shuǐ|water
儿|ér|son; (-r suffix)
山|shān|mountain
马|mǎ|horse
么|me|(in 什么, 怎么)
妈妈|māma|mom
心|xīn|heart
奶|nǎi|milk; grandma (奶奶)
老虎|lǎohǔ|tiger''')
add(2,'ex','''凹|āo|concave (example of 横折折)
凸|tū|convex (example of 横折折折)
朵|duǒ|(measure word for flowers) — example of 横折弯
及|jí|and; reach — example of 横折折撇
鼎|dǐng|ancient cooking vessel — example of 竖折折
专|zhuān|special — example of 竖折撇''')
add(3,'core','''日|rì|sun; day
月|yuè|moon; month
火|huǒ|fire
牛|niú|cow, ox
雨|yǔ|rain
女|nǚ|woman, female
瓜|guā|melon
果|guǒ|fruit
王|wáng|king; (surname Wang)
车|chē|vehicle, car
鱼|yú|fish
生日|shēngrì|birthday
月亮|yuèliang|the moon
下雨|xià yǔ|to rain
牛奶|niúnǎi|milk
女儿|nǚ'ér|daughter
西瓜|xīguā|watermelon
水果|shuǐguǒ|fruit
火车|huǒchē|train''')
add(4,'core','''上|shàng|up, on, above
下|xià|down, below
中|zhōng|middle
本|běn|root; (measure word for books)
末|mò|end, tip
天|tiān|sky; day
太|tài|too, very
今天|jīntiān|today
上课|shàngkè|to have class
下课|xiàkè|class is over
中国|Zhōngguó|China
周末|zhōumò|weekend
太阳|tàiyáng|the sun''')
add(4,'ex','''刃|rèn|blade, knife edge (刀 + a dot)''')
add(5,'core','''林|lín|woods, grove
森林|sēnlín|forest
步|bù|step, pace
看|kàn|to look, to see
笔|bǐ|pen
有|yǒu|to have
家|jiā|home, family
明|míng|bright
休|xiū|to rest
美|měi|beautiful
安|ān|peace, safe
比|bǐ|to compare; than
友|yǒu|friend
坐|zuò|to sit
酒|jiǔ|alcohol, wine
祝|zhù|to wish
散步|sànbù|to take a walk
明天|míngtiān|tomorrow
休息|xiūxi|to rest
美国|Měiguó|USA
朋友|péngyou|friend''')
add(5,'ex','''森|sēn|forest (three trees)
奔|bēn|to run quickly''')
add(6,'core','''你|nǐ|you
他|tā|he
们|men|(plural suffix)
做|zuò|to do, to make
体|tǐ|body
吃|chī|to eat
叫|jiào|to be called; to call
哪|nǎ|which
吧|ba|(suggestion particle)
呢|ne|(question particle)
吗|ma|(yes/no question particle)
妹妹|mèimei|younger sister
姐姐|jiějie|older sister
她|tā|she
姓|xìng|surname; to be surnamed
汉语|Hànyǔ|Chinese language
没|méi|not (have)
漂亮|piàoliang|pretty
油|yóu|oil
早|zǎo|early
晚|wǎn|late; evening
昨天|zuótiān|yesterday
时间|shíjiān|time
工作|gōngzuò|to work; job
喝|hē|to drink
果汁|guǒzhī|fruit juice
信|xìn|letter; to believe
唱|chàng|to sing
结婚|jiéhūn|to marry
洗|xǐ|to wash
告诉|gàosu|to tell
海|hǎi|sea
游泳|yóuyǒng|to swim
星星|xīngxing|star''')
add(6,'ex','''蚂|mǎ|(in 蚂蚁 ant) — 虫 + 马 sound
骑|qí|to ride — 马 + 奇 sound
姑|gū|aunt (father's sister)
景|jǐng|scenery
化|huà|to change
娶|qǔ|(of a man) to marry
使|shǐ|to make, to use; envoy
吸|xī|to suck, to breathe in
妻|qī|wife''')
add(7,'core','''读|dú|to read
谢谢|xièxie|thank you
语|yǔ|language
谁|shéi|who
请|qǐng|please; to invite
说|shuō|to speak
词|cí|word
期|qī|period (星期 week)
眼睛|yǎnjing|eye
睡觉|shuìjiào|to sleep
床|chuáng|bed
杯子|bēizi|cup
桌子|zhuōzi|table
楼|lóu|building, floor
树|shù|tree
雪|xuě|snow
零|líng|zero
机|jī|machine (飞机 plane)
桃|táo|peach''')
add(7,'ex','''诉|sù|to tell (告诉)
讨|tǎo|to discuss (讨论)
眉|méi|eyebrow
盲|máng|blind
梯|tī|ladder, stairs (电梯)
朝|zhāo|morning (朝阳)
望|wàng|to look far; to hope
雾|wù|fog
雷|léi|thunder''')
add(8,'core','''入|rù|to enter
名字|míngzi|name
学习|xuéxí|to study
同学|tóngxué|classmate
高兴|gāoxìng|happy
商店|shāngdiàn|shop
住|zhù|to live
往|wǎng|towards
身体|shēntǐ|body, health
非常|fēicháng|very, extremely
食堂|shítáng|canteen
准备|zhǔnbèi|to prepare
公司|gōngsī|company
医生|yīshēng|doctor
衣服|yīfu|clothes
是|shì|to be
考试|kǎoshì|exam
飞机|fēijī|airplane
咖啡|kāfēi|coffee
蓝色|lánsè|blue
篮球|lánqiú|basketball
长城|Chángchéng|the Great Wall
常常|chángcháng|often
长大|zhǎngdà|to grow up
觉得|juéde|to think, to feel
睡懒觉|shuì lǎnjiào|to sleep in
爱好|àihào|hobby
方便|fāngbiàn|convenient
方便面|fāngbiànmiàn|instant noodles
便宜|piányi|cheap
快乐|kuàilè|happy
音乐|yīnyuè|music
教|jiāo|to teach
教室|jiàoshì|classroom''')
add(9,'core','''学生|xuésheng|student
数学|shùxué|mathematics
手|shǒu|hand
手表|shǒubiǎo|wristwatch
菜|cài|vegetable; dish
菜单|càidān|menu
电话|diànhuà|telephone
电脑|diànnǎo|computer
颜色|yánsè|colour
白色|báisè|white
红色|hóngsè|red
鞋|xié|shoe
运动鞋|yùndòngxié|sneakers
足球|zúqiú|football
羽毛球|yǔmáoqiú|badminton
肉|ròu|meat
鸡肉|jīròu|chicken (meat)
面包|miànbāo|bread
面条儿|miàntiáor|noodles
英语|Yīngyǔ|English
现在|xiànzài|now
现金|xiànjīn|cash
服务员|fúwùyuán|waiter, waitress
演员|yǎnyuán|actor''')
add(9,'ex','''生菜|shēngcài|lettuce
网球|wǎngqiú|tennis
猪肉|zhūròu|pork
拖鞋|tuōxié|slippers
成语|chéngyǔ|idiom
售货员|shòuhuòyuán|shop assistant''')
TITLES = {1:['横、竖、撇、捺、点、提','héng, shù, piě, nà, diǎn, tí','Basic strokes, stroke order, numbers'],
 2:['笔画和笔顺','bǐhuà hé bǐshùn','Derived strokes and stroke counts'],
 3:['象形字','xiàngxíngzì','Pictographs: characters that are pictures'],
 4:['指事字','zhǐshìzì','Indicative characters: pictures + a pointer'],
 5:['会意字','huìyìzì','Associative characters: two ideas make a new one'],
 6:['形声字（一）','xíngshēngzì (1)','Sound-meaning characters; radicals 亻口女氵日'],
 7:['形声字（二）','xíngshēngzì (2)','Radicals 讠月目木雨'],
 8:['“中国很行”','“Zhōngguó hěn xíng”','Look-alike, same-sound and multi-sound characters'],
 9:['见树木，也要见森林','jiàn shùmù, yě yào jiàn sēnlín','From characters to words']}
