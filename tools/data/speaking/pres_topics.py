"""The teacher's 10 presentation topics (Speaking exam, presentation option, 28 Dec 2026) → data_S.json BANK.PRES.
Each topic: [title zh, pinyin, English, outline (zh questions), model talk [[zh, pinyin, en]], helps{}].
The model talks are our own, written with words from the speaking lessons. Run: python tools/data/speaking/pres_topics.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
L = lambda *x: list(x)
T = []
def topic(zh, py, en, lessons, outline, model, words, frames, tip):
    T.append([zh, py, en, [o[0] for o in outline], model, {'ls': lessons, 'ol': outline, 'w': words, 'f': frames, 'tip': tip}])

topic('自我介绍', 'Zìwǒ jièshào', 'Introducing myself', 'Lessons 1 & 2 · personal information',
 [L('我叫什么名字？我是哪国人？', 'Wǒ jiào shénme míngzi? Wǒ shì nǎ guó rén?', 'My name? My country?'), L('我今年多大？', 'Wǒ jīnnián duō dà?', 'How old am I?'),
  L('我是学生还是老师？', 'Wǒ shì xuésheng háishi lǎoshī?', 'Am I a student or a teacher?'), L('我喜欢什么？', 'Wǒ xǐhuan shénme?', 'What do I like?'),
  L('我会说什么语言？', 'Wǒ huì shuō shénme yǔyán?', 'What languages can I speak?')],
 [L('大家好！', 'Dàjiā hǎo!', 'Hello everyone!'), L('我叫阿明，我是摩洛哥人。', 'Wǒ jiào Āmíng, wǒ shì Móluògē rén.', 'My name is Amin, I am Moroccan.'),
  L('我今年十九岁。', 'Wǒ jīnnián shíjiǔ suì.', 'I am nineteen this year.'), L('我是学生，不是老师。', 'Wǒ shì xuésheng, bú shì lǎoshī.', 'I am a student, not a teacher.'),
  L('我在南昌学习汉语。', 'Wǒ zài Nánchāng xuéxí Hànyǔ.', 'I study Chinese in Nanchang.'), L('我喜欢喝茶，也喜欢踢足球。', 'Wǒ xǐhuan hē chá, yě xǐhuan tī zúqiú.', 'I like drinking tea, and I also like playing football.'),
  L('我会说阿拉伯语、法语和英语。', 'Wǒ huì shuō Ālābóyǔ, Fǎyǔ hé Yīngyǔ.', 'I can speak Arabic, French and English.'), L('现在我也会说一点儿汉语。', 'Xiànzài wǒ yě huì shuō yìdiǎnr Hànyǔ.', 'Now I can also speak a little Chinese.'),
  L('很高兴认识大家！谢谢大家！', 'Hěn gāoxìng rènshi dàjiā! Xièxie dàjiā!', 'Nice to meet you all! Thank you!')],
 [L('名字', 'míngzi', 'name'), L('国', 'guó', 'country'), L('人', 'rén', 'person'), L('今年', 'jīnnián', 'this year'), L('岁', 'suì', 'years old'), L('学生', 'xuésheng', 'student'),
  L('老师', 'lǎoshī', 'teacher'), L('喜欢', 'xǐhuan', 'to like'), L('会', 'huì', 'can (a skill)'), L('说', 'shuō', 'to speak'), L('汉语', 'Hànyǔ', 'Chinese'), L('英语', 'Yīngyǔ', 'English'),
  L('法语', 'Fǎyǔ', 'French'), L('阿拉伯语', 'Ālābóyǔ', 'Arabic'), L('俄语', 'Éyǔ', 'Russian'), L('认识', 'rènshi', 'to get to know')],
 [L('我叫＿＿。', 'Wǒ jiào ＿＿.', 'My name is ＿＿.'), L('我是＿＿人。', 'Wǒ shì ＿＿ rén.', 'I am from ＿＿.'), L('我今年＿＿岁。', 'Wǒ jīnnián ＿＿ suì.', 'I am ＿＿ years old.'),
  L('我喜欢＿＿，也喜欢＿＿。', 'Wǒ xǐhuan ＿＿, yě xǐhuan ＿＿.', 'I like ＿＿, and I also like ＿＿.'), L('我会说＿＿和＿＿。', 'Wǒ huì shuō ＿＿ hé ＿＿.', 'I can speak ＿＿ and ＿＿.')],
 'Countries: 摩洛哥 Móluògē · 埃及 Āijí · 阿尔及利亚 Ā\'ěrjílìyà · 突尼斯 Tūnísī · 俄罗斯 Éluósī · 法国 Fǎguó · 美国 Měiguó · 韩国 Hánguó · 泰国 Tàiguó · 巴基斯坦 Bājīsītǎn. Say ages with 岁: 十八岁, 二十岁.')

topic('我的家', 'Wǒ de jiā', 'My family', 'Lessons 1 & 2 · family members, age, jobs',
 [L('我家有几口人？', 'Wǒ jiā yǒu jǐ kǒu rén?', 'How many people are in my family?'), L('我爸爸、妈妈叫什么名字？', 'Wǒ bàba, māma jiào shénme míngzi?', "My father's and mother's names?"),
  L('他们多大了？', 'Tāmen duō dà le?', 'How old are they?'), L('他们做什么工作？', 'Tāmen zuò shénme gōngzuò?', 'What jobs do they do?'),
  L('我喜欢和家人一起做什么？', 'Wǒ xǐhuan hé jiārén yìqǐ zuò shénme?', 'What do I like to do with my family?')],
 [L('大家好！今天我介绍一下我的家。', 'Dàjiā hǎo! Jīntiān wǒ jièshào yíxià wǒ de jiā.', 'Hello everyone! Today I will introduce my family.'),
  L('我家有五口人：爸爸、妈妈、哥哥、妹妹和我。', 'Wǒ jiā yǒu wǔ kǒu rén: bàba, māma, gēge, mèimei hé wǒ.', 'There are five people in my family: dad, mum, my older brother, my younger sister and me.'),
  L('我爸爸叫卡里姆，他今年五十岁。', 'Wǒ bàba jiào Kǎlǐmǔ, tā jīnnián wǔshí suì.', 'My dad is called Karim, he is fifty this year.'),
  L('他是医生，在医院工作。', 'Tā shì yīshēng, zài yīyuàn gōngzuò.', 'He is a doctor; he works in a hospital.'),
  L('我妈妈叫法蒂玛，她今年四十五岁。', 'Wǒ māma jiào Fǎdìmǎ, tā jīnnián sìshíwǔ suì.', 'My mum is called Fatima, she is forty-five this year.'),
  L('她是老师，在学校工作。', 'Tā shì lǎoshī, zài xuéxiào gōngzuò.', 'She is a teacher; she works at a school.'),
  L('我哥哥二十三岁，他在公司工作。', 'Wǒ gēge èrshísān suì, tā zài gōngsī gōngzuò.', 'My older brother is twenty-three; he works in a company.'),
  L('周末我喜欢和家人一起吃饭、看电视。', 'Zhōumò wǒ xǐhuan hé jiārén yìqǐ chī fàn, kàn diànshì.', 'At the weekend I like eating and watching TV with my family.'),
  L('我爱我的家！谢谢大家！', 'Wǒ ài wǒ de jiā! Xièxie dàjiā!', 'I love my family! Thank you!')],
 [L('家', 'jiā', 'family; home'), L('口', 'kǒu', '(measure word for family members)'), L('爸爸', 'bàba', 'dad'), L('妈妈', 'māma', 'mum'), L('哥哥', 'gēge', 'older brother'),
  L('姐姐', 'jiějie', 'older sister'), L('弟弟', 'dìdi', 'younger brother'), L('妹妹', 'mèimei', 'younger sister'), L('工作', 'gōngzuò', 'to work; job'), L('医生', 'yīshēng', 'doctor'),
  L('医院', 'yīyuàn', 'hospital'), L('公司', 'gōngsī', 'company'), L('司机', 'sījī', 'driver'), L('一起', 'yìqǐ', 'together'), L('家人', 'jiārén', 'family members')],
 [L('我家有＿＿口人。', 'Wǒ jiā yǒu ＿＿ kǒu rén.', 'There are ＿＿ people in my family.'), L('我爸爸叫＿＿，他今年＿＿岁。', 'Wǒ bàba jiào ＿＿, tā jīnnián ＿＿ suì.', 'My dad is called ＿＿, he is ＿＿.'),
  L('他是＿＿，在＿＿工作。', 'Tā shì ＿＿, zài ＿＿ gōngzuò.', 'He is a ＿＿; he works at/in ＿＿.'), L('我喜欢和家人一起＿＿。', 'Wǒ xǐhuan hé jiārén yìqǐ ＿＿.', 'I like ＿＿ with my family.')],
 'Count people with 口 (我家有四口人), not 个. Use 两 for two: 两个哥哥. If a parent does not work, say 我妈妈在家工作 or 我妈妈不工作.')

topic('我的学校和汉语课', 'Wǒ de xuéxiào hé Hànyǔ kè', 'My school and Chinese lessons', 'Lessons 1 & 3 · study, campus life',
 [L('我在哪个学校学习？', 'Wǒ zài nǎge xuéxiào xuéxí?', 'Which school do I study at?'), L('我学习什么？', 'Wǒ xuéxí shénme?', 'What do I study?'),
  L('我的汉语老师是谁？', 'Wǒ de Hànyǔ lǎoshī shì shéi?', 'Who is my Chinese teacher?'), L('我喜欢汉语课吗？', 'Wǒ xǐhuan Hànyǔ kè ma?', 'Do I like Chinese lessons?'),
  L('我会写多少个汉字？', 'Wǒ huì xiě duōshao ge Hànzì?', 'How many characters can I write?')],
 [L('大家好！我在江西财经大学学习。', 'Dàjiā hǎo! Wǒ zài Jiāngxī Cáijīng Dàxué xuéxí.', 'Hello everyone! I study at Jiangxi University of Finance and Economics.'),
  L('我们的学校很大，也很漂亮。', 'Wǒmen de xuéxiào hěn dà, yě hěn piàoliang.', 'Our school is big and also very beautiful.'),
  L('我在这儿学习汉语。', 'Wǒ zài zhèr xuéxí Hànyǔ.', 'I study Chinese here.'),
  L('我们有听力课、口语课、阅读课和综合课。', 'Wǒmen yǒu tīnglì kè, kǒuyǔ kè, yuèdú kè hé zōnghé kè.', 'We have listening, speaking, reading and comprehensive classes.'),
  L('我的口语老师姓王，她是中国人。', 'Wǒ de kǒuyǔ lǎoshī xìng Wáng, tā shì Zhōngguó rén.', 'My speaking teacher is surnamed Wang; she is Chinese.'),
  L('王老师很好，我们都喜欢她。', 'Wáng lǎoshī hěn hǎo, wǒmen dōu xǐhuan tā.', 'Teacher Wang is very nice; we all like her.'),
  L('我很喜欢汉语课，汉语很有意思。', 'Wǒ hěn xǐhuan Hànyǔ kè, Hànyǔ hěn yǒu yìsi.', 'I really like Chinese class; Chinese is very interesting.'),
  L('汉字有点儿难，但是我每天都写。', 'Hànzì yǒudiǎnr nán, dànshì wǒ měitiān dōu xiě.', 'Characters are a bit difficult, but I write them every day.'),
  L('现在我会写一百多个汉字。谢谢大家！', 'Xiànzài wǒ huì xiě yìbǎi duō ge Hànzì. Xièxie dàjiā!', 'Now I can write more than a hundred characters. Thank you!')],
 [L('学校', 'xuéxiào', 'school'), L('大学', 'dàxué', 'university'), L('学习', 'xuéxí', 'to study'), L('汉语', 'Hànyǔ', 'Chinese'), L('课', 'kè', 'class; lesson'),
  L('听力', 'tīnglì', 'listening'), L('口语', 'kǒuyǔ', 'speaking'), L('阅读', 'yuèdú', 'reading'), L('汉字', 'Hànzì', 'Chinese character'), L('写', 'xiě', 'to write'),
  L('难', 'nán', 'difficult'), L('有意思', 'yǒu yìsi', 'interesting'), L('每天', 'měitiān', 'every day'), L('姓', 'xìng', 'to be surnamed'), L('漂亮', 'piàoliang', 'beautiful')],
 [L('我在＿＿学习＿＿。', 'Wǒ zài ＿＿ xuéxí ＿＿.', 'I study ＿＿ at ＿＿.'), L('我的汉语老师姓＿＿。', 'Wǒ de Hànyǔ lǎoshī xìng ＿＿.', 'My Chinese teacher is surnamed ＿＿.'),
  L('我很喜欢＿＿课，因为＿＿。', 'Wǒ hěn xǐhuan ＿＿ kè, yīnwèi ＿＿.', 'I really like ＿＿ class, because ＿＿.'), L('我会写＿＿个汉字。', 'Wǒ huì xiě ＿＿ ge Hànzì.', 'I can write ＿＿ characters.')],
 'Use your real teachers\' names (张老师, 李老师 …). 一百多 = more than 100; 五十多 = more than 50.')

topic('我的一天', 'Wǒ de yì tiān', 'My day', 'Lessons 4 & 7 · meals, time, daily life',
 [L('我早上几点起床？', 'Wǒ zǎoshang jǐ diǎn qǐchuáng?', 'What time do I get up?'), L('我几点吃早饭、午饭和晚饭？', 'Wǒ jǐ diǎn chī zǎofàn, wǔfàn hé wǎnfàn?', 'When do I eat breakfast, lunch and dinner?'),
  L('我什么时候去上课？', 'Wǒ shénme shíhou qù shàng kè?', 'When do I go to class?'), L('下午和晚上我做什么？', 'Xiàwǔ hé wǎnshang wǒ zuò shénme?', 'What do I do in the afternoon and evening?'),
  L('我几点睡觉？', 'Wǒ jǐ diǎn shuìjiào?', 'What time do I go to bed?')],
 [L('大家好！我说一下我的一天。', 'Dàjiā hǎo! Wǒ shuō yíxià wǒ de yì tiān.', "Hello everyone! Let me talk about my day."),
  L('我每天早上七点起床。', 'Wǒ měitiān zǎoshang qī diǎn qǐchuáng.', 'Every day I get up at seven.'),
  L('七点半我吃早饭，我常常吃包子，喝牛奶。', 'Qī diǎn bàn wǒ chī zǎofàn, wǒ chángcháng chī bāozi, hē niúnǎi.', 'At half past seven I have breakfast; I often eat steamed buns and drink milk.'),
  L('八点我去上课，十二点下课。', 'Bā diǎn wǒ qù shàng kè, shí\'èr diǎn xià kè.', 'At eight I go to class; class ends at twelve.'),
  L('十二点十分，我和朋友去食堂吃午饭。', 'Shí\'èr diǎn shí fēn, wǒ hé péngyou qù shítáng chī wǔfàn.', 'At ten past twelve, my friends and I go to the canteen for lunch.'),
  L('下午我在宿舍学习汉语，写汉字。', 'Xiàwǔ wǒ zài sùshè xuéxí Hànyǔ, xiě Hànzì.', 'In the afternoon I study Chinese and write characters in my dorm.'),
  L('晚上六点我吃晚饭，然后去跑步。', 'Wǎnshang liù diǎn wǒ chī wǎnfàn, ránhòu qù pǎobù.', 'At six in the evening I have dinner, then I go running.'),
  L('我十一点睡觉。', 'Wǒ shíyī diǎn shuìjiào.', 'I go to bed at eleven.'),
  L('这就是我的一天。谢谢大家！', 'Zhè jiù shì wǒ de yì tiān. Xièxie dàjiā!', 'That is my day. Thank you!')],
 [L('早上', 'zǎoshang', 'morning'), L('中午', 'zhōngwǔ', 'noon'), L('下午', 'xiàwǔ', 'afternoon'), L('晚上', 'wǎnshang', 'evening'), L('点', 'diǎn', "o'clock"), L('半', 'bàn', 'half'),
  L('分', 'fēn', 'minute'), L('起床', 'qǐchuáng', 'to get up'), L('早饭', 'zǎofàn', 'breakfast'), L('午饭', 'wǔfàn', 'lunch'), L('晚饭', 'wǎnfàn', 'dinner'),
  L('上课', 'shàng kè', 'to go to class'), L('下课', 'xià kè', 'class ends'), L('食堂', 'shítáng', 'canteen'), L('宿舍', 'sùshè', 'dormitory'), L('睡觉', 'shuìjiào', 'to sleep')],
 [L('我＿＿点起床。', 'Wǒ ＿＿ diǎn qǐchuáng.', 'I get up at ＿＿.'), L('＿＿点我吃＿＿。', '＿＿ diǎn wǒ chī ＿＿.', 'At ＿＿ I eat ＿＿.'),
  L('下午我在＿＿＿＿。', 'Xiàwǔ wǒ zài ＿＿ ＿＿.', 'In the afternoon I ＿＿ at ＿＿.'), L('我＿＿点睡觉。', 'Wǒ ＿＿ diǎn shuìjiào.', 'I go to bed at ＿＿.')],
 'Time goes BEFORE the verb: 我七点起床 (not 我起床七点). Use 然后 (ránhòu, then) to link the steps of your day.')

topic('我喜欢的食物', 'Wǒ xǐhuan de shíwù', 'My favourite foods', 'Lessons 4 & 10 · food, drinks, eating out',
 [L('我喜欢吃什么？', 'Wǒ xǐhuan chī shénme?', 'What do I like to eat?'), L('我喜欢喝什么？', 'Wǒ xǐhuan hē shénme?', 'What do I like to drink?'),
  L('我早上、中午和晚上吃什么？', 'Wǒ zǎoshang, zhōngwǔ hé wǎnshang chī shénme?', 'What do I eat in the morning, at noon and in the evening?'),
  L('我喜欢中国菜吗？', 'Wǒ xǐhuan Zhōngguó cài ma?', 'Do I like Chinese food?'), L('我会做什么菜？', 'Wǒ huì zuò shénme cài?', 'What dish can I cook?')],
 [L('大家好！我很喜欢吃东西。', 'Dàjiā hǎo! Wǒ hěn xǐhuan chī dōngxi.', 'Hello everyone! I really like eating.'),
  L('我最喜欢吃米饭和鸡肉。', 'Wǒ zuì xǐhuan chī mǐfàn hé jīròu.', 'I like rice and chicken best.'),
  L('我喜欢喝茶，不喜欢喝咖啡。', 'Wǒ xǐhuan hē chá, bù xǐhuan hē kāfēi.', "I like tea; I don't like coffee."),
  L('早上我吃面包和鸡蛋，中午吃米饭，晚上吃面条。', 'Zǎoshang wǒ chī miànbāo hé jīdàn, zhōngwǔ chī mǐfàn, wǎnshang chī miàntiáo.', 'In the morning I eat bread and eggs, at noon rice, and in the evening noodles.'),
  L('我很喜欢中国菜，中国菜很好吃。', 'Wǒ hěn xǐhuan Zhōngguó cài, Zhōngguó cài hěn hǎochī.', 'I really like Chinese food; Chinese food is delicious.'),
  L('可是有的菜太辣了。', 'Kěshì yǒude cài tài là le.', 'But some dishes are too spicy.'),
  L('我会做摩洛哥菜，我做的塔吉锅很好吃！', 'Wǒ huì zuò Móluògē cài, wǒ zuò de tǎjíguō hěn hǎochī!', 'I can cook Moroccan food; the tagine I make is delicious!'),
  L('欢迎大家来吃！谢谢大家！', 'Huānyíng dàjiā lái chī! Xièxie dàjiā!', 'You are all welcome to come and eat! Thank you!')],
 [L('吃', 'chī', 'to eat'), L('喝', 'hē', 'to drink'), L('米饭', 'mǐfàn', 'rice'), L('面条', 'miàntiáo', 'noodles'), L('面包', 'miànbāo', 'bread'), L('鸡蛋', 'jīdàn', 'egg'),
  L('鸡肉', 'jīròu', 'chicken'), L('牛肉', 'niúròu', 'beef'), L('茶', 'chá', 'tea'), L('咖啡', 'kāfēi', 'coffee'), L('牛奶', 'niúnǎi', 'milk'), L('菜', 'cài', 'dish; food'),
  L('好吃', 'hǎochī', 'delicious'), L('辣', 'là', 'spicy'), L('做', 'zuò', 'to make; to cook'), L('最', 'zuì', 'most')],
 [L('我最喜欢吃＿＿。', 'Wǒ zuì xǐhuan chī ＿＿.', 'I like eating ＿＿ best.'), L('我喜欢喝＿＿，不喜欢喝＿＿。', 'Wǒ xǐhuan hē ＿＿, bù xǐhuan hē ＿＿.', "I like ＿＿, I don't like ＿＿."),
  L('早上我吃＿＿，中午吃＿＿。', 'Zǎoshang wǒ chī ＿＿, zhōngwǔ chī ＿＿.', 'In the morning I eat ＿＿, at noon ＿＿.'), L('我会做＿＿。', 'Wǒ huì zuò ＿＿.', 'I can cook ＿＿.')],
 'Muslim students: 清真 (qīngzhēn) = halal. 我不吃猪肉 (Wǒ bù chī zhūròu) = I don\'t eat pork. Dishes: 饺子 jiǎozi, 炒饭 chǎofàn, 火锅 huǒguō.')

topic('我买水果', 'Wǒ mǎi shuǐguǒ', 'Buying fruit', 'Lessons 5 & 6 · names of things, prices, amounts, shopping',
 [L('我喜欢什么水果？', 'Wǒ xǐhuan shénme shuǐguǒ?', 'What fruit do I like?'), L('我常常买什么水果？', 'Wǒ chángcháng mǎi shénme shuǐguǒ?', 'What fruit do I often buy?'),
  L('苹果、香蕉、橙子多少钱一斤？', 'Píngguǒ, xiāngjiāo, chéngzi duōshao qián yì jīn?', 'How much are apples, bananas and oranges per jin?'),
  L('我买了几个苹果？', 'Wǒ mǎile jǐ ge píngguǒ?', 'How many apples did I buy?'), L('我喜欢在哪儿买水果？', 'Wǒ xǐhuan zài nǎr mǎi shuǐguǒ?', 'Where do I like to buy fruit?')],
 [L('大家好！我很喜欢吃水果。', 'Dàjiā hǎo! Wǒ hěn xǐhuan chī shuǐguǒ.', 'Hello everyone! I really like fruit.'),
  L('我最喜欢吃苹果和香蕉。', 'Wǒ zuì xǐhuan chī píngguǒ hé xiāngjiāo.', 'I like apples and bananas best.'),
  L('我常常去学校里的水果店买水果。', 'Wǒ chángcháng qù xuéxiào li de shuǐguǒ diàn mǎi shuǐguǒ.', 'I often buy fruit at the fruit shop in our school.'),
  L('那儿的水果很新鲜，也不贵。', 'Nàr de shuǐguǒ hěn xīnxiān, yě bú guì.', 'The fruit there is fresh and not expensive.'),
  L('苹果五块钱一斤，香蕉四块钱一斤，橙子六块钱一斤。', 'Píngguǒ wǔ kuài qián yì jīn, xiāngjiāo sì kuài qián yì jīn, chéngzi liù kuài qián yì jīn.', 'Apples are 5 yuan a jin, bananas 4 yuan a jin, oranges 6 yuan a jin.'),
  L('昨天我买了六个苹果和两斤香蕉。', 'Zuótiān wǒ mǎile liù ge píngguǒ hé liǎng jīn xiāngjiāo.', 'Yesterday I bought six apples and two jin of bananas.'),
  L('一共二十三块钱。', 'Yígòng èrshísān kuài qián.', 'It was 23 yuan altogether.'),
  L('我问老板：“可以便宜一点儿吗？”老板说：“好，二十块吧！”', 'Wǒ wèn lǎobǎn: “Kěyǐ piányi yìdiǎnr ma?” Lǎobǎn shuō: “Hǎo, èrshí kuài ba!”', 'I asked the owner, "Can it be a bit cheaper?" He said, "OK, 20 yuan!"'),
  L('谢谢大家！', 'Xièxie dàjiā!', 'Thank you!')],
 [L('水果', 'shuǐguǒ', 'fruit'), L('苹果', 'píngguǒ', 'apple'), L('香蕉', 'xiāngjiāo', 'banana'), L('橙子', 'chéngzi', 'orange'), L('葡萄', 'pútao', 'grapes'), L('西瓜', 'xīguā', 'watermelon'),
  L('买', 'mǎi', 'to buy'), L('多少钱', 'duōshao qián', 'how much (money)'), L('块', 'kuài', 'yuan (spoken)'), L('斤', 'jīn', 'jin (500 g)'), L('个', 'gè', '(measure word)'),
  L('一共', 'yígòng', 'altogether'), L('贵', 'guì', 'expensive'), L('便宜', 'piányi', 'cheap'), L('新鲜', 'xīnxiān', 'fresh'), L('老板', 'lǎobǎn', 'shop owner')],
 [L('＿＿多少钱一斤？', '＿＿ duōshao qián yì jīn?', 'How much is ＿＿ per jin?'), L('＿＿块钱一斤。', '＿＿ kuài qián yì jīn.', '＿＿ yuan per jin.'),
  L('我买了＿＿个／斤＿＿。', 'Wǒ mǎile ＿＿ ge / jīn ＿＿.', 'I bought ＿＿ (pieces / jin of) ＿＿.'), L('一共＿＿块钱。', 'Yígòng ＿＿ kuài qián.', '＿＿ yuan altogether.')],
 'Two jin = 两斤 (liǎng jīn), never 二斤. Prices: 五块 (5), 五块五 (5.5). Make your numbers add up — the teacher may check!')

topic('我的周末计划', 'Wǒ de zhōumò jìhuà', 'My weekend plan', 'Lessons 7 & 10 · dates, time, free-time activities, invitations',
 [L('星期六和星期天我做什么？', 'Xīngqīliù hé xīngqītiān wǒ zuò shénme?', 'What do I do on Saturday and Sunday?'), L('我什么时候有时间？', 'Wǒ shénme shíhou yǒu shíjiān?', 'When am I free?'),
  L('我想去哪儿？', 'Wǒ xiǎng qù nǎr?', 'Where do I want to go?'), L('我想和谁一起去？', 'Wǒ xiǎng hé shéi yìqǐ qù?', 'Who do I want to go with?'),
  L('我想吃什么？', 'Wǒ xiǎng chī shénme?', 'What do I want to eat?')],
 [L('大家好！我说一下我的周末计划。', 'Dàjiā hǎo! Wǒ shuō yíxià wǒ de zhōumò jìhuà.', 'Hello everyone! Let me tell you my weekend plan.'),
  L('星期六上午，我在宿舍休息，洗衣服。', 'Xīngqīliù shàngwǔ, wǒ zài sùshè xiūxi, xǐ yīfu.', 'On Saturday morning I rest in my dorm and wash clothes.'),
  L('星期六下午我有时间，我想去八一广场看看。', 'Xīngqīliù xiàwǔ wǒ yǒu shíjiān, wǒ xiǎng qù Bāyī Guǎngchǎng kànkan.', 'On Saturday afternoon I am free; I want to go and see Bayi Square.'),
  L('我想和我的朋友大卫一起去。', 'Wǒ xiǎng hé wǒ de péngyou Dàwèi yìqǐ qù.', 'I want to go with my friend David.'),
  L('我问他：“星期六下午你有时间吗？我们一起去吧！”', 'Wǒ wèn tā: “Xīngqīliù xiàwǔ nǐ yǒu shíjiān ma? Wǒmen yìqǐ qù ba!”', 'I ask him, "Are you free on Saturday afternoon? Let\'s go together!"'),
  L('晚上我们想去饭馆吃火锅。', 'Wǎnshang wǒmen xiǎng qù fànguǎn chī huǒguō.', 'In the evening we want to eat hotpot at a restaurant.'),
  L('星期天我想在宿舍看电影，学习汉语。', 'Xīngqītiān wǒ xiǎng zài sùshè kàn diànyǐng, xuéxí Hànyǔ.', 'On Sunday I want to watch a film and study Chinese in my dorm.'),
  L('这就是我的周末计划。谢谢大家！', 'Zhè jiù shì wǒ de zhōumò jìhuà. Xièxie dàjiā!', 'That is my weekend plan. Thank you!')],
 [L('周末', 'zhōumò', 'weekend'), L('星期六', 'xīngqīliù', 'Saturday'), L('星期天', 'xīngqītiān', 'Sunday'), L('上午', 'shàngwǔ', 'morning'), L('下午', 'xiàwǔ', 'afternoon'),
  L('有时间', 'yǒu shíjiān', 'to be free'), L('想', 'xiǎng', 'to want to'), L('一起', 'yìqǐ', 'together'), L('朋友', 'péngyou', 'friend'), L('休息', 'xiūxi', 'to rest'),
  L('饭馆', 'fànguǎn', 'restaurant'), L('电影', 'diànyǐng', 'film'), L('火锅', 'huǒguō', 'hotpot'), L('吧', 'ba', "(let's …)"), L('计划', 'jìhuà', 'plan')],
 [L('星期六＿＿，我想＿＿。', 'Xīngqīliù ＿＿, wǒ xiǎng ＿＿.', 'On Saturday ＿＿, I want to ＿＿.'), L('我想和＿＿一起去＿＿。', 'Wǒ xiǎng hé ＿＿ yìqǐ qù ＿＿.', 'I want to go to ＿＿ with ＿＿.'),
  L('＿＿你有时间吗？', '＿＿ nǐ yǒu shíjiān ma?', 'Are you free ＿＿?'), L('我们一起去＿＿吧！', 'Wǒmen yìqǐ qù ＿＿ ba!', "Let's go to ＿＿ together!")],
 'Places in Nanchang: 八一广场 Bāyī Guǎngchǎng · 滕王阁 Téngwáng Gé · 秋水广场 Qiūshuǐ Guǎngchǎng · 万达广场 Wàndá Guǎngchǎng. Invite with …吧！ and ask with 有时间吗？')

topic('我的一次旅行', 'Wǒ de yí cì lǚxíng', 'One of my trips', 'Lessons 7 & 8 · how, when and where to travel',
 [L('我想去哪个城市？', 'Wǒ xiǎng qù nǎge chéngshì?', 'Which city do I want to go to?'), L('我怎么去？', 'Wǒ zěnme qù?', 'How do I get there?'),
  L('我什么时候出发？', 'Wǒ shénme shíhou chūfā?', 'When do I leave?'), L('我几点上飞机？', 'Wǒ jǐ diǎn shàng fēijī?', 'What time do I get on the plane?'),
  L('我想和谁一起去？', 'Wǒ xiǎng hé shéi yìqǐ qù?', 'Who do I want to go with?')],
 [L('大家好！下个月我想去北京旅行。', 'Dàjiā hǎo! Xià ge yuè wǒ xiǎng qù Běijīng lǚxíng.', 'Hello everyone! Next month I want to travel to Beijing.'),
  L('北京是中国的首都，很有名。', 'Běijīng shì Zhōngguó de shǒudū, hěn yǒumíng.', 'Beijing is the capital of China; it is very famous.'),
  L('我想坐飞机去，因为飞机很快。', 'Wǒ xiǎng zuò fēijī qù, yīnwèi fēijī hěn kuài.', 'I want to go by plane, because planes are fast.'),
  L('我一月十号出发。', 'Wǒ yī yuè shí hào chūfā.', 'I leave on 10 January.'),
  L('我早上九点去机场，十一点上飞机。', 'Wǒ zǎoshang jiǔ diǎn qù jīchǎng, shíyī diǎn shàng fēijī.', 'I go to the airport at nine and get on the plane at eleven.'),
  L('下午两点到北京。', 'Xiàwǔ liǎng diǎn dào Běijīng.', 'I arrive in Beijing at two in the afternoon.'),
  L('我想和我的同学一起去。', 'Wǒ xiǎng hé wǒ de tóngxué yìqǐ qù.', 'I want to go with my classmates.'),
  L('我们想去长城，还想吃北京烤鸭。', 'Wǒmen xiǎng qù Chángchéng, hái xiǎng chī Běijīng kǎoyā.', 'We want to go to the Great Wall, and also eat Peking duck.'),
  L('我觉得这次旅行会很有意思！谢谢大家！', 'Wǒ juéde zhè cì lǚxíng huì hěn yǒu yìsi! Xièxie dàjiā!', 'I think this trip will be very interesting! Thank you!')],
 [L('旅行', 'lǚxíng', 'to travel; trip'), L('城市', 'chéngshì', 'city'), L('坐', 'zuò', 'to take (a vehicle)'), L('飞机', 'fēijī', 'plane'), L('火车', 'huǒchē', 'train'),
  L('高铁', 'gāotiě', 'high-speed train'), L('机场', 'jīchǎng', 'airport'), L('出发', 'chūfā', 'to set off'), L('到', 'dào', 'to arrive'), L('月', 'yuè', 'month'),
  L('号', 'hào', 'day (date)'), L('同学', 'tóngxué', 'classmate'), L('有名', 'yǒumíng', 'famous'), L('因为', 'yīnwèi', 'because'), L('觉得', 'juéde', 'to think; to feel')],
 [L('我想去＿＿旅行。', 'Wǒ xiǎng qù ＿＿ lǚxíng.', 'I want to travel to ＿＿.'), L('我坐＿＿去。', 'Wǒ zuò ＿＿ qù.', 'I go by ＿＿.'),
  L('我＿＿月＿＿号出发。', 'Wǒ ＿＿ yuè ＿＿ hào chūfā.', 'I leave on ＿＿ (date).'), L('我＿＿点上飞机，＿＿点到＿＿。', 'Wǒ ＿＿ diǎn shàng fēijī, ＿＿ diǎn dào ＿＿.', 'I board at ＿＿ and arrive in ＿＿ at ＿＿.')],
 'Dates go big → small: 2027年1月10号. Cities: 北京 Běijīng · 上海 Shànghǎi · 广州 Guǎngzhōu · 西安 Xī\'ān · 成都 Chéngdū · 杭州 Hángzhōu.')

topic('我生病的时候', 'Wǒ shēngbìng de shíhou', 'When I am sick', 'Lesson 9 · being ill, seeing a doctor, saying how you feel',
 [L('我什么时候生病了？', 'Wǒ shénme shíhou shēngbìng le?', 'When did I get sick?'), L('我怎么了？', 'Wǒ zěnme le?', "What's wrong with me?"),
  L('我哪儿不舒服？', 'Wǒ nǎr bù shūfu?', 'Where do I feel unwell?'), L('我去医院了吗？', 'Wǒ qù yīyuàn le ma?', 'Did I go to the hospital?'),
  L('家人和朋友怎么帮助我？', 'Jiārén hé péngyou zěnme bāngzhù wǒ?', 'How did family and friends help me?')],
 [L('大家好！上个星期我生病了。', 'Dàjiā hǎo! Shàng ge xīngqī wǒ shēngbìng le.', 'Hello everyone! Last week I got sick.'),
  L('那天天气很冷，我穿的衣服太少了。', 'Nà tiān tiānqì hěn lěng, wǒ chuān de yīfu tài shǎo le.', 'That day it was very cold, and I wore too few clothes.'),
  L('第二天早上，我头疼，也发烧了。', 'Dì-èr tiān zǎoshang, wǒ tóu téng, yě fāshāo le.', 'The next morning I had a headache and a fever.'),
  L('我很不舒服，没去上课。', 'Wǒ hěn bù shūfu, méi qù shàng kè.', "I felt very unwell and didn't go to class."),
  L('我的朋友带我去医院。', 'Wǒ de péngyou dài wǒ qù yīyuàn.', 'My friend took me to the hospital.'),
  L('医生说：“你感冒了，要多喝水，多休息。”', 'Yīshēng shuō: “Nǐ gǎnmào le, yào duō hē shuǐ, duō xiūxi.”', 'The doctor said, "You have a cold. Drink lots of water and rest a lot."'),
  L('妈妈给我打电话，我的同学帮我买药。', 'Māma gěi wǒ dǎ diànhuà, wǒ de tóngxué bāng wǒ mǎi yào.', 'My mum phoned me, and my classmate bought medicine for me.'),
  L('三天以后，我的身体好了。', 'Sān tiān yǐhòu, wǒ de shēntǐ hǎo le.', 'Three days later, I was well again.'),
  L('谢谢大家！', 'Xièxie dàjiā!', 'Thank you!')],
 [L('生病', 'shēngbìng', 'to get sick'), L('怎么了', 'zěnme le', "what's wrong"), L('舒服', 'shūfu', 'comfortable; well'), L('头', 'tóu', 'head'), L('肚子', 'dùzi', 'stomach'),
  L('疼', 'téng', 'to hurt'), L('发烧', 'fāshāo', 'to have a fever'), L('感冒', 'gǎnmào', 'to have a cold'), L('医院', 'yīyuàn', 'hospital'), L('医生', 'yīshēng', 'doctor'),
  L('药', 'yào', 'medicine'), L('休息', 'xiūxi', 'to rest'), L('帮', 'bāng', 'to help'), L('身体', 'shēntǐ', 'body; health'), L('打电话', 'dǎ diànhuà', 'to phone')],
 [L('＿＿我生病了。', '＿＿ wǒ shēngbìng le.', 'I got sick ＿＿.'), L('我＿＿疼。', 'Wǒ ＿＿ téng.', 'My ＿＿ hurts.'),
  L('我去医院了，医生说＿＿。', 'Wǒ qù yīyuàn le, yīshēng shuō ＿＿.', 'I went to the hospital; the doctor said ＿＿.'), L('＿＿帮我＿＿。', '＿＿ bāng wǒ ＿＿.', '＿＿ helped me ＿＿.')],
 'Past events: 了 after the verb (我生病了, 我去医院了). Negative past = 没 + verb (我没去上课), no 了.')

topic('欢迎朋友来我家吃饭', 'Huānyíng péngyou lái wǒ jiā chī fàn', 'Welcome friends to my home for dinner', 'Lessons 4 & 10 · invitations, time, meals',
 [L('我想请谁来我家？', 'Wǒ xiǎng qǐng shéi lái wǒ jiā?', 'Who do I want to invite?'), L('我们什么时候有时间？', 'Wǒmen shénme shíhou yǒu shíjiān?', 'When are we free?'),
  L('我想请朋友吃什么？', 'Wǒ xiǎng qǐng péngyou chī shénme?', 'What do I want my friends to eat?'), L('我家什么好吃？', 'Wǒ jiā shénme hǎochī?', 'What is delicious at my home?'),
  L('我喜欢和朋友一起吃饭吗？', 'Wǒ xǐhuan hé péngyou yìqǐ chī fàn ma?', 'Do I like eating with friends?')],
 [L('大家好！这个星期六，我想请朋友来我家吃饭。', 'Dàjiā hǎo! Zhège xīngqīliù, wǒ xiǎng qǐng péngyou lái wǒ jiā chī fàn.', 'Hello everyone! This Saturday I want to invite friends to my home for dinner.'),
  L('我想请大卫和玛丽，他们是我的好朋友。', 'Wǒ xiǎng qǐng Dàwèi hé Mǎlì, tāmen shì wǒ de hǎo péngyou.', 'I want to invite David and Mary; they are my good friends.'),
  L('我问他们：“星期六晚上你们有时间吗？”', 'Wǒ wèn tāmen: “Xīngqīliù wǎnshang nǐmen yǒu shíjiān ma?”', 'I ask them, "Are you free on Saturday evening?"'),
  L('他们说：“有时间，我们一定去！”', 'Tāmen shuō: “Yǒu shíjiān, wǒmen yídìng qù!”', 'They say, "Yes, we will definitely come!"'),
  L('我们晚上六点吃饭。', 'Wǒmen wǎnshang liù diǎn chī fàn.', 'We will eat at six in the evening.'),
  L('我想做摩洛哥菜，还想买一些水果和饮料。', 'Wǒ xiǎng zuò Móluògē cài, hái xiǎng mǎi yìxiē shuǐguǒ hé yǐnliào.', 'I want to cook Moroccan food, and also buy some fruit and drinks.'),
  L('我家的薄荷茶很好喝。', 'Wǒ jiā de bòhe chá hěn hǎohē.', 'The mint tea at my home is very good.'),
  L('我很喜欢和朋友一起吃饭，因为很快乐。', 'Wǒ hěn xǐhuan hé péngyou yìqǐ chī fàn, yīnwèi hěn kuàilè.', 'I really like eating with friends, because it is a lot of fun.'),
  L('欢迎你们来我家！谢谢大家！', 'Huānyíng nǐmen lái wǒ jiā! Xièxie dàjiā!', 'You are welcome at my home! Thank you!')],
 [L('请', 'qǐng', 'to invite; please'), L('欢迎', 'huānyíng', 'welcome'), L('来', 'lái', 'to come'), L('家', 'jiā', 'home'), L('有时间', 'yǒu shíjiān', 'to be free'),
  L('晚上', 'wǎnshang', 'evening'), L('做菜', 'zuò cài', 'to cook'), L('饮料', 'yǐnliào', 'drink'), L('好吃', 'hǎochī', 'delicious (food)'), L('好喝', 'hǎohē', 'tasty (drink)'),
  L('一起', 'yìqǐ', 'together'), L('一定', 'yídìng', 'surely'), L('快乐', 'kuàilè', 'happy'), L('薄荷茶', 'bòhe chá', 'mint tea'), L('一些', 'yìxiē', 'some')],
 [L('我想请＿＿来我家吃饭。', 'Wǒ xiǎng qǐng ＿＿ lái wǒ jiā chī fàn.', 'I want to invite ＿＿ to my home for dinner.'), L('＿＿你们有时间吗？', '＿＿ nǐmen yǒu shíjiān ma?', 'Are you free ＿＿?'),
  L('我想做＿＿，还想买＿＿。', 'Wǒ xiǎng zuò ＿＿, hái xiǎng mǎi ＿＿.', 'I want to cook ＿＿ and also buy ＿＿.'), L('我家的＿＿很好吃／好喝。', 'Wǒ jiā de ＿＿ hěn hǎochī / hǎohē.', 'The ＿＿ at my home is delicious.')],
 '好吃 is for food, 好喝 for drinks. If you live in the dorm, say 我的宿舍 instead of 我家.')

GEN = {
 'structure': [['开头 Beginning', '大家好！我叫……。今天我说一下……。', 'Dàjiā hǎo! Wǒ jiào …. Jīntiān wǒ shuō yíxià ….', 'Hello everyone! My name is … Today I will talk about …'],
               ['中间 Middle', 'Answer the 5 points of the topic, in order — 1–2 sentences each.', '', 'Use 也, 还, 因为…所以…, 然后 to join sentences.'],
               ['结尾 End', '这就是我的……。谢谢大家！', 'Zhè jiù shì wǒ de …. Xièxie dàjiā!', 'That is my … Thank you everyone!']],
 'links': [['也', 'yě', 'also'], ['还', 'hái', 'also; in addition'], ['和', 'hé', 'and (between nouns)'], ['因为……所以……', 'yīnwèi … suǒyǐ …', 'because … so …'],
           ['可是', 'kěshì', 'but'], ['然后', 'ránhòu', 'then'], ['我觉得', 'wǒ juéde', 'I think'], ['最', 'zuì', 'most']],
 'steps': ['Listen to the model talk 3 times and read along.', 'Copy the sentence patterns and put in YOUR information (name, family, food, city…).',
           'Write your talk: 8–10 short sentences, about 1–2 minutes.', 'Read it aloud with 🎙 Practise and check the score.',
           'Say it with only the 5 outline questions in front of you.', 'Last day: say it twice without notes.'],
 'day': ['Speak slowly and clearly — tones matter more than speed.', 'Look at the teacher, smile, and start with 大家好！', 'If you forget a word, say a simpler sentence and keep going. Don\'t stop.',
         'Use words from our lessons — the teacher wants to hear them.', 'Finish with 谢谢大家！'],
}

if __name__ == '__main__':
    p = os.path.join(ROOT, 'src', 'data', 'data_S.json')
    D = json.load(open(p, encoding='utf-8'))
    D['BANK']['PRES'] = T; D['BANK']['PRESG'] = GEN
    H = os.path.dirname(os.path.abspath(__file__))
    en = open(f'{H}/pres_en.txt', encoding='utf-8').read().split('\n'); ar = open(f'{H}/pres_ar.txt', encoding='utf-8').read().strip().split('\n')
    assert len(en) == len(ar), (len(en), len(ar))
    D['BANK']['PRESAR'] = dict(zip(en, ar))  # English → Arabic for the presentation section
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(T), 'topics written to data_S.json')


# ---------- "Build my talk": the model talk as templates; {slot} = a choice the student makes ----------
def o(s):  # 'zh|py|en; zh|py|en' → options
    return [x.strip().split('|') for x in s.split(';')]
N_ME = o('阿明|Āmíng|Amin;法蒂玛|Fǎdìmǎ|Fatima;优素福|Yōusùfú|Youssef;萨拉|Sàlā|Sara;穆罕默德|Mùhǎnmòdé|Mohammed;阿伊莎|Āyīshā|Aisha;大卫|Dàwèi|David')
CTRY = o('摩洛哥|Móluògē|Moroccan;埃及|Āijí|Egyptian;阿尔及利亚|Ā\'ěrjílìyà|Algerian;突尼斯|Tūnísī|Tunisian;俄罗斯|Éluósī|Russian;巴基斯坦|Bājīsītǎn|Pakistani;泰国|Tàiguó|Thai;法国|Fǎguó|French')
HOBBY = o('喝茶|hē chá|drinking tea;踢足球|tī zúqiú|playing football;看电影|kàn diànyǐng|watching films;听音乐|tīng yīnyuè|listening to music;打篮球|dǎ lánqiú|playing basketball;看书|kàn shū|reading;做饭|zuò fàn|cooking;唱歌|chàng gē|singing')
TIME_AM = o('六点|liù diǎn|6:00;六点半|liù diǎn bàn|6:30;七点|qī diǎn|7:00;七点半|qī diǎn bàn|7:30;八点|bā diǎn|8:00')
JOB = o('医生|yīshēng|a doctor;老师|lǎoshī|a teacher;司机|sījī|a driver;商人|shāngrén|a businessman;工程师|gōngchéngshī|an engineer;警察|jǐngchá|a police officer;护士|hùshi|a nurse')
AGE_P = o('四十五|sìshíwǔ|45;四十八|sìshíbā|48;五十|wǔshí|50;五十五|wǔshíwǔ|55;六十|liùshí|60')
NUM = o('三|sān|3;四|sì|4;五|wǔ|5;六|liù|6;七|qī|7;八|bā|8')
FRUIT = o('苹果|píngguǒ|apples;香蕉|xiāngjiāo|bananas;橙子|chéngzi|oranges;葡萄|pútao|grapes;西瓜|xīguā|watermelon;草莓|cǎoméi|strawberries')
FRIEND = o('我的朋友大卫|wǒ de péngyou Dàwèi|my friend David;我的同学|wǒ de tóngxué|my classmates;我的室友|wǒ de shìyǒu|my roommate;我的中国朋友|wǒ de Zhōngguó péngyou|my Chinese friend')
F = lambda zh, py, en, **s: [zh, py, en, s]
BUILD = [
 [F('大家好！', 'Dàjiā hǎo!', 'Hello everyone!'), F('我叫{n}，我是{c}人。', 'Wǒ jiào {n}, wǒ shì {c} rén.', 'My name is {n}, I am {c}.', n=N_ME, c=CTRY),
  F('我今年{a}岁。', 'Wǒ jīnnián {a} suì.', 'I am {a} this year.', a=o('十八|shíbā|18;十九|shíjiǔ|19;二十|èrshí|20;二十一|èrshíyī|21;二十二|èrshí\'èr|22;二十五|èrshíwǔ|25')),
  F('我是学生，不是老师。', 'Wǒ shì xuésheng, bú shì lǎoshī.', 'I am a student, not a teacher.'), F('我在南昌学习汉语。', 'Wǒ zài Nánchāng xuéxí Hànyǔ.', 'I study Chinese in Nanchang.'),
  F('我喜欢{x}，也喜欢{y}。', 'Wǒ xǐhuan {x}, yě xǐhuan {y}.', 'I like {x}, and I also like {y}.', x=HOBBY, y=HOBBY[1:] + HOBBY[:1]),
  F('我会说{l}。', 'Wǒ huì shuō {l}.', 'I can speak {l}.', l=o('阿拉伯语、法语和英语|Ālābóyǔ, Fǎyǔ hé Yīngyǔ|Arabic, French and English;阿拉伯语和法语|Ālābóyǔ hé Fǎyǔ|Arabic and French;阿拉伯语和英语|Ālābóyǔ hé Yīngyǔ|Arabic and English;俄语和英语|Éyǔ hé Yīngyǔ|Russian and English;乌尔都语和英语|Wū\'ěrdūyǔ hé Yīngyǔ|Urdu and English;法语和英语|Fǎyǔ hé Yīngyǔ|French and English')),
  F('现在我也会说一点儿汉语。', 'Xiànzài wǒ yě huì shuō yìdiǎnr Hànyǔ.', 'Now I can also speak a little Chinese.'), F('很高兴认识大家！谢谢大家！', 'Hěn gāoxìng rènshi dàjiā! Xièxie dàjiā!', 'Nice to meet you all! Thank you!')],
 [F('大家好！今天我介绍一下我的家。', 'Dàjiā hǎo! Jīntiān wǒ jièshào yíxià wǒ de jiā.', 'Hello everyone! Today I will introduce my family.'),
  F('我家有{n}口人。', 'Wǒ jiā yǒu {n} kǒu rén.', 'There are {n} people in my family.', n=o('三|sān|3;四|sì|4;五|wǔ|5;六|liù|6;七|qī|7')),
  F('我有{s}。', 'Wǒ yǒu {s}.', 'I have {s}.', s=o('一个哥哥和一个妹妹|yí ge gēge hé yí ge mèimei|an older brother and a younger sister;两个姐姐|liǎng ge jiějie|two older sisters;一个弟弟|yí ge dìdi|a younger brother;两个哥哥和一个弟弟|liǎng ge gēge hé yí ge dìdi|two older brothers and a younger brother;一个姐姐和两个弟弟|yí ge jiějie hé liǎng ge dìdi|an older sister and two younger brothers')),
  F('我爸爸叫{f}，我妈妈叫{m}。', 'Wǒ bàba jiào {f}, wǒ māma jiào {m}.', 'My dad is called {f}, my mum is called {m}.',
    f=o('卡里姆|Kǎlǐmǔ|Karim;穆罕默德|Mùhǎnmòdé|Mohammed;艾哈迈德|Àihāmàidé|Ahmed;哈桑|Hāsāng|Hassan;阿里|Ālǐ|Ali'), m=o('法蒂玛|Fǎdìmǎ|Fatima;阿伊莎|Āyīshā|Aisha;玛丽亚姆|Mǎlìyàmǔ|Maryam;萨拉|Sàlā|Sara;娜迪亚|Nàdíyà|Nadia')),
  F('我爸爸今年{a}岁，他是{j}。', 'Wǒ bàba jīnnián {a} suì, tā shì {j}.', 'My dad is {a} this year; he is {j}.', a=AGE_P, j=JOB),
  F('我妈妈今年{b}岁，她是{k}。', 'Wǒ māma jīnnián {b} suì, tā shì {k}.', 'My mum is {b} this year; she is {k}.', b=AGE_P, k=JOB[1:] + JOB[:1] + o('家庭主妇|jiātíng zhǔfù|a housewife')),
  F('周末我喜欢和家人一起{x}。', 'Zhōumò wǒ xǐhuan hé jiārén yìqǐ {x}.', 'At the weekend I like {x} with my family.',
    x=o('吃饭、看电视|chī fàn, kàn diànshì|eating and watching TV;去公园|qù gōngyuán|going to the park;喝茶、聊天|hē chá, liáotiān|drinking tea and chatting;做饭|zuò fàn|cooking;去海边|qù hǎibiān|going to the beach')),
  F('我爱我的家！谢谢大家！', 'Wǒ ài wǒ de jiā! Xièxie dàjiā!', 'I love my family! Thank you!')],
 [F('大家好！我在江西财经大学学习。', 'Dàjiā hǎo! Wǒ zài Jiāngxī Cáijīng Dàxué xuéxí.', 'Hello everyone! I study at Jiangxi University of Finance and Economics.'),
  F('我们的学校很大，也很漂亮。', 'Wǒmen de xuéxiào hěn dà, yě hěn piàoliang.', 'Our school is big and also very beautiful.'),
  F('我们有听力课、口语课、阅读课和综合课。', 'Wǒmen yǒu tīnglì kè, kǒuyǔ kè, yuèdú kè hé zōnghé kè.', 'We have listening, speaking, reading and comprehensive classes.'),
  F('我的{k}老师姓{t}。', 'Wǒ de {k} lǎoshī xìng {t}.', 'My {k} teacher is surnamed {t}.', k=o('口语|kǒuyǔ|speaking;听力|tīnglì|listening;阅读|yuèdú|reading;综合|zōnghé|comprehensive'), t=o('王|Wáng|Wang;李|Lǐ|Li;张|Zhāng|Zhang;刘|Liú|Liu;陈|Chén|Chen;杨|Yáng|Yang;黄|Huáng|Huang')),
  F('{t}老师很好，我们都喜欢上{k}课。', '{t} lǎoshī hěn hǎo, wǒmen dōu xǐhuan shàng {k} kè.', 'Teacher {t} is very nice; we all like {k} class.'),
  F('我最喜欢{c}课，因为{r}。', 'Wǒ zuì xǐhuan {c} kè, yīnwèi {r}.', 'I like {c} class best, because {r}.', c=o('口语|kǒuyǔ|speaking;听力|tīnglì|listening;阅读|yuèdú|reading;综合|zōnghé|comprehensive'),
    r=o('很有意思|hěn yǒu yìsi|it is interesting;老师很好|lǎoshī hěn hǎo|the teacher is very nice;我喜欢说汉语|wǒ xǐhuan shuō Hànyǔ|I like speaking Chinese;不太难|bú tài nán|it is not too difficult')),
  F('汉字有点儿难，但是我每天都写。', 'Hànzì yǒudiǎnr nán, dànshì wǒ měitiān dōu xiě.', 'Characters are a bit difficult, but I write them every day.'),
  F('现在我会写{x}个汉字。', 'Xiànzài wǒ huì xiě {x} ge Hànzì.', 'Now I can write {x} characters.', x=o('一百多|yìbǎi duō|more than 100;两百多|liǎngbǎi duō|more than 200;五十多|wǔshí duō|more than 50;三百多|sānbǎi duō|more than 300')),
  F('谢谢大家！', 'Xièxie dàjiā!', 'Thank you!')],
 [F('大家好！我说一下我的一天。', 'Dàjiā hǎo! Wǒ shuō yíxià wǒ de yì tiān.', 'Hello everyone! Let me talk about my day.'),
  F('我每天早上{a}起床。', 'Wǒ měitiān zǎoshang {a} qǐchuáng.', 'Every day I get up at {a}.', a=TIME_AM),
  F('{b}我吃早饭，我常常吃{f}。', '{b} wǒ chī zǎofàn, wǒ chángcháng chī {f}.', 'At {b} I have breakfast; I often eat {f}.', b=TIME_AM[1:] + TIME_AM[:1],
    f=o('包子，喝牛奶|bāozi, hē niúnǎi|steamed buns and drink milk;面包和鸡蛋|miànbāo hé jīdàn|bread and eggs;面条|miàntiáo|noodles;水果|shuǐguǒ|fruit')),
  F('{c}我去上课，{d}下课。', '{c} wǒ qù shàng kè, {d} xià kè.', 'At {c} I go to class; class ends at {d}.', c=o('八点|bā diǎn|8:00;八点半|bā diǎn bàn|8:30;九点|jiǔ diǎn|9:00'), d=o('十二点|shí\'èr diǎn|12:00;十一点半|shíyī diǎn bàn|11:30;十二点半|shí\'èr diǎn bàn|12:30')),
  F('中午我和朋友去食堂吃午饭。', 'Zhōngwǔ wǒ hé péngyou qù shítáng chī wǔfàn.', 'At noon my friends and I go to the canteen for lunch.'),
  F('下午我{x}。', 'Xiàwǔ wǒ {x}.', 'In the afternoon I {x}.', x=o('在宿舍学习汉语，写汉字|zài sùshè xuéxí Hànyǔ, xiě Hànzì|study Chinese and write characters in my dorm;去图书馆看书|qù túshūguǎn kàn shū|go to the library to read;去打篮球|qù dǎ lánqiú|go and play basketball;在宿舍休息|zài sùshè xiūxi|rest in my dorm')),
  F('晚上{e}我吃晚饭，然后{y}。', 'Wǎnshang {e} wǒ chī wǎnfàn, ránhòu {y}.', 'At {e} in the evening I have dinner, then I {y}.', e=o('六点|liù diǎn|6:00;五点半|wǔ diǎn bàn|5:30;六点半|liù diǎn bàn|6:30;七点|qī diǎn|7:00'),
    y=o('去跑步|qù pǎobù|go running;看电影|kàn diànyǐng|watch a film;给家人打电话|gěi jiārén dǎ diànhuà|phone my family;做作业|zuò zuòyè|do my homework')),
  F('我{z}睡觉。', 'Wǒ {z} shuìjiào.', 'I go to bed at {z}.', z=o('十一点|shíyī diǎn|11:00;十点|shí diǎn|10:00;十点半|shí diǎn bàn|10:30;十一点半|shíyī diǎn bàn|11:30;十二点|shí\'èr diǎn|12:00')),
  F('这就是我的一天。谢谢大家！', 'Zhè jiù shì wǒ de yì tiān. Xièxie dàjiā!', 'That is my day. Thank you!')],
 [F('大家好！我很喜欢吃东西。', 'Dàjiā hǎo! Wǒ hěn xǐhuan chī dōngxi.', 'Hello everyone! I really like eating.'),
  F('我最喜欢吃{f}。', 'Wǒ zuì xǐhuan chī {f}.', 'I like eating {f} best.', f=o('米饭和鸡肉|mǐfàn hé jīròu|rice and chicken;面条|miàntiáo|noodles;饺子|jiǎozi|dumplings;牛肉|niúròu|beef;鱼|yú|fish;水果|shuǐguǒ|fruit')),
  F('我喜欢喝{d}，不喜欢喝{e}。', 'Wǒ xǐhuan hē {d}, bù xǐhuan hē {e}.', "I like {d}; I don't like {e}.", d=o('茶|chá|tea;咖啡|kāfēi|coffee;牛奶|niúnǎi|milk;果汁|guǒzhī|juice;热水|rè shuǐ|hot water'), e=o('咖啡|kāfēi|coffee;茶|chá|tea;牛奶|niúnǎi|milk;可乐|kělè|cola;热水|rè shuǐ|hot water')),
  F('早上我吃{b}，中午吃{l}，晚上吃{n}。', 'Zǎoshang wǒ chī {b}, zhōngwǔ chī {l}, wǎnshang chī {n}.', 'In the morning I eat {b}, at noon {l}, and in the evening {n}.',
    b=o('面包和鸡蛋|miànbāo hé jīdàn|bread and eggs;包子|bāozi|steamed buns;面条|miàntiáo|noodles;水果|shuǐguǒ|fruit'), l=o('米饭|mǐfàn|rice;面条|miàntiáo|noodles;饺子|jiǎozi|dumplings;炒饭|chǎofàn|fried rice'), n=o('面条|miàntiáo|noodles;米饭|mǐfàn|rice;饺子|jiǎozi|dumplings;炒饭|chǎofàn|fried rice')),
  F('我很喜欢中国菜，中国菜很好吃。', 'Wǒ hěn xǐhuan Zhōngguó cài, Zhōngguó cài hěn hǎochī.', 'I really like Chinese food; Chinese food is delicious.'),
  F('可是有的菜太辣了。', 'Kěshì yǒude cài tài là le.', 'But some dishes are too spicy.'),
  F('我会做{c}，我做的{x}很好吃！', 'Wǒ huì zuò {c}, wǒ zuò de {x} hěn hǎochī!', 'I can cook {c}; the {x} I make is delicious!', c=o('摩洛哥菜|Móluògē cài|Moroccan food;埃及菜|Āijí cài|Egyptian food;俄罗斯菜|Éluósī cài|Russian food;中国菜|Zhōngguó cài|Chinese food'),
    x=o('塔吉锅|tǎjíguō|tagine;古斯古斯|gǔsīgǔsī|couscous;汤|tāng|soup;蛋炒饭|dàn chǎofàn|egg fried rice;沙拉|shālā|salad')),
  F('欢迎大家来吃！谢谢大家！', 'Huānyíng dàjiā lái chī! Xièxie dàjiā!', 'You are all welcome to come and eat! Thank you!')],
 [F('大家好！我很喜欢吃水果。', 'Dàjiā hǎo! Wǒ hěn xǐhuan chī shuǐguǒ.', 'Hello everyone! I really like fruit.'),
  F('我最喜欢吃{a}和{b}。', 'Wǒ zuì xǐhuan chī {a} hé {b}.', 'I like {a} and {b} best.', a=FRUIT, b=FRUIT[1:] + FRUIT[:1]),
  F('我常常去{p}买水果。', 'Wǒ chángcháng qù {p} mǎi shuǐguǒ.', 'I often buy fruit at {p}.', p=o('学校里的水果店|xuéxiào li de shuǐguǒ diàn|the fruit shop in our school;超市|chāoshì|the supermarket;学校外面的水果店|xuéxiào wàimiàn de shuǐguǒ diàn|the fruit shop outside the school')),
  F('那儿的水果很新鲜，也不贵。', 'Nàr de shuǐguǒ hěn xīnxiān, yě bú guì.', 'The fruit there is fresh and not expensive.'),
  F('苹果{x}块钱一斤，香蕉{y}块钱一斤。', 'Píngguǒ {x} kuài qián yì jīn, xiāngjiāo {y} kuài qián yì jīn.', 'Apples are {x} yuan a jin, bananas {y} yuan a jin.', x=NUM[2:] + NUM[:2], y=NUM[1:] + NUM[:1]),
  F('昨天我买了{q}个苹果和两斤香蕉。', 'Zuótiān wǒ mǎile {q} ge píngguǒ hé liǎng jīn xiāngjiāo.', 'Yesterday I bought {q} apples and two jin of bananas.', q=o('六|liù|six;两|liǎng|two;三|sān|three;五|wǔ|five;十|shí|ten')),
  F('一共{t}块钱。', 'Yígòng {t} kuài qián.', 'It was {t} yuan altogether.', t=o('二十三|èrshísān|23;十五|shíwǔ|15;二十|èrshí|20;二十五|èrshíwǔ|25;三十|sānshí|30')),
  F('我问老板：“可以便宜一点儿吗？”老板说：“好吧！”', 'Wǒ wèn lǎobǎn: “Kěyǐ piányi yìdiǎnr ma?” Lǎobǎn shuō: “Hǎo ba!”', 'I asked the owner, "Can it be a bit cheaper?" He said, "OK!"'),
  F('谢谢大家！', 'Xièxie dàjiā!', 'Thank you!')],
 [F('大家好！我说一下我的周末计划。', 'Dàjiā hǎo! Wǒ shuō yíxià wǒ de zhōumò jìhuà.', 'Hello everyone! Let me tell you my weekend plan.'),
  F('星期六上午，我{x}。', 'Xīngqīliù shàngwǔ, wǒ {x}.', 'On Saturday morning I {x}.', x=o('在宿舍休息，洗衣服|zài sùshè xiūxi, xǐ yīfu|rest in my dorm and wash clothes;去图书馆学习|qù túshūguǎn xuéxí|study in the library;去打篮球|qù dǎ lánqiú|play basketball;睡懒觉|shuì lǎnjiào|sleep late')),
  F('星期六下午我有时间，我想去{p}看看。', 'Xīngqīliù xiàwǔ wǒ yǒu shíjiān, wǒ xiǎng qù {p} kànkan.', 'On Saturday afternoon I am free; I want to go and see {p}.',
    p=o('八一广场|Bāyī Guǎngchǎng|Bayi Square;滕王阁|Téngwáng Gé|the Tengwang Pavilion;秋水广场|Qiūshuǐ Guǎngchǎng|Qiushui Square;万达广场|Wàndá Guǎngchǎng|Wanda Plaza;公园|gōngyuán|the park')),
  F('我想和{w}一起去。', 'Wǒ xiǎng hé {w} yìqǐ qù.', 'I want to go with {w}.', w=FRIEND),
  F('我问：“星期六下午你有时间吗？我们一起去吧！”', 'Wǒ wèn: “Xīngqīliù xiàwǔ nǐ yǒu shíjiān ma? Wǒmen yìqǐ qù ba!”', 'I ask, "Are you free on Saturday afternoon? Let\'s go together!"'),
  F('晚上我们想去饭馆吃{f}。', 'Wǎnshang wǒmen xiǎng qù fànguǎn chī {f}.', 'In the evening we want to eat {f} at a restaurant.', f=o('火锅|huǒguō|hotpot;饺子|jiǎozi|dumplings;烤肉|kǎoròu|barbecue;面条|miàntiáo|noodles;清真菜|qīngzhēn cài|halal food')),
  F('星期天我想{y}。', 'Xīngqītiān wǒ xiǎng {y}.', 'On Sunday I want to {y}.', y=o('在宿舍看电影，学习汉语|zài sùshè kàn diànyǐng, xuéxí Hànyǔ|watch a film and study Chinese in my dorm;给家人打电话|gěi jiārén dǎ diànhuà|phone my family;去超市买东西|qù chāoshì mǎi dōngxi|go shopping at the supermarket;好好休息|hǎohǎo xiūxi|have a good rest')),
  F('这就是我的周末计划。谢谢大家！', 'Zhè jiù shì wǒ de zhōumò jìhuà. Xièxie dàjiā!', 'That is my weekend plan. Thank you!')],
 [F('大家好！下个月我想去{c}旅行。', 'Dàjiā hǎo! Xià ge yuè wǒ xiǎng qù {c} lǚxíng.', 'Hello everyone! Next month I want to travel to {c}.', c=o('北京|Běijīng|Beijing;上海|Shànghǎi|Shanghai;西安|Xī\'ān|Xi\'an;成都|Chéngdū|Chengdu;杭州|Hángzhōu|Hangzhou;广州|Guǎngzhōu|Guangzhou')),
  F('{c}很有名，也很漂亮。', '{c} hěn yǒumíng, yě hěn piàoliang.', '{c} is very famous and also very beautiful.'),
  F('我想坐{v}去，因为{v}很快。', 'Wǒ xiǎng zuò {v} qù, yīnwèi {v} hěn kuài.', 'I want to go by {v}, because the {v} is fast.', v=o('飞机|fēijī|plane;高铁|gāotiě|high-speed train')),
  F('我{m}{d}出发。', 'Wǒ {m} {d} chūfā.', 'I leave on {m} {d}.', m=o('一月|yī yuè|January;二月|èr yuè|February;七月|qī yuè|July'), d=o('十号|shí hào|10th;五号|wǔ hào|5th;十五号|shíwǔ hào|15th;二十号|èrshí hào|20th')),
  F('我早上{t}上{v}，下午{u}到{c}。', 'Wǒ zǎoshang {t} shàng {v}, xiàwǔ {u} dào {c}.', 'I get on the {v} at {t} in the morning and arrive in {c} at {u} in the afternoon.',
    t=o('十一点|shíyī diǎn|11:00;八点|bā diǎn|8:00;九点|jiǔ diǎn|9:00;十点|shí diǎn|10:00'), u=o('两点|liǎng diǎn|2:00;一点|yī diǎn|1:00;三点|sān diǎn|3:00;五点|wǔ diǎn|5:00')),
  F('我想和{w}一起去。', 'Wǒ xiǎng hé {w} yìqǐ qù.', 'I want to go with {w}.', w=o('我的同学|wǒ de tóngxué|my classmates;我的朋友|wǒ de péngyou|my friends;我的家人|wǒ de jiārén|my family;我的室友|wǒ de shìyǒu|my roommate')),
  F('我们想去{s}，还想吃{f}。', 'Wǒmen xiǎng qù {s}, hái xiǎng chī {f}.', 'We want to visit {s}, and also eat {f}.',
    s=o('长城|Chángchéng|the Great Wall;外滩|Wàitān|the Bund;兵马俑|Bīngmǎyǒng|the Terracotta Army;西湖|Xī Hú|West Lake;大熊猫基地|dàxióngmāo jīdì|the panda base'), f=o('北京烤鸭|Běijīng kǎoyā|Peking duck;小笼包|xiǎolóngbāo|soup dumplings;火锅|huǒguō|hotpot;面条|miàntiáo|noodles')),
  F('我觉得这次旅行会很有意思！谢谢大家！', 'Wǒ juéde zhè cì lǚxíng huì hěn yǒu yìsi! Xièxie dàjiā!', 'I think this trip will be very interesting! Thank you!')],
 [F('大家好！{w}我生病了。', 'Dàjiā hǎo! {w} wǒ shēngbìng le.', 'Hello everyone! {w} I got sick.', w=o('上个星期|Shàng ge xīngqī|Last week;上个月|Shàng ge yuè|Last month;前天|Qiántiān|The day before yesterday;昨天|Zuótiān|Yesterday')),
  F('那天天气很冷，我穿的衣服太少了。', 'Nà tiān tiānqì hěn lěng, wǒ chuān de yīfu tài shǎo le.', 'That day it was very cold, and I wore too few clothes.'),
  F('第二天早上，我{s}。', 'Dì-èr tiān zǎoshang, wǒ {s}.', 'The next morning I {s}.', s=o('头疼，也发烧了|tóu téng, yě fāshāo le|had a headache and a fever;肚子疼|dùzi téng|had a stomach ache;感冒了，咳嗽|gǎnmào le, késou|had a cold and a cough;嗓子疼|sǎngzi téng|had a sore throat')),
  F('我很不舒服，没去上课。', 'Wǒ hěn bù shūfu, méi qù shàng kè.', "I felt very unwell and didn't go to class."),
  F('{p}带我去医院。', '{p} dài wǒ qù yīyuàn.', '{p} took me to the hospital.', p=o('我的朋友|Wǒ de péngyou|My friend;我的同学|Wǒ de tóngxué|My classmate;我的室友|Wǒ de shìyǒu|My roommate;老师|Lǎoshī|My teacher')),
  F('医生说：“你感冒了，要多喝水，多休息。”', 'Yīshēng shuō: “Nǐ gǎnmào le, yào duō hē shuǐ, duō xiūxi.”', 'The doctor said, "You have a cold. Drink lots of water and rest a lot."'),
  F('{h}给我打电话，{g}帮我买药。', '{h} gěi wǒ dǎ diànhuà, {g} bāng wǒ mǎi yào.', '{h} phoned me, and {g} bought medicine for me.', h=o('妈妈|Māma|My mum;爸爸|Bàba|My dad;我的家人|Wǒ de jiārén|My family'), g=o('我的同学|wǒ de tóngxué|my classmate;我的室友|wǒ de shìyǒu|my roommate;我的朋友|wǒ de péngyou|my friend')),
  F('{d}以后，我的身体好了。', '{d} yǐhòu, wǒ de shēntǐ hǎo le.', '{d} later, I was well again.', d=o('三天|Sān tiān|Three days;两天|Liǎng tiān|Two days;一个星期|Yí ge xīngqī|A week')),
  F('谢谢大家！', 'Xièxie dàjiā!', 'Thank you!')],
 [F('大家好！这个{d}，我想请朋友来我家吃饭。', 'Dàjiā hǎo! Zhège {d}, wǒ xiǎng qǐng péngyou lái wǒ jiā chī fàn.', 'Hello everyone! This {d} I want to invite friends to my home for dinner.', d=o('星期六|xīngqīliù|Saturday;星期五|xīngqīwǔ|Friday;星期天|xīngqītiān|Sunday')),
  F('我想请{f}，他们是我的好朋友。', 'Wǒ xiǎng qǐng {f}, tāmen shì wǒ de hǎo péngyou.', 'I want to invite {f}; they are my good friends.', f=o('大卫和玛丽|Dàwèi hé Mǎlì|David and Mary;我的同学|wǒ de tóngxué|my classmates;我的室友|wǒ de shìyǒu|my roommates;我的中国朋友|wǒ de Zhōngguó péngyou|my Chinese friends')),
  F('我问他们：“{d}晚上你们有时间吗？”', 'Wǒ wèn tāmen: “{d} wǎnshang nǐmen yǒu shíjiān ma?”', 'I ask them, "Are you free on {d} evening?"'),
  F('他们说：“有时间，我们一定去！”', 'Tāmen shuō: “Yǒu shíjiān, wǒmen yídìng qù!”', 'They say, "Yes, we will definitely come!"'),
  F('我们晚上{t}吃饭。', 'Wǒmen wǎnshang {t} chī fàn.', 'We will eat at {t} in the evening.', t=o('六点|liù diǎn|6:00;六点半|liù diǎn bàn|6:30;七点|qī diǎn|7:00')),
  F('我想做{c}，还想买一些{b}。', 'Wǒ xiǎng zuò {c}, hái xiǎng mǎi yìxiē {b}.', 'I want to cook {c}, and also buy some {b}.', c=o('摩洛哥菜|Móluògē cài|Moroccan food;塔吉锅|tǎjíguō|tagine;古斯古斯|gǔsīgǔsī|couscous;饺子|jiǎozi|dumplings;炒饭|chǎofàn|fried rice'),
    b=o('水果和饮料|shuǐguǒ hé yǐnliào|fruit and drinks;蛋糕|dàngāo|cake;水果|shuǐguǒ|fruit;饮料|yǐnliào|drinks')),
  F('我家的{x}很好吃。', 'Wǒ jiā de {x} hěn hǎochī.', 'The {x} at my home is delicious.', x=o('塔吉锅|tǎjíguō|tagine;古斯古斯|gǔsīgǔsī|couscous;蛋糕|dàngāo|cake;面包|miànbāo|bread;鸡肉|jīròu|chicken')),
  F('我很喜欢和朋友一起吃饭，因为很快乐。', 'Wǒ hěn xǐhuan hé péngyou yìqǐ chī fàn, yīnwèi hěn kuàilè.', 'I really like eating with friends, because it is a lot of fun.'),
  F('欢迎你们来我家！谢谢大家！', 'Huānyíng nǐmen lái wǒ jiā! Xièxie dàjiā!', 'You are welcome at my home! Thank you!')],
]

if __name__ == '__main__':
    assert len(BUILD) == len(T)
    for t, b in zip(T, BUILD):
        slots = {}
        for line in b:
            for k, v in line[3].items(): slots[k] = v
            for k in __import__('re').findall(r'\{(\w)\}', line[0]): assert k in slots, (line[0], k)
        t[5]['b'] = b
    import pypinyin
    from pypinyin import Style
    D = json.load(open(p, encoding='utf-8'))
    D['BANK']['PRES'] = T
    P0 = json.load(open(os.path.join(ROOT, 'src', 'data', 'data.json'), encoding='utf-8')).get('PYM', {})
    txt = json.dumps(T, ensure_ascii=False); PYM = {}
    for c in txt:
        if '\u4e00' <= c <= '\u9fff' and c not in P0 and c not in PYM: PYM[c] = list(dict.fromkeys(pypinyin.pinyin(c, style=Style.NORMAL, heteronym=True)[0]))
    D['PYM'] = PYM
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('talk builder added;', len(PYM), 'pinyin entries for speech scoring')
