S = {}
def add(h, s):
    S[h] = [[y.strip() for y in x.split('|')] for x in s.strip().split('\n')]
add('百','''一百块钱。|Yìbǎi kuài qián.|One hundred yuan.
我们学校有三百个学生。|Wǒmen xuéxiào yǒu sānbǎi gè xuésheng.|Our school has 300 students.
这本书一百二十页。|Zhè běn shū yìbǎi èrshí yè.|This book has 120 pages.''')
add('千','''这个手机两千块。|Zhège shǒujī liǎngqiān kuài.|This phone costs 2,000 yuan.
一千米不远。|Yìqiān mǐ bù yuǎn.|One kilometre isn't far.
我有一千个问题！|Wǒ yǒu yìqiān gè wèntí!|I have a thousand questions!''')
add('万','''一万块钱很多。|Yíwàn kuài qián hěn duō.|Ten thousand yuan is a lot.
这个城市有一百万人。|Zhège chéngshì yǒu yìbǎi wàn rén.|This city has a million people.
谢谢，万分感谢！|Xièxie, wànfēn gǎnxiè!|Thank you so much!''')
add('口','''你家有几口人？|Nǐ jiā yǒu jǐ kǒu rén?|How many people are in your family?
我家有五口人。|Wǒ jiā yǒu wǔ kǒu rén.|There are five people in my family.
请张开口。|Qǐng zhāng kāi kǒu.|Please open your mouth.''')
add('弟弟','''我有一个弟弟。|Wǒ yǒu yí gè dìdi.|I have a younger brother.
我弟弟十岁。|Wǒ dìdi shí suì.|My little brother is ten.
弟弟喜欢踢足球。|Dìdi xǐhuan tī zúqiú.|My brother likes playing football.''')
add('又','''他又来了！|Tā yòu lái le!|He came again!
你又迟到了。|Nǐ yòu chídào le.|You're late again.
今天又下雨了。|Jīntiān yòu xià yǔ le.|It's raining again today.''')
add('习','''我每天学习汉语。|Wǒ měitiān xuéxí Hànyǔ.|I study Chinese every day.
我们去练习写字。|Wǒmen qù liànxí xiě zì.|Let's go practise writing characters.
这是一个好习惯。|Zhè shì yí gè hǎo xíguàn.|This is a good habit.''')
add('飞','''鸟在天上飞。|Niǎo zài tiān shang fēi.|Birds fly in the sky.
我明天飞北京。|Wǒ míngtiān fēi Běijīng.|I fly to Beijing tomorrow.
飞机飞得很高。|Fēijī fēi de hěn gāo.|The plane flies very high.''')
add('子','''这是我的儿子。|Zhè shì wǒ de érzi.|This is my son.
桌子上有书。|Zhuōzi shang yǒu shū.|There are books on the table.
孩子们在玩儿。|Háizimen zài wánr.|The children are playing.''')
add('儿','''你去哪儿？|Nǐ qù nǎr?|Where are you going?
他有一个儿子。|Tā yǒu yí gè érzi.|He has a son.
我们在这儿等你。|Wǒmen zài zhèr děng nǐ.|We'll wait for you here.''')
add('山','''我们去爬山吧。|Wǒmen qù pá shān ba.|Let's go climbing.
这座山很高。|Zhè zuò shān hěn gāo.|This mountain is very high.
山上有很多树。|Shān shang yǒu hěn duō shù.|There are many trees on the mountain.''')
add('马','''我会骑马。|Wǒ huì qí mǎ.|I can ride a horse.
马跑得很快。|Mǎ pǎo de hěn kuài.|Horses run fast.
我马上来！|Wǒ mǎshàng lái!|I'm coming right away!''')
add('么','''你叫什么名字？|Nǐ jiào shénme míngzi?|What's your name?
这个字怎么读？|Zhège zì zěnme dú?|How do you read this character?
你怎么了？|Nǐ zěnme le?|What's wrong?''')
add('心','''我很开心。|Wǒ hěn kāixīn.|I'm very happy.
小心！|Xiǎoxīn!|Be careful!
谢谢你的关心。|Xièxie nǐ de guānxīn.|Thanks for caring.''')
add('奶','''我每天早上喝牛奶。|Wǒ měitiān zǎoshang hē niúnǎi.|I drink milk every morning.
我奶奶七十岁了。|Wǒ nǎinai qīshí suì le.|My grandma is seventy.
请给我一杯奶茶。|Qǐng gěi wǒ yì bēi nǎichá.|A milk tea, please.''')
add('老虎','''老虎很大。|Lǎohǔ hěn dà.|Tigers are big.
我在动物园看到了老虎。|Wǒ zài dòngwùyuán kàndào le lǎohǔ.|I saw a tiger at the zoo.
老虎吃肉。|Lǎohǔ chī ròu.|Tigers eat meat.''')
add('日','''今天几月几日？|Jīntiān jǐ yuè jǐ rì?|What's the date today?
我的生日是五月一日。|Wǒ de shēngrì shì wǔ yuè yī rì.|My birthday is May 1st.
星期日我休息。|Xīngqīrì wǒ xiūxi.|I rest on Sunday.''')
add('火','''火很热。|Huǒ hěn rè.|Fire is hot.
我们坐火车去吧。|Wǒmen zuò huǒchē qù ba.|Let's go by train.
小心火！|Xiǎoxīn huǒ!|Careful with the fire!''')
add('牛','''我喜欢喝牛奶。|Wǒ xǐhuan hē niúnǎi.|I like milk.
牛肉很好吃。|Niúròu hěn hǎochī.|Beef is delicious.
这头牛很大。|Zhè tóu niú hěn dà.|This cow is big.''')
add('雨','''今天下雨了。|Jīntiān xià yǔ le.|It rained today.
雨很大，别出去。|Yǔ hěn dà, bié chūqu.|It's raining hard, don't go out.
带一把雨伞吧。|Dài yì bǎ yǔsǎn ba.|Take an umbrella.''')
add('瓜','''我喜欢吃西瓜。|Wǒ xǐhuan chī xīguā.|I like watermelon.
这个西瓜很甜。|Zhège xīguā hěn tián.|This watermelon is sweet.
夏天的瓜很便宜。|Xiàtiān de guā hěn piányi.|Melons are cheap in summer.''')
add('果','''你喜欢吃什么水果？|Nǐ xǐhuan chī shénme shuǐguǒ?|What fruit do you like?
苹果多少钱一斤？|Píngguǒ duōshao qián yì jīn?|How much is half a kilo of apples?
我想喝果汁。|Wǒ xiǎng hē guǒzhī.|I want some juice.''')
add('王','''我们的老师姓王。|Wǒmen de lǎoshī xìng Wáng.|Our teacher's surname is Wang.
王老师好！|Wáng lǎoshī hǎo!|Hello, Teacher Wang!
狮子是动物之王。|Shīzi shì dòngwù zhī wáng.|The lion is the king of animals.''')
add('车','''我坐车去学校。|Wǒ zuò chē qù xuéxiào.|I go to school by bus/car.
这是我的自行车。|Zhè shì wǒ de zìxíngchē.|This is my bike.
车来了！|Chē lái le!|The bus is here!''')
add('鱼','''我喜欢吃鱼。|Wǒ xǐhuan chī yú.|I like fish.
水里有很多鱼。|Shuǐ li yǒu hěn duō yú.|There are many fish in the water.
这条鱼很大。|Zhè tiáo yú hěn dà.|This fish is big.''')
add('生日','''祝你生日快乐！|Zhù nǐ shēngrì kuàilè!|Happy birthday!
你的生日是几月几号？|Nǐ de shēngrì shì jǐ yuè jǐ hào?|When is your birthday?
今天是我的生日。|Jīntiān shì wǒ de shēngrì.|Today is my birthday.''')
add('月亮','''今天的月亮很大。|Jīntiān de yuèliang hěn dà.|The moon is big tonight.
你看，月亮出来了！|Nǐ kàn, yuèliang chūlai le!|Look, the moon is out!
中秋节的月亮最圆。|Zhōngqiū Jié de yuèliang zuì yuán.|The moon is roundest at Mid-Autumn.''')
add('下雨','''明天会下雨吗？|Míngtiān huì xià yǔ ma?|Will it rain tomorrow?
下雨了，我们回家吧。|Xià yǔ le, wǒmen huí jiā ba.|It's raining, let's go home.
南昌常常下雨。|Nánchāng chángcháng xià yǔ.|It often rains in Nanchang.''')
add('牛奶','''我早上喝牛奶。|Wǒ zǎoshang hē niúnǎi.|I drink milk in the morning.
请给我一杯牛奶。|Qǐng gěi wǒ yì bēi niúnǎi.|A glass of milk, please.
牛奶在冰箱里。|Niúnǎi zài bīngxiāng li.|The milk is in the fridge.''')
add('火车','''我坐火车去北京。|Wǒ zuò huǒchē qù Běijīng.|I'm taking the train to Beijing.
火车几点开？|Huǒchē jǐ diǎn kāi?|What time does the train leave?
火车站在哪儿？|Huǒchēzhàn zài nǎr?|Where is the train station?''')
add('中','''我在中国学习。|Wǒ zài Zhōngguó xuéxí.|I study in China.
你会说中文吗？|Nǐ huì shuō Zhōngwén ma?|Can you speak Chinese?
我们中午见。|Wǒmen zhōngwǔ jiàn.|See you at noon.''')
add('末','''周末你做什么？|Zhōumò nǐ zuò shénme?|What do you do at the weekend?
周末我去看朋友。|Zhōumò wǒ qù kàn péngyou.|At the weekend I visit friends.
这是本月月末。|Zhè shì běn yuè yuèmò.|This is the end of the month.''')
add('太','''太好了！|Tài hǎo le!|Great!
这个太贵了。|Zhège tài guì le.|This is too expensive.
今天太热了。|Jīntiān tài rè le.|It's too hot today.''')
add('周末','''周末快乐！|Zhōumò kuàilè!|Have a nice weekend!
这个周末你有时间吗？|Zhège zhōumò nǐ yǒu shíjiān ma?|Are you free this weekend?
我周末不上课。|Wǒ zhōumò bú shàngkè.|I don't have class at the weekend.''')
add('太阳','''太阳出来了。|Tàiyáng chūlai le.|The sun is out.
今天太阳很大。|Jīntiān tàiyáng hěn dà.|The sun is strong today.
太阳在东边。|Tàiyáng zài dōngbian.|The sun is in the east.''')
add('林','''我们去树林里散步。|Wǒmen qù shùlín li sànbù.|Let's walk in the woods.
我的朋友姓林。|Wǒ de péngyou xìng Lín.|My friend's surname is Lin.
两个木是“林”。|Liǎng gè mù shì “lín”.|Two 木 make 林.''')
add('森林','''森林里有很多树。|Sēnlín li yǒu hěn duō shù.|There are many trees in the forest.
老虎住在森林里。|Lǎohǔ zhù zài sēnlín li.|Tigers live in the forest.
我们要保护森林。|Wǒmen yào bǎohù sēnlín.|We must protect forests.''')
add('步','''我们去散步吧。|Wǒmen qù sànbù ba.|Let's go for a walk.
我每天走一万步。|Wǒ měitiān zǒu yíwàn bù.|I walk 10,000 steps a day.
你的汉语进步很大！|Nǐ de Hànyǔ jìnbù hěn dà!|Your Chinese has improved a lot!''')
add('笔','''我没有笔。|Wǒ méiyǒu bǐ.|I don't have a pen.
可以用一下你的笔吗？|Kěyǐ yòng yíxià nǐ de bǐ ma?|Can I use your pen?
这支笔很好用。|Zhè zhī bǐ hěn hǎo yòng.|This pen writes well.''')
add('家','''我家在摩洛哥。|Wǒ jiā zài Móluògē.|My home is in Morocco.
我想回家。|Wǒ xiǎng huí jiā.|I want to go home.
欢迎来我家！|Huānyíng lái wǒ jiā!|Welcome to my home!''')
add('明','''我明天去商店。|Wǒ míngtiān qù shāngdiàn.|I'm going to the shop tomorrow.
他很聪明。|Tā hěn cōngming.|He is very clever.
日和月是“明”。|Rì hé yuè shì “míng”.|Sun and moon make 明 (bright).''')
add('休','''我想休息一下。|Wǒ xiǎng xiūxi yíxià.|I want to rest a bit.
星期天我休息。|Xīngqītiān wǒ xiūxi.|I rest on Sunday.
人在树旁边就是“休”。|Rén zài shù pángbiān jiù shì “xiū”.|A person by a tree is 休 (rest).''')
add('美','''这儿很美。|Zhèr hěn měi.|It's beautiful here.
他是美国人。|Tā shì Měiguó rén.|He is American.
你的字很美！|Nǐ de zì hěn měi!|Your handwriting is beautiful!''')
add('安','''路上注意安全。|Lùshang zhùyì ānquán.|Be safe on the way.
图书馆很安静。|Túshūguǎn hěn ānjìng.|The library is quiet.
晚安！|Wǎn'ān!|Good night!''')
add('比','''我比他高。|Wǒ bǐ tā gāo.|I'm taller than him.
今天比昨天冷。|Jīntiān bǐ zuótiān lěng.|Today is colder than yesterday.
我们比一比！|Wǒmen bǐ yi bǐ!|Let's compete!''')
add('友','''他是我的好朋友。|Tā shì wǒ de hǎo péngyou.|He is my good friend.
中国人很友好。|Zhōngguó rén hěn yǒuhǎo.|Chinese people are friendly.
我在中国有很多朋友。|Wǒ zài Zhōngguó yǒu hěn duō péngyou.|I have many friends in China.''')
add('酒','''我不喝酒。|Wǒ bù hē jiǔ.|I don't drink alcohol.
这是一家酒店。|Zhè shì yì jiā jiǔdiàn.|This is a hotel.
他喜欢喝啤酒。|Tā xǐhuan hē píjiǔ.|He likes beer.''')
add('祝','''祝你生日快乐！|Zhù nǐ shēngrì kuàilè!|Happy birthday to you!
祝你考试顺利！|Zhù nǐ kǎoshì shùnlì!|Good luck in your exam!
祝你身体健康。|Zhù nǐ shēntǐ jiànkāng.|Wishing you good health.''')
add('散步','''晚饭以后我去散步。|Wǎnfàn yǐhòu wǒ qù sànbù.|I take a walk after dinner.
我们一起散步吧。|Wǒmen yìqǐ sànbù ba.|Let's walk together.
他每天早上散步。|Tā měitiān zǎoshang sànbù.|He walks every morning.''')
add('休息','''你累了，休息一下吧。|Nǐ lèi le, xiūxi yíxià ba.|You're tired, have a rest.
我周末在家休息。|Wǒ zhōumò zài jiā xiūxi.|I rest at home at the weekend.
休息十分钟。|Xiūxi shí fēnzhōng.|Ten-minute break.''')
add('们','''你们好！|Nǐmen hǎo!|Hello, everyone!
我们是好朋友。|Wǒmen shì hǎo péngyou.|We are good friends.
他们是我的同学。|Tāmen shì wǒ de tóngxué.|They are my classmates.''')
add('做','''你在做什么？|Nǐ zài zuò shénme?|What are you doing?
我会做中国菜。|Wǒ huì zuò Zhōngguó cài.|I can cook Chinese food.
我做完作业了。|Wǒ zuòwán zuòyè le.|I've finished my homework.''')
add('体','''你身体好吗？|Nǐ shēntǐ hǎo ma?|How is your health?
我喜欢体育。|Wǒ xǐhuan tǐyù.|I like sports.
我们去体育馆吧。|Wǒmen qù tǐyùguǎn ba.|Let's go to the gym.''')
add('妹妹','''我有一个妹妹。|Wǒ yǒu yí gè mèimei.|I have a younger sister.
我妹妹是学生。|Wǒ mèimei shì xuésheng.|My little sister is a student.
妹妹喜欢唱歌。|Mèimei xǐhuan chàng gē.|My sister likes singing.''')
add('姐姐','''我姐姐是医生。|Wǒ jiějie shì yīshēng.|My older sister is a doctor.
你有姐姐吗？|Nǐ yǒu jiějie ma?|Do you have an older sister?
姐姐在北京工作。|Jiějie zài Běijīng gōngzuò.|My sister works in Beijing.''')
add('漂亮','''你的衣服很漂亮。|Nǐ de yīfu hěn piàoliang.|Your clothes are pretty.
这儿真漂亮！|Zhèr zhēn piàoliang!|It's really beautiful here!
她的字写得很漂亮。|Tā de zì xiě de hěn piàoliang.|She writes characters beautifully.''')
add('油','''加油！|Jiāyóu!|Come on! You can do it!
这个菜油太多了。|Zhège cài yóu tài duō le.|This dish is too oily.
汽车没油了。|Qìchē méi yóu le.|The car is out of fuel.''')
add('早','''早上好！|Zǎoshang hǎo!|Good morning!
我每天很早起床。|Wǒ měitiān hěn zǎo qǐchuáng.|I get up early every day.
你吃早饭了吗？|Nǐ chī zǎofàn le ma?|Have you had breakfast?''')
add('晚','''晚上好！|Wǎnshang hǎo!|Good evening!
对不起，我来晚了。|Duìbuqǐ, wǒ lái wǎn le.|Sorry, I'm late.
我们晚上去吃饭吧。|Wǒmen wǎnshang qù chī fàn ba.|Let's eat out tonight.''')
add('果汁','''我要一杯果汁。|Wǒ yào yì bēi guǒzhī.|I'd like a glass of juice.
你喝果汁还是咖啡？|Nǐ hē guǒzhī háishi kāfēi?|Juice or coffee?
这个果汁很甜。|Zhège guǒzhī hěn tián.|This juice is sweet.''')
add('信','''我给妈妈写信。|Wǒ gěi māma xiě xìn.|I write a letter to my mom.
我相信你！|Wǒ xiāngxìn nǐ!|I believe in you!
你收到我的信了吗？|Nǐ shōudào wǒ de xìn le ma?|Did you get my letter?''')
add('唱','''我们一起唱歌吧。|Wǒmen yìqǐ chàng gē ba.|Let's sing together.
她唱得很好。|Tā chàng de hěn hǎo.|She sings well.
你会唱中文歌吗？|Nǐ huì chàng Zhōngwén gē ma?|Can you sing Chinese songs?''')
add('结婚','''我姐姐结婚了。|Wǒ jiějie jiéhūn le.|My older sister got married.
你结婚了吗？|Nǐ jiéhūn le ma?|Are you married?
他们明年结婚。|Tāmen míngnián jiéhūn.|They are getting married next year.''')
add('洗','''吃饭以前要洗手。|Chī fàn yǐqián yào xǐ shǒu.|Wash your hands before eating.
我去洗衣服。|Wǒ qù xǐ yīfu.|I'm going to wash clothes.
洗手间在哪儿？|Xǐshǒujiān zài nǎr?|Where is the toilet?''')
add('告诉','''请告诉我你的名字。|Qǐng gàosu wǒ nǐ de míngzi.|Please tell me your name.
我告诉你一件事。|Wǒ gàosu nǐ yí jiàn shì.|Let me tell you something.
老师告诉我们明天考试。|Lǎoshī gàosu wǒmen míngtiān kǎoshì.|The teacher told us there's an exam tomorrow.''')
add('海','''我喜欢去海边。|Wǒ xǐhuan qù hǎibiān.|I like going to the seaside.
丹吉尔在海边。|Dānjí'ěr zài hǎibiān.|Tangier is by the sea.
我想去上海。|Wǒ xiǎng qù Shànghǎi.|I want to go to Shanghai.''')
add('游泳','''你会游泳吗？|Nǐ huì yóuyǒng ma?|Can you swim?
夏天我常常去游泳。|Xiàtiān wǒ chángcháng qù yóuyǒng.|I often swim in summer.
游泳对身体很好。|Yóuyǒng duì shēntǐ hěn hǎo.|Swimming is good for your health.''')
add('星星','''天上有很多星星。|Tiān shang yǒu hěn duō xīngxing.|There are many stars in the sky.
你看，星星很亮！|Nǐ kàn, xīngxing hěn liàng!|Look, the stars are bright!
晚上可以看星星。|Wǎnshang kěyǐ kàn xīngxing.|You can see the stars at night.''')
add('读','''请读一下这个句子。|Qǐng dú yíxià zhège jùzi.|Please read this sentence.
我每天读书。|Wǒ měitiān dú shū.|I read every day.
这个字怎么读？|Zhège zì zěnme dú?|How is this character read?''')
add('谢谢','''谢谢你！|Xièxie nǐ!|Thank you!
谢谢，不用了。|Xièxie, búyòng le.|Thanks, no need.
谢谢老师！|Xièxie lǎoshī!|Thank you, teacher!''')
add('语','''我学习汉语。|Wǒ xuéxí Hànyǔ.|I study Chinese.
你会说英语吗？|Nǐ huì shuō Yīngyǔ ma?|Can you speak English?
我的母语是阿拉伯语。|Wǒ de mǔyǔ shì Ālābóyǔ.|My mother tongue is Arabic.''')
add('说','''请再说一遍。|Qǐng zài shuō yí biàn.|Please say it again.
你说得对。|Nǐ shuō de duì.|You're right.
他说汉语说得很好。|Tā shuō Hànyǔ shuō de hěn hǎo.|He speaks Chinese well.''')
add('词','''这个词是什么意思？|Zhège cí shì shénme yìsi?|What does this word mean?
我每天学十个生词。|Wǒ měitiān xué shí gè shēngcí.|I learn ten new words a day.
我要买一本词典。|Wǒ yào mǎi yì běn cídiǎn.|I want to buy a dictionary.''')
add('期','''今天星期几？|Jīntiān xīngqī jǐ?|What day is it today?
下个星期我们考试。|Xià ge xīngqī wǒmen kǎoshì.|We have exams next week.
我喜欢放假期。|Wǒ xǐhuan fàng jiàqī.|I like holidays.''')
add('眼睛','''她的眼睛很大。|Tā de yǎnjing hěn dà.|She has big eyes.
我眼睛不舒服。|Wǒ yǎnjing bù shūfu.|My eyes don't feel well.
请闭上眼睛。|Qǐng bìshang yǎnjing.|Please close your eyes.''')
add('床','''我早上七点起床。|Wǒ zǎoshang qī diǎn qǐchuáng.|I get up at seven.
床上有一本书。|Chuáng shang yǒu yì běn shū.|There's a book on the bed.
这张床很舒服。|Zhè zhāng chuáng hěn shūfu.|This bed is comfortable.''')
add('杯子','''这是我的杯子。|Zhè shì wǒ de bēizi.|This is my cup.
杯子里有水。|Bēizi li yǒu shuǐ.|There's water in the cup.
请给我一个杯子。|Qǐng gěi wǒ yí gè bēizi.|Please give me a cup.''')
add('桌子','''书在桌子上。|Shū zài zhuōzi shang.|The book is on the table.
这张桌子很大。|Zhè zhāng zhuōzi hěn dà.|This table is big.
请把桌子擦一下。|Qǐng bǎ zhuōzi cā yíxià.|Please wipe the table.''')
add('树','''学校里有很多树。|Xuéxiào li yǒu hěn duō shù.|There are many trees at school.
这棵树很高。|Zhè kē shù hěn gāo.|This tree is very tall.
树上有一只鸟。|Shù shang yǒu yì zhī niǎo.|There's a bird in the tree.''')
add('雪','''下雪了！|Xià xuě le!|It's snowing!
北京冬天下雪。|Běijīng dōngtiān xià xuě.|It snows in Beijing in winter.
我没见过雪。|Wǒ méi jiànguo xuě.|I've never seen snow.''')
add('零','''现在零度。|Xiànzài líng dù.|It's zero degrees now.
这本书一百零五块。|Zhè běn shū yìbǎi líng wǔ kuài.|This book costs 105 yuan.
两千零二十六年。|Liǎngqiān líng èrshíliù nián.|The year 2026.''')
add('机','''我的手机没电了。|Wǒ de shǒujī méi diàn le.|My phone's battery is dead.
我们去机场吧。|Wǒmen qù jīchǎng ba.|Let's go to the airport.
我坐飞机回家。|Wǒ zuò fēijī huí jiā.|I fly home.''')
add('桃','''我喜欢吃桃子。|Wǒ xǐhuan chī táozi.|I like peaches.
这个桃很甜。|Zhège táo hěn tián.|This peach is sweet.
春天有桃花。|Chūntiān yǒu táohuā.|There are peach blossoms in spring.''')
add('入','''请进入教室。|Qǐng jìnrù jiàoshì.|Please enter the classroom.
入口在哪儿？|Rùkǒu zài nǎr?|Where is the entrance?
他是新入学的学生。|Tā shì xīn rùxué de xuésheng.|He's a newly enrolled student.''')
add('往','''往前走。|Wǎng qián zǒu.|Go straight ahead.
往左拐。|Wǎng zuǒ guǎi.|Turn left.
这个车往哪儿开？|Zhège chē wǎng nǎr kāi?|Where is this bus going?''')
add('身体','''你身体好吗？|Nǐ shēntǐ hǎo ma?|How is your health?
我身体很好。|Wǒ shēntǐ hěn hǎo.|I'm in good health.
多运动，身体好。|Duō yùndòng, shēntǐ hǎo.|More exercise, better health.''')
add('非常','''我非常喜欢中国菜。|Wǒ fēicháng xǐhuan Zhōngguó cài.|I really like Chinese food.
今天非常冷。|Jīntiān fēicháng lěng.|It's extremely cold today.
非常感谢！|Fēicháng gǎnxiè!|Thank you very much!''')
add('食堂','''我们去食堂吃饭吧。|Wǒmen qù shítáng chī fàn ba.|Let's eat in the canteen.
食堂的饭很便宜。|Shítáng de fàn hěn piányi.|Canteen food is cheap.
食堂几点开门？|Shítáng jǐ diǎn kāimén?|What time does the canteen open?''')
add('准备','''你准备好了吗？|Nǐ zhǔnbèi hǎo le ma?|Are you ready?
我在准备考试。|Wǒ zài zhǔnbèi kǎoshì.|I'm preparing for the exam.
我准备明天回家。|Wǒ zhǔnbèi míngtiān huí jiā.|I plan to go home tomorrow.''')
add('公司','''我爸爸有一个公司。|Wǒ bàba yǒu yí gè gōngsī.|My dad has a company.
你在哪个公司工作？|Nǐ zài nǎge gōngsī gōngzuò?|Which company do you work for?
公司离这儿很近。|Gōngsī lí zhèr hěn jìn.|The company is close to here.''')
add('衣服','''这件衣服多少钱？|Zhè jiàn yīfu duōshao qián?|How much is this piece of clothing?
我去买衣服。|Wǒ qù mǎi yīfu.|I'm going to buy clothes.
天冷了，多穿衣服。|Tiān lěng le, duō chuān yīfu.|It's getting cold, wear more clothes.''')
add('考试','''明天有考试。|Míngtiān yǒu kǎoshì.|There's an exam tomorrow.
我考试考得很好。|Wǒ kǎoshì kǎo de hěn hǎo.|I did well in the exam.
祝你考试顺利！|Zhù nǐ kǎoshì shùnlì!|Good luck in your exam!''')
add('蓝色','''我喜欢蓝色。|Wǒ xǐhuan lánsè.|I like blue.
天是蓝色的。|Tiān shì lánsè de.|The sky is blue.
我要那件蓝色的衣服。|Wǒ yào nà jiàn lánsè de yīfu.|I want that blue piece of clothing.''')
add('篮球','''我们去打篮球吧。|Wǒmen qù dǎ lánqiú ba.|Let's play basketball.
他篮球打得很好。|Tā lánqiú dǎ de hěn hǎo.|He plays basketball well.
你喜欢看篮球比赛吗？|Nǐ xǐhuan kàn lánqiú bǐsài ma?|Do you like watching basketball games?''')
add('长城','''我想去长城。|Wǒ xiǎng qù Chángchéng.|I want to visit the Great Wall.
长城很长。|Chángchéng hěn cháng.|The Great Wall is very long.
你去过长城吗？|Nǐ qùguo Chángchéng ma?|Have you been to the Great Wall?''')
add('长大','''我在丹吉尔长大。|Wǒ zài Dānjí'ěr zhǎngdà.|I grew up in Tangier.
你长大想做什么？|Nǐ zhǎngdà xiǎng zuò shénme?|What do you want to be when you grow up?
孩子长大了。|Háizi zhǎngdà le.|The child has grown up.''')
add('觉得','''我觉得汉语很有意思。|Wǒ juéde Hànyǔ hěn yǒu yìsi.|I think Chinese is interesting.
你觉得怎么样？|Nǐ juéde zěnmeyàng?|What do you think?
我觉得有点儿冷。|Wǒ juéde yǒudiǎnr lěng.|I feel a bit cold.''')
add('睡懒觉','''周末我喜欢睡懒觉。|Zhōumò wǒ xǐhuan shuì lǎnjiào.|I like sleeping in at weekends.
别睡懒觉了，起床！|Bié shuì lǎnjiào le, qǐchuáng!|Stop sleeping in, get up!
今天我睡了一个懒觉。|Jīntiān wǒ shuìle yí gè lǎnjiào.|I slept in today.''')
add('爱好','''你的爱好是什么？|Nǐ de àihào shì shénme?|What's your hobby?
我的爱好是踢足球。|Wǒ de àihào shì tī zúqiú.|My hobby is playing football.
我们的爱好一样。|Wǒmen de àihào yíyàng.|We have the same hobby.''')
add('方便','''坐地铁很方便。|Zuò dìtiě hěn fāngbiàn.|Taking the metro is convenient.
你现在方便吗？|Nǐ xiànzài fāngbiàn ma?|Is now a good time for you?
这儿买东西很方便。|Zhèr mǎi dōngxi hěn fāngbiàn.|Shopping here is convenient.''')
add('方便面','''我晚上吃方便面。|Wǒ wǎnshang chī fāngbiànmiàn.|I eat instant noodles in the evening.
方便面不太健康。|Fāngbiànmiàn bú tài jiànkāng.|Instant noodles aren't very healthy.
商店里有方便面。|Shāngdiàn li yǒu fāngbiànmiàn.|The shop has instant noodles.''')
add('快乐','''新年快乐！|Xīnnián kuàilè!|Happy New Year!
祝你生日快乐！|Zhù nǐ shēngrì kuàilè!|Happy birthday!
我在中国很快乐。|Wǒ zài Zhōngguó hěn kuàilè.|I'm happy in China.''')
add('教','''王老师教我们汉语。|Wáng lǎoshī jiāo wǒmen Hànyǔ.|Teacher Wang teaches us Chinese.
你能教我吗？|Nǐ néng jiāo wǒ ma?|Can you teach me?
我们在教室上课。|Wǒmen zài jiàoshì shàngkè.|We have class in the classroom.''')
add('数学','''我喜欢数学。|Wǒ xǐhuan shùxué.|I like maths.
数学考试很难。|Shùxué kǎoshì hěn nán.|The maths exam is hard.
他是数学老师。|Tā shì shùxué lǎoshī.|He is a maths teacher.''')
add('手','''吃饭以前洗手。|Chī fàn yǐqián xǐ shǒu.|Wash your hands before eating.
请举手。|Qǐng jǔ shǒu.|Please raise your hand.
我的手很冷。|Wǒ de shǒu hěn lěng.|My hands are cold.''')
add('手表','''我的手表很贵。|Wǒ de shǒubiǎo hěn guì.|My watch is expensive.
你的手表几点了？|Nǐ de shǒubiǎo jǐ diǎn le?|What time is it on your watch?
我想买一块手表。|Wǒ xiǎng mǎi yí kuài shǒubiǎo.|I want to buy a watch.''')
add('菜','''我喜欢吃中国菜。|Wǒ xǐhuan chī Zhōngguó cài.|I like Chinese food.
这个菜很辣。|Zhège cài hěn là.|This dish is spicy.
我去买菜。|Wǒ qù mǎi cài.|I'm going to buy groceries.''')
add('菜单','''服务员，请给我菜单。|Fúwùyuán, qǐng gěi wǒ càidān.|Waiter, the menu please.
菜单上有什么？|Càidān shang yǒu shénme?|What's on the menu?
这个菜单是中文的。|Zhège càidān shì Zhōngwén de.|This menu is in Chinese.''')
add('电话','''我给妈妈打电话。|Wǒ gěi māma dǎ diànhuà.|I'm calling my mom.
你的电话号码是多少？|Nǐ de diànhuà hàomǎ shì duōshao?|What's your phone number?
有你的电话！|Yǒu nǐ de diànhuà!|There's a call for you!''')
add('电脑','''我用电脑学习。|Wǒ yòng diànnǎo xuéxí.|I study on the computer.
这台电脑很新。|Zhè tái diànnǎo hěn xīn.|This computer is new.
我的电脑坏了。|Wǒ de diànnǎo huài le.|My computer is broken.''')
add('颜色','''你喜欢什么颜色？|Nǐ xǐhuan shénme yánsè?|What colour do you like?
这个颜色很好看。|Zhège yánsè hěn hǎokàn.|This colour looks nice.
有别的颜色吗？|Yǒu bié de yánsè ma?|Do you have other colours?''')
add('白色','''我要白色的。|Wǒ yào báisè de.|I want the white one.
雪是白色的。|Xuě shì báisè de.|Snow is white.
他穿白色的衣服。|Tā chuān báisè de yīfu.|He's wearing white clothes.''')
add('红色','''中国人喜欢红色。|Zhōngguó rén xǐhuan hóngsè.|Chinese people like red.
红色的苹果很甜。|Hóngsè de píngguǒ hěn tián.|Red apples are sweet.
我的书包是红色的。|Wǒ de shūbāo shì hóngsè de.|My schoolbag is red.''')
add('鞋','''这双鞋多少钱？|Zhè shuāng xié duōshao qián?|How much are these shoes?
请换鞋。|Qǐng huàn xié.|Please change your shoes.
我的鞋很舒服。|Wǒ de xié hěn shūfu.|My shoes are comfortable.''')
add('运动鞋','''我买了一双运动鞋。|Wǒ mǎile yì shuāng yùndòngxié.|I bought a pair of sneakers.
跑步要穿运动鞋。|Pǎobù yào chuān yùndòngxié.|Wear sneakers to run.
你的运动鞋很好看。|Nǐ de yùndòngxié hěn hǎokàn.|Your sneakers look nice.''')
add('足球','''我们去踢足球吧。|Wǒmen qù tī zúqiú ba.|Let's go play football.
我喜欢看足球比赛。|Wǒ xǐhuan kàn zúqiú bǐsài.|I like watching football matches.
摩洛哥足球很厉害！|Móluògē zúqiú hěn lìhai!|Moroccan football is amazing!''')
add('羽毛球','''你会打羽毛球吗？|Nǐ huì dǎ yǔmáoqiú ma?|Can you play badminton?
我们下午打羽毛球。|Wǒmen xiàwǔ dǎ yǔmáoqiú.|We play badminton in the afternoon.
羽毛球在中国很流行。|Yǔmáoqiú zài Zhōngguó hěn liúxíng.|Badminton is popular in China.''')
add('肉','''我不吃猪肉。|Wǒ bù chī zhūròu.|I don't eat pork.
这个肉很好吃。|Zhège ròu hěn hǎochī.|This meat is tasty.
你要牛肉还是鸡肉？|Nǐ yào niúròu háishi jīròu?|Beef or chicken?''')
add('鸡肉','''我喜欢吃鸡肉。|Wǒ xǐhuan chī jīròu.|I like chicken.
请给我一份鸡肉饭。|Qǐng gěi wǒ yí fèn jīròu fàn.|One chicken rice, please.
鸡肉比牛肉便宜。|Jīròu bǐ niúròu piányi.|Chicken is cheaper than beef.''')
add('面条儿','''我想吃面条儿。|Wǒ xiǎng chī miàntiáor.|I want to eat noodles.
这儿的面条儿很好吃。|Zhèr de miàntiáor hěn hǎochī.|The noodles here are good.
生日吃面条儿。|Shēngrì chī miàntiáor.|People eat noodles on birthdays.''')
add('现金','''你有现金吗？|Nǐ yǒu xiànjīn ma?|Do you have cash?
我没带现金。|Wǒ méi dài xiànjīn.|I didn't bring cash.
在中国很少用现金。|Zài Zhōngguó hěn shǎo yòng xiànjīn.|People rarely use cash in China.''')
add('服务员','''服务员，买单！|Fúwùyuán, mǎidān!|Waiter, the bill!
服务员很热情。|Fúwùyuán hěn rèqíng.|The waiter is very friendly.
我叫一下服务员。|Wǒ jiào yíxià fúwùyuán.|I'll call the waiter.''')
add('演员','''她是一个演员。|Tā shì yí gè yǎnyuán.|She is an actress.
你喜欢哪个演员？|Nǐ xǐhuan nǎge yǎnyuán?|Which actor do you like?
这个演员很有名。|Zhège yǎnyuán hěn yǒumíng.|This actor is famous.''')
