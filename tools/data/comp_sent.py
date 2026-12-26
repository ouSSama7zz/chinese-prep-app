# 3 daily-life sentences per word (hanzi | English); pinyin is generated and checked automatically.
RAW = '''
不客气: 谢谢你！——不客气。|Thank you! — You're welcome. ; 不客气，这是我应该做的。|You're welcome, it's my pleasure. ; 老师说：“不客气。”|The teacher said: "You're welcome."
再见: 老师再见！|Goodbye, teacher! ; 明天见，再见！|See you tomorrow, bye! ; 我们说了再见就走了。|We said goodbye and left.
岁: 你今年几岁？|How old are you this year? ; 我今年十九岁。|I'm nineteen this year. ; 他儿子五岁了。|His son is five.
了: 我吃饭了。|I've eaten. ; 下雨了！|It's started raining! ; 他去北京了。|He went to Beijing.
大: 这个苹果很大。|This apple is big. ; 你多大了？|How old are you? ; 我们学校很大。|Our school is big.
会: 你会说汉语吗？|Can you speak Chinese? ; 我会做中国菜。|I can cook Chinese food. ; 明天会下雨吗？|Will it rain tomorrow?
写: 我会写汉字。|I can write Chinese characters. ; 请写你的名字。|Please write your name. ; 这个字怎么写？|How do you write this character?
汉字: 汉字很有意思。|Chinese characters are interesting. ; 我每天写汉字。|I write characters every day. ; 这个汉字是什么意思？|What does this character mean?
怎么: 这个字怎么读？|How do you read this character? ; 你怎么去学校？|How do you get to school? ; 你怎么不吃了？|Why did you stop eating?
米饭: 我想吃米饭。|I want to eat rice. ; 中午我吃米饭。|I eat rice at noon. ; 米饭很好吃。|The rice is delicious.
小: 这个杯子太小了。|This cup is too small. ; 我有一只小猫。|I have a little cat. ; 小王是我的同学。|Xiao Wang is my classmate.
猫: 我家有一只猫。|There's a cat at my home. ; 小猫在椅子下面。|The kitten is under the chair. ; 你喜欢猫吗？|Do you like cats?
狗: 我喜欢狗。|I like dogs. ; 小狗在哪儿？|Where is the puppy? ; 那只狗很大。|That dog is big.
椅子: 请坐这把椅子。|Please sit on this chair. ; 椅子下面有一只猫。|There's a cat under the chair. ; 教室里有很多椅子。|There are many chairs in the classroom.
下面: 书在桌子下面。|The book is under the table. ; 小狗在椅子下面。|The puppy is under the chair. ; 下面是我的房间。|Below is my room.
吃饭: 我们去吃饭吧。|Let's go eat. ; 你几点吃饭？|What time do you eat? ; 我和朋友一起吃饭。|I eat with friends.
前: 星期五前我能回来。|I can come back before Friday. ; 三天前他来了。|He came three days ago. ; 吃饭前要洗手。|Wash your hands before eating.
天气: 今天天气很好。|The weather is nice today. ; 明天天气怎么样？|What's the weather like tomorrow? ; 北京的天气很冷。|Beijing's weather is cold.
怎么样: 你身体怎么样？|How is your health? ; 这件衣服怎么样？|How is this piece of clothing? ; 我们明天去，怎么样？|How about we go tomorrow?
小姐: 王小姐，你好！|Hello, Miss Wang! ; 那位小姐是谁？|Who is that young lady? ; 小姐，请问这个多少钱？|Miss, how much is this?
喂: 喂，你好！|Hello? (on the phone) ; 喂，是李老师吗？|Hello, is that Teacher Li? ; 喂，你在哪儿？|Hello, where are you?
电视: 我在家看电视。|I watch TV at home. ; 你喜欢看电视吗？|Do you like watching TV? ; 电视上有什么？|What's on TV?
给: 我给你打电话。|I'll call you. ; 请给我一杯茶。|Please give me a cup of tea. ; 妈妈给我买了一本书。|Mom bought me a book.
打电话: 我给妈妈打电话。|I call my mom. ; 晚上给我打电话吧。|Call me tonight. ; 他在打电话。|He is on the phone.
东西: 我去商店买东西。|I'm going shopping. ; 这是什么东西？|What is this thing? ; 你的东西在这儿。|Your things are here.
一点儿: 我会说一点儿汉语。|I speak a little Chinese. ; 请喝一点儿水。|Please drink a little water. ; 便宜一点儿吧！|A bit cheaper, please!
看见: 你看见我的书了吗？|Have you seen my book? ; 我看见他了。|I saw him. ; 我没看见你的手机。|I didn't see your phone.
先生: 李先生，您好！|Hello, Mr. Li! ; 张先生在吗？|Is Mr. Zhang in? ; 这位先生是医生。|This gentleman is a doctor.
开: 他会开车。|He can drive. ; 请开门。|Please open the door. ; 商店九点开门。|The shop opens at nine.
回来: 他什么时候回来？|When will he come back? ; 我十分钟后回来。|I'll be back in ten minutes. ; 爸爸回来了！|Dad is back!
后: 我吃饭后去学校。|I go to school after eating. ; 十分钟后见。|See you in ten minutes. ; 下课后我们去打球吧。|Let's play ball after class.
啊: 好啊！|Sure! ; 你也来啊！|You're coming too! ; 今天真冷啊！|It's really cold today!
不少: 她买了不少衣服。|She bought quite a few clothes. ; 今天来了不少人。|Quite a lot of people came today. ; 我学了不少汉字。|I've learned quite a few characters.
大学: 我在中国上大学。|I go to university in China. ; 这个大学很大。|This university is big. ; 我们是大学同学。|We're university classmates.
饭店: 我们去饭店吃饭吧。|Let's eat at a restaurant. ; 这个饭店的菜很好吃。|This restaurant's food is good. ; 饭店离这儿不远。|The hotel isn't far from here.
出租车: 我们坐出租车去吧。|Let's take a taxi. ; 出租车来了！|The taxi is here! ; 坐出租车要多少钱？|How much is a taxi?
听: 请听我说。|Please listen to me. ; 我喜欢听音乐。|I like listening to music. ; 你听，下雨了。|Listen, it's raining.
旅游: 我想去北京旅游。|I want to travel to Beijing. ; 你喜欢旅游吗？|Do you like travelling? ; 九月去旅游最好。|September is the best time to travel.
最: 我最喜欢踢足球。|I like football most. ; 他是我最好的朋友。|He's my best friend. ; 这个最便宜。|This one is the cheapest.
运动: 你喜欢什么运动？|What sport do you like? ; 每天运动对身体好。|Exercising every day is good for you. ; 我们一起去运动吧。|Let's go exercise together.
踢足球: 我们去踢足球吧。|Let's go play football. ; 他每天下午踢足球。|He plays football every afternoon. ; 你会踢足球吗？|Can you play football?
新: 这是我的新手机。|This is my new phone. ; 他是新来的老师。|He's the new teacher. ; 新年快乐！|Happy New Year!
它: 那是我的猫，它叫花花。|That's my cat, its name is Huahua. ; 它很漂亮。|It's very pretty. ; 它多大了？|How old is it?
生病: 他生病了。|He's ill. ; 我很少生病。|I'm rarely ill. ; 生病了要多休息。|Rest more when you're ill.
跑步: 我每天早上跑步。|I run every morning. ; 我们一起去跑步吧。|Let's go running together. ; 跑步对身体很好。|Running is good for your health.
药: 你吃药了吗？|Have you taken your medicine? ; 这个药一天吃三次。|Take this medicine three times a day. ; 医生给了我一些药。|The doctor gave me some medicine.
出院: 他什么时候能出院？|When can he leave hospital? ; 我明天出院。|I leave hospital tomorrow. ; 医生说下个星期能出院。|The doctor says he can leave next week.
高: 他很高。|He is tall. ; 你多高？|How tall are you? ; 这个楼很高。|This building is tall.
米: 我一米七五。|I'm 1.75 metres tall. ; 他一米八几。|He's over 1.8 metres. ; 学校离这儿五百米。|The school is 500 metres from here.
知道: 你知道他是谁吗？|Do you know who he is? ; 我不知道。|I don't know. ; 你怎么知道的？|How did you know?
忙: 你最近忙吗？|Have you been busy lately? ; 我今天很忙。|I'm very busy today. ; 他工作很忙。|He's busy with work.
报纸: 爸爸每天看报纸。|Dad reads the paper every day. ; 这是今天的报纸吗？|Is this today's newspaper? ; 报纸在桌子上。|The newspaper is on the table.
送: 我送你一本书。|I'll give you a book. ; 我送你去机场。|I'll take you to the airport. ; 送报纸的来了。|The paperboy is here.
一下: 请等一下。|Please wait a moment. ; 我看一下。|Let me have a look. ; 你介绍一下你自己吧。|Introduce yourself, please.
房间: 我的房间很小。|My room is small. ; 这是谁的房间？|Whose room is this? ; 房间里有一张床。|There's a bed in the room.
丈夫: 她丈夫是医生。|Her husband is a doctor. ; 这是我丈夫。|This is my husband. ; 她和丈夫一起去旅游。|She travels with her husband.
左边: 左边那个是我的。|The one on the left is mine. ; 银行在学校左边。|The bank is to the left of the school. ; 请往左边走。|Please go to the left.
接: 我去机场接你。|I'll pick you up at the airport. ; 电话是谁接的？|Who answered the phone? ; 妈妈来接我了。|Mom came to pick me up.
开始: 我们几点开始上课？|What time does class start? ; 考试开始了。|The exam has started. ; 我十一岁开始踢足球。|I started playing football at eleven.
已经: 我已经吃饭了。|I've already eaten. ; 他已经走了。|He's already left. ; 我已经学了一年汉语。|I've studied Chinese for a year already.
长: 这件衣服有点儿长。|This piece of clothing is a bit long. ; 你学汉语多长时间了？|How long have you studied Chinese? ; 长城很长。|The Great Wall is very long.
帮: 你能帮我吗？|Can you help me? ; 我帮你拿。|I'll carry it for you. ; 他帮我介绍了一个工作。|He helped me find a job.
介绍: 我来介绍一下。|Let me introduce. ; 请介绍一下你的家。|Please describe your family. ; 这个工作是朋友介绍的。|A friend introduced me to this job.
外面: 外面下雨了。|It's raining outside. ; 我在外面等你。|I'll wait for you outside. ; 外面很冷。|It's cold outside.
不错: 你的汉语很不错！|Your Chinese is pretty good! ; 这个菜不错。|This dish is not bad. ; 今天天气不错。|The weather is nice today.
意思: 这个词是什么意思？|What does this word mean? ; 我不懂你的意思。|I don't get what you mean. ; 不好意思！|Sorry! / Excuse me!
门: 请开门。|Please open the door. ; 门开着呢。|The door is open. ; 商店几点关门？|What time does the shop close?
外: 门外有一辆自行车。|There's a bike outside the door. ; 我在学校外住。|I live off campus. ; 他是外国人。|He's a foreigner.
自行车: 我骑自行车去学校。|I ride my bike to school. ; 这是谁的自行车？|Whose bike is this? ; 我的自行车是新的。|My bike is new.
羊肉: 我喜欢吃羊肉。|I like lamb. ; 这个羊肉很好吃。|This lamb is delicious. ; 我们吃羊肉还是鸡肉？|Shall we eat lamb or chicken?
面条: 我中午吃面条。|I eat noodles at noon. ; 来一碗面条吧。|A bowl of noodles, please. ; 这儿的面条很好吃。|The noodles here are good.
打篮球: 我们去打篮球吧。|Let's go play basketball. ; 他打篮球打得很好。|He plays basketball well. ; 你喜欢打篮球吗？|Do you like basketball?
因为: 因为下雨，所以我没去。|Because it rained, I didn't go. ; 我很累，因为昨天睡得很晚。|I'm very tired, because I went to bed late yesterday. ; 因为他生病了，所以没来。|He didn't come because he was ill.
所以: 今天很冷，所以我穿了很多。|It's cold today, so I'm wearing a lot. ; 我很忙，所以不能去。|I'm busy, so I can't go. ; 他喜欢中国，所以学汉语。|He likes China, so he studies Chinese.
公斤: 苹果多少钱一公斤？|How much is a kilo of apples? ; 我六十五公斤。|I weigh 65 kilos. ; 我买了两公斤鸡蛋。|I bought two kilos of eggs.
机场: 我去机场接朋友。|I'm going to the airport to meet a friend. ; 机场离这儿很远。|The airport is far from here. ; 我们坐出租车去机场吧。|Let's take a taxi to the airport.
路: 路上车很多。|There are many cars on the road. ; 我在去机场的路上。|I'm on my way to the airport. ; 这条路很长。|This road is long.
离: 你家离学校远吗？|Is your home far from school? ; 我家离这儿很近。|My home is close to here. ; 离考试还有三天。|Three days to the exam.
公共汽车: 我坐公共汽车去学校。|I take the bus to school. ; 公共汽车来了！|The bus is here! ; 坐公共汽车很便宜。|Taking the bus is cheap.
小时: 我每天学习两个小时。|I study two hours a day. ; 坐车要一个小时。|It takes an hour by car. ; 我等了你半个小时。|I waited half an hour for you.
慢: 请说慢一点儿。|Please speak a bit slower. ; 公共汽车太慢了。|The bus is too slow. ; 慢慢吃！|Enjoy your meal! (eat slowly)
快: 快走吧！|Let's go, quickly! ; 他跑得很快。|He runs fast. ; 考试快到了。|The exam is coming soon.
过: 我们一起过生日吧。|Let's celebrate the birthday together. ; 你新年怎么过？|How will you spend New Year? ; 过马路要小心。|Be careful crossing the road.
走: 我们走吧。|Let's go. ; 往前走就到了。|Go straight and you'll get there. ; 他已经走了。|He has already left.
到: 我到学校了。|I've arrived at school. ; 你什么时候到？|When will you arrive? ; 二十分钟就到。|We'll be there in twenty minutes.
再: 请再说一遍。|Please say it again. ; 明天再来吧。|Come again tomorrow. ; 我想想再告诉你。|I'll think and then tell you.
让: 让我想想。|Let me think. ; 妈妈让我早点儿回家。|Mom told me to come home early. ; 医生让我多休息。|The doctor told me to rest more.
等: 请等我一下。|Please wait for me. ; 我在门口等你。|I'll wait for you at the door. ; 我们等了很长时间。|We waited a long time.
事情: 你有什么事情？|What's the matter? ; 我今天事情很多。|I have a lot to do today. ; 这件事情很重要。|This matter is important.
白: 我要那件白的。|I want that white one. ; 他的衣服是白色的。|His clothes are white. ; 雪是白的。|Snow is white.
黑: 我喜欢黑色。|I like black. ; 天黑了，我们回家吧。|It's dark, let's go home. ; 那只狗是黑的。|That dog is black.
错: 对不起，我打错了。|Sorry, wrong number. ; 这个题我做错了。|I got this question wrong. ; 你说得不错。|You put it well.
从: 我从摩洛哥来。|I come from Morocco. ; 从这儿到学校要十分钟。|It's ten minutes from here to school. ; 他从下个星期一开始上班。|He starts work next Monday.
跳舞: 她很喜欢跳舞。|She loves dancing. ; 我们一起去跳舞吧。|Let's go dancing together. ; 你会跳舞吗？|Can you dance?
第一: 这是我第一次来中国。|This is my first time in China. ; 他考了第一。|He came first in the exam. ; 第一个问题是什么？|What's the first question?
希望: 我希望你能来。|I hope you can come. ; 希望明天不下雨。|Hope it won't rain tomorrow. ; 我希望考试顺利。|I hope the exam goes well.
问题: 我有一个问题。|I have a question. ; 没问题！|No problem! ; 这个问题很难。|This question is difficult.
欢迎: 欢迎你来我家！|Welcome to my home! ; 欢迎来中国！|Welcome to China! ; 非常欢迎！|You're very welcome!
上班: 我爸爸八点上班。|My dad starts work at eight. ; 你怎么去上班？|How do you get to work? ; 他今天不上班。|He doesn't work today.
懂: 你听懂了吗？|Did you understand? ; 我看不懂这个字。|I can't read this character. ; 我懂了，谢谢！|I get it, thanks!
完: 我吃完了。|I've finished eating. ; 你做完作业了吗？|Have you finished your homework? ; 题太多，我没做完。|Too many questions, I didn't finish.
题: 这个题很难。|This question is hard. ; 考试有多少个题？|How many questions are on the exam? ; 我做对了九个题。|I got nine questions right.
帮助: 谢谢你的帮助！|Thanks for your help! ; 看电视对学汉语有帮助。|Watching TV helps with learning Chinese. ; 有问题可以找老师帮助。|If you have a problem, ask the teacher for help.
别: 别找了！|Stop looking! ; 别走，等等我！|Don't go, wait for me! ; 别喝冷水。|Don't drink cold water.
哥哥: 我哥哥比我大三岁。|My brother is three years older than me. ; 你有哥哥吗？|Do you have an older brother? ; 哥哥在北京工作。|My older brother works in Beijing.
鸡蛋: 我早上吃两个鸡蛋。|I eat two eggs in the morning. ; 鸡蛋多少钱一斤？|How much are eggs per jin? ; 妈妈买了鸡蛋。|Mom bought eggs.
正在: 我正在吃饭。|I'm eating right now. ; 他正在打电话。|He's on the phone right now. ; 我们正在上课。|We're in class now.
手机: 我的手机在哪儿？|Where's my phone? ; 你的手机号是多少？|What's your phone number? ; 手机在桌子上呢。|The phone is on the table.
唱歌: 我喜欢唱歌。|I like singing. ; 我们去唱歌吧！|Let's go sing! ; 她唱歌唱得很好。|She sings very well.
孩子: 这个孩子很可爱。|This child is cute. ; 你有孩子吗？|Do you have children? ; 孩子们在外面玩儿。|The children are playing outside.
右边: 右边那个人是谁？|Who's the person on the right? ; 银行在右边。|The bank is on the right. ; 请往右边走。|Please go to the right.
说话: 请别说话。|Please don't talk. ; 他说话很快。|He speaks fast. ; 我听见她说话了。|I heard her talking.
可能: 明天可能下雨。|It might rain tomorrow. ; 他可能不来了。|He may not come. ; 这不可能！|That's impossible!
去年: 我去年来中国。|I came to China last year. ; 去年的冬天很冷。|Last winter was cold. ; 她是去年来的老师。|She's the teacher who came last year.
得: 你说得很好。|You speak very well. ; 他跑得很快。|He runs fast. ; 你穿得太少了。|You're wearing too little.
妻子: 他妻子是老师。|His wife is a teacher. ; 我妻子做饭做得很好。|My wife cooks very well. ; 这是我的妻子。|This is my wife.
度: 今天零下五度。|It's minus five today. ; 明天二十度。|Tomorrow it's twenty degrees. ; 今天多少度？|What's the temperature today?
穿: 今天很冷，多穿点儿。|It's cold today, wear more. ; 你穿得太少了。|You're wearing too little. ; 她穿着红色的衣服。|She's wearing red clothes.
进: 请进！|Come in, please! ; 他进教室了。|He went into the classroom. ; 我可以进来吗？|May I come in?
近: 我家离学校很近。|My home is close to school. ; 商店很近，走路五分钟。|The shop is close, five minutes' walk. ; 你住得近吗？|Do you live nearby?
着: 门开着呢。|The door is open. ; 他手里拿着一本书。|He's holding a book. ; 她笑着说：“你好！”|She said "Hello!" with a smile.
拿: 你手里拿着什么？|What are you holding? ; 我帮你拿吧。|Let me carry it for you. ; 请拿一下这个。|Please hold this.
铅笔: 我有一支铅笔。|I have a pencil. ; 可以用一下你的铅笔吗？|Can I use your pencil? ; 考试要带铅笔。|Bring a pencil to the exam.
笑: 她笑了。|She smiled. ; 你笑什么？|What are you laughing at? ; 他每天都笑着上班。|He goes to work smiling every day.
路口: 在前面的路口往右走。|Turn right at the next crossing. ; 我在路口等你。|I'll wait for you at the crossing. ; 路口有一个商店。|There's a shop at the crossing.
一直: 一直往前走。|Go straight ahead. ; 我一直在等你。|I've been waiting for you all along. ; 他一直很忙。|He's always busy.
有意思: 这个电影很有意思。|This film is interesting. ; 学汉语很有意思。|Learning Chinese is interesting. ; 你觉得有意思吗？|Do you find it interesting?
但是: 我想去，但是没有时间。|I want to go, but I have no time. ; 这个很好，但是太贵了。|This is good, but too expensive. ; 汉语很难，但是很有意思。|Chinese is hard but interesting.
虽然: 虽然下雨，但是我们还去。|Although it's raining, we're still going. ; 虽然很累，但是我很高兴。|Although tired, I'm happy. ; 他虽然很忙，但是每天运动。|Although busy, he exercises every day.
次: 我去过两次北京。|I've been to Beijing twice. ; 请再说一次。|Please say it once more. ; 这是我第一次吃羊肉。|This is my first time eating lamb.
玩儿: 我们去公园玩儿吧。|Let's go have fun in the park. ; 周末你去哪儿玩儿？|Where are you going for fun at the weekend? ; 孩子们在外面玩儿。|The children are playing outside.
晴: 今天是晴天。|It's sunny today. ; 明天天气晴。|Tomorrow will be sunny. ; 天晴了，我们出去吧。|The sky has cleared, let's go out.
阴: 今天是阴天。|It's cloudy today. ; 明天阴，可能下雨。|Cloudy tomorrow, maybe rain. ; 天阴了。|It's clouded over.
新年: 新年快乐！|Happy New Year! ; 新年你准备做什么？|What are you doing for New Year? ; 新年就要到了。|New Year is coming.
票: 我买了两张电影票。|I bought two film tickets. ; 你买票了吗？|Have you bought a ticket? ; 火车票多少钱？|How much is the train ticket?
火车站: 火车站在哪儿？|Where's the railway station? ; 我去火车站买票。|I'm going to the station to buy a ticket. ; 火车站离这儿很远。|The station is far from here.
大家: 大家好！|Hello, everyone! ; 大家一起唱歌吧！|Let's all sing together! ; 谢谢大家！|Thank you, everyone!
更: 今天比昨天更冷。|Today is even colder than yesterday. ; 我更喜欢这个。|I like this one more. ; 你的汉语更好了！|Your Chinese has got even better!
'''
S = {}
for line in RAW.strip().split('\n'):
    w, rest = line.split(':', 1)
    S[w.strip()] = [[x.split('|')[0].strip(), x.split('|')[1].strip()] for x in rest.split(' ; ')]
