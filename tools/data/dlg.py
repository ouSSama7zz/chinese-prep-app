# Dialogues per subject and lesson.
# Each: (title_en, src, roles{A:(name,voice),B:..}, lines[(role,h,p,e)], questions[(qh,qp,qe,[(h,p) correct first, ...])])
def D(t, src, roles, lines, qs):
    return {'t': t, 'src': src, 'roles': roles, 'lines': [list(x) for x in lines], 'q': [[a, b, c, [list(o) for o in d]] for a, b, c, d in qs]}
MF = {'A': ['男', 'm'], 'B': ['女', 'f']}
FM = {'A': ['女', 'f'], 'B': ['男', 'm']}

L = {
1: [D('Meeting a classmate', 'Practice', {'A': ['大卫', 'm'], 'B': ['玛丽', 'f']}, [
    ('A', '你好！', 'Nǐ hǎo!', 'Hello!'),
    ('B', '你好！', 'Nǐ hǎo!', 'Hello!'),
    ('A', '你好吗？', 'Nǐ hǎo ma?', 'How are you?'),
    ('B', '我很好。你呢？', 'Wǒ hěn hǎo. Nǐ ne?', 'I\'m fine. And you?'),
    ('A', '我也很好。', 'Wǒ yě hěn hǎo.', 'I\'m fine too.')],
    [('女的好吗？', 'Nǚ de hǎo ma?', 'Is the woman well?', [('她很好。', 'Tā hěn hǎo.'), ('她不好。', 'Tā bù hǎo.'), ('她很累。', 'Tā hěn lèi.')])]),
   D('Saying goodbye to the teacher', 'Practice', {'A': ['学生', 'm'], 'B': ['老师', 'f']}, [
    ('A', '老师好！', 'Lǎoshī hǎo!', 'Hello, teacher!'),
    ('B', '你们好！', 'Nǐmen hǎo!', 'Hello, everyone!'),
    ('A', '谢谢老师！', 'Xièxie lǎoshī!', 'Thank you, teacher!'),
    ('B', '不客气。再见！', 'Bú kèqi. Zàijiàn!', 'You\'re welcome. Goodbye!'),
    ('A', '老师再见！', 'Lǎoshī zàijiàn!', 'Goodbye, teacher!')],
    [('学生说什么？', 'Xuésheng shuō shénme?', 'What does the student say?', [('谢谢老师', 'xièxie lǎoshī'), ('对不起', 'duìbuqǐ'), ('没关系', 'méi guānxi')])])],
2: [D('Which country are you from?', 'Practice', {'A': ['安娜', 'f'], 'B': ['大卫', 'm']}, [
    ('A', '你好！你是哪国人？', 'Nǐ hǎo! Nǐ shì nǎ guó rén?', 'Hi! Which country are you from?'),
    ('B', '我是美国人。你呢？', 'Wǒ shì Měiguó rén. Nǐ ne?', 'I\'m American. And you?'),
    ('A', '我是法国人。', 'Wǒ shì Fǎguó rén.', 'I\'m French.'),
    ('B', '你的老师是中国人吗？', 'Nǐ de lǎoshī shì Zhōngguó rén ma?', 'Is your teacher Chinese?'),
    ('A', '是，她是中国人。', 'Shì, tā shì Zhōngguó rén.', 'Yes, she\'s Chinese.')],
    [('男的是哪国人？', 'Nán de shì nǎ guó rén?', 'Where is the man from?', [('美国', 'Měiguó'), ('法国', 'Fǎguó'), ('中国', 'Zhōngguó')]),
     ('女的是哪国人？', 'Nǚ de shì nǎ guó rén?', 'Where is the woman from?', [('法国', 'Fǎguó'), ('美国', 'Měiguó'), ('英国', 'Yīngguó')])]),
   D('Are you Japanese?', 'Practice', MF, [
    ('A', '你是日本人吗？', 'Nǐ shì Rìběn rén ma?', 'Are you Japanese?'),
    ('B', '不是，我是韩国人。', 'Bú shì, wǒ shì Hánguó rén.', 'No, I\'m Korean.'),
    ('A', '他也是韩国人吗？', 'Tā yě shì Hánguó rén ma?', 'Is he Korean too?'),
    ('B', '不是，他是日本人。', 'Bú shì, tā shì Rìběn rén.', 'No, he\'s Japanese.')],
    [('女的是哪国人？', 'Nǚ de shì nǎ guó rén?', 'Where is the woman from?', [('韩国', 'Hánguó'), ('日本', 'Rìběn'), ('中国', 'Zhōngguó')])])],
3: [D('What\'s your name?', 'Practice', {'A': ['王老师', 'f'], 'B': ['学生', 'm']}, [
    ('A', '你叫什么名字？', 'Nǐ jiào shénme míngzi?', 'What\'s your name?'),
    ('B', '我叫大卫。', 'Wǒ jiào Dàwèi.', 'My name is David.'),
    ('A', '你是哪国人？', 'Nǐ shì nǎ guó rén?', 'Which country are you from?'),
    ('B', '我是美国人。老师，您贵姓？', 'Wǒ shì Měiguó rén. Lǎoshī, nín guìxìng?', 'I\'m American. Teacher, what\'s your surname?'),
    ('A', '我姓王。', 'Wǒ xìng Wáng.', 'My surname is Wang.')],
    [('学生叫什么名字？', 'Xuésheng jiào shénme míngzi?', 'What is the student\'s name?', [('大卫', 'Dàwèi'), ('王老师', 'Wáng lǎoshī'), ('玛丽', 'Mǎlì')]),
     ('老师姓什么？', 'Lǎoshī xìng shénme?', 'What is the teacher\'s surname?', [('王', 'Wáng'), ('李', 'Lǐ'), ('张', 'Zhāng')])]),
   D('Who is she?', 'Practice', MF, [
    ('A', '她是谁？', 'Tā shì shéi?', 'Who is she?'),
    ('B', '她是我的朋友。', 'Tā shì wǒ de péngyou.', 'She is my friend.'),
    ('A', '她叫什么名字？', 'Tā jiào shénme míngzi?', 'What\'s her name?'),
    ('B', '她叫玛丽，是英国人。', 'Tā jiào Mǎlì, shì Yīngguó rén.', 'She\'s called Mary, she\'s British.')],
    [('玛丽是哪国人？', 'Mǎlì shì nǎ guó rén?', 'Where is Mary from?', [('英国', 'Yīngguó'), ('美国', 'Měiguó'), ('法国', 'Fǎguó')])])],
4: [D('What is this?', 'Practice', MF, [
    ('A', '这是什么？', 'Zhè shì shénme?', 'What is this?'),
    ('B', '这是书。', 'Zhè shì shū.', 'This is a book.'),
    ('A', '那是什么？', 'Nà shì shénme?', 'What is that?'),
    ('B', '那是词典。', 'Nà shì cídiǎn.', 'That is a dictionary.'),
    ('A', '这是谁的词典？', 'Zhè shì shéi de cídiǎn?', 'Whose dictionary is this?'),
    ('B', '是我的。', 'Shì wǒ de.', 'It\'s mine.')],
    [('那是什么？', 'Nà shì shénme?', 'What is that?', [('词典', 'cídiǎn'), ('书', 'shū'), ('笔', 'bǐ')])]),
   D('Is this your pen?', 'Practice', FM, [
    ('A', '这是你的笔吗？', 'Zhè shì nǐ de bǐ ma?', 'Is this your pen?'),
    ('B', '不是。这是老师的笔。', 'Bú shì. Zhè shì lǎoshī de bǐ.', 'No. This is the teacher\'s pen.'),
    ('A', '你的笔呢？', 'Nǐ de bǐ ne?', 'Where\'s your pen?'),
    ('B', '我的笔在书包里。', 'Wǒ de bǐ zài shūbāo li.', 'My pen is in my bag.')],
    [('这是谁的笔？', 'Zhè shì shéi de bǐ?', 'Whose pen is this?', [('老师的', 'lǎoshī de'), ('玛丽的', 'Mǎlì de'), ('大卫的', 'Dàwèi de')])])],
5: [D('How many dictionaries?', 'Practice', MF, [
    ('A', '你有几本词典？', 'Nǐ yǒu jǐ běn cídiǎn?', 'How many dictionaries do you have?'),
    ('B', '我有两本词典。', 'Wǒ yǒu liǎng běn cídiǎn.', 'I have two dictionaries.'),
    ('A', '你有汉语书吗？', 'Nǐ yǒu Hànyǔ shū ma?', 'Do you have Chinese books?'),
    ('B', '有，我有三本汉语书。', 'Yǒu, wǒ yǒu sān běn Hànyǔ shū.', 'Yes, I have three Chinese books.')],
    [('女的有几本词典？', 'Nǚ de yǒu jǐ běn cídiǎn?', 'How many dictionaries does she have?', [('两本', 'liǎng běn'), ('三本', 'sān běn'), ('一本', 'yì běn')]),
     ('她有几本汉语书？', 'Tā yǒu jǐ běn Hànyǔ shū?', 'How many Chinese books does she have?', [('三本', 'sān běn'), ('两本', 'liǎng běn'), ('四本', 'sì běn')])]),
   D('Our class', 'Practice', FM, [
    ('A', '你们班有多少学生？', 'Nǐmen bān yǒu duōshao xuésheng?', 'How many students are in your class?'),
    ('B', '我们班有十五个学生。', 'Wǒmen bān yǒu shíwǔ gè xuésheng.', 'Our class has fifteen students.'),
    ('A', '有几个男同学？', 'Yǒu jǐ gè nán tóngxué?', 'How many boys?'),
    ('B', '有十个男同学，五个女同学。', 'Yǒu shí gè nán tóngxué, wǔ gè nǚ tóngxué.', 'Ten boys and five girls.')],
    [('他们班有几个女同学？', 'Tāmen bān yǒu jǐ gè nǚ tóngxué?', 'How many girls are in his class?', [('五个', 'wǔ gè'), ('十个', 'shí gè'), ('十五个', 'shíwǔ gè')])])],
6: [D('Buying apples', 'Practice', {'A': ['顾客', 'f'], 'B': ['老板', 'm']}, [
    ('A', '苹果多少钱一斤？', 'Píngguǒ duōshao qián yì jīn?', 'How much is half a kilo of apples?'),
    ('B', '五块钱一斤。', 'Wǔ kuài qián yì jīn.', 'Five yuan per jin.'),
    ('A', '太贵了！四块，行吗？', 'Tài guì le! Sì kuài, xíng ma?', 'Too expensive! Four yuan, OK?'),
    ('B', '行。你要几斤？', 'Xíng. Nǐ yào jǐ jīn?', 'OK. How many jin do you want?'),
    ('A', '我要两斤。', 'Wǒ yào liǎng jīn.', 'I want two jin.'),
    ('B', '一共八块。', 'Yígòng bā kuài.', 'Eight yuan altogether.')],
    [('苹果多少钱一斤？', 'Píngguǒ duōshao qián yì jīn?', 'In the end, how much per jin?', [('四块', 'sì kuài'), ('五块', 'wǔ kuài'), ('八块', 'bā kuài')]),
     ('女的买了几斤苹果？', 'Nǚ de mǎile jǐ jīn píngguǒ?', 'How many jin did she buy?', [('两斤', 'liǎng jīn'), ('一斤', 'yì jīn'), ('四斤', 'sì jīn')])]),
   D('Bananas and oranges', 'Practice', MF, [
    ('A', '香蕉怎么卖？', 'Xiāngjiāo zěnme mài?', 'How are the bananas sold?'),
    ('B', '三块一斤。', 'Sān kuài yì jīn.', 'Three yuan a jin.'),
    ('A', '橘子呢？', 'Júzi ne?', 'And the oranges?'),
    ('B', '橘子很便宜，两块一斤。', 'Júzi hěn piányi, liǎng kuài yì jīn.', 'Oranges are cheap, two yuan a jin.'),
    ('A', '我要一斤香蕉，一斤橘子。', 'Wǒ yào yì jīn xiāngjiāo, yì jīn júzi.', 'One jin of bananas and one of oranges.')],
    [('男的一共要给多少钱？', 'Nán de yígòng yào gěi duōshao qián?', 'How much does the man pay in total?', [('五块', 'wǔ kuài'), ('三块', 'sān kuài'), ('六块', 'liù kuài')])])],
7: [D('Where is the student building?', 'Practice', {'A': ['留学生', 'm'], 'B': ['中国学生', 'f']}, [
    ('A', '请问，留学生楼在哪儿？', 'Qǐngwèn, liúxuéshēng lóu zài nǎr?', 'Excuse me, where is the international student building?'),
    ('B', '在图书馆北边。', 'Zài túshūguǎn běibian.', 'North of the library.'),
    ('A', '图书馆在哪儿？', 'Túshūguǎn zài nǎr?', 'Where is the library?'),
    ('B', '在食堂东边。你往前走就到了。', 'Zài shítáng dōngbian. Nǐ wǎng qián zǒu jiù dào le.', 'East of the canteen. Go straight and you\'ll get there.'),
    ('A', '谢谢！', 'Xièxie!', 'Thanks!'),
    ('B', '不客气。', 'Bú kèqi.', 'You\'re welcome.')],
    [('留学生楼在哪儿？', 'Liúxuéshēng lóu zài nǎr?', 'Where is the student building?', [('图书馆北边', 'túshūguǎn běibian'), ('食堂东边', 'shítáng dōngbian'), ('图书馆南边', 'túshūguǎn nánbian')])]),
   D('Is there a bank near here?', 'Practice', FM, [
    ('A', '这儿附近有银行吗？', 'Zhèr fùjìn yǒu yínháng ma?', 'Is there a bank near here?'),
    ('B', '有，在超市旁边。', 'Yǒu, zài chāoshì pángbiān.', 'Yes, next to the supermarket.'),
    ('A', '超市远吗？', 'Chāoshì yuǎn ma?', 'Is the supermarket far?'),
    ('B', '不远，就在前边。', 'Bù yuǎn, jiù zài qiánbian.', 'Not far, just ahead.')],
    [('银行在哪儿？', 'Yínháng zài nǎr?', 'Where is the bank?', [('超市旁边', 'chāoshì pángbiān'), ('食堂后边', 'shítáng hòubian'), ('学校里', 'xuéxiào li')])])],
8: [D('What day is it today?', 'Practice', MF, [
    ('A', '今天星期几？', 'Jīntiān xīngqī jǐ?', 'What day is it today?'),
    ('B', '今天星期三。', 'Jīntiān xīngqīsān.', 'It\'s Wednesday.'),
    ('A', '今天几号？', 'Jīntiān jǐ hào?', 'What\'s the date?'),
    ('B', '今天十二月十六号。', 'Jīntiān shí\'èr yuè shíliù hào.', 'It\'s December 16th.'),
    ('A', '明天有听力考试，对吗？', 'Míngtiān yǒu tīnglì kǎoshì, duì ma?', 'There\'s a listening exam tomorrow, right?'),
    ('B', '对，明天上午八点。', 'Duì, míngtiān shàngwǔ bā diǎn.', 'Yes, tomorrow at 8 a.m.')],
    [('今天星期几？', 'Jīntiān xīngqī jǐ?', 'What day is it today?', [('星期三', 'xīngqīsān'), ('星期四', 'xīngqīsì'), ('星期二', 'xīngqī\'èr')]),
     ('考试是什么时候？', 'Kǎoshì shì shénme shíhou?', 'When is the exam?', [('明天上午', 'míngtiān shàngwǔ'), ('今天下午', 'jīntiān xiàwǔ'), ('明天下午', 'míngtiān xiàwǔ')])]),
   D('When is your birthday?', 'Practice', FM, [
    ('A', '你的生日是几月几号？', 'Nǐ de shēngrì shì jǐ yuè jǐ hào?', 'When is your birthday?'),
    ('B', '五月九号。你呢？', 'Wǔ yuè jiǔ hào. Nǐ ne?', 'May 9th. And yours?'),
    ('A', '我的生日是十月一号。', 'Wǒ de shēngrì shì shí yuè yī hào.', 'Mine is October 1st.'),
    ('B', '那天是国庆节！', 'Nà tiān shì Guóqìng Jié!', 'That\'s National Day!')],
    [('男的生日是几月几号？', 'Nán de shēngrì shì jǐ yuè jǐ hào?', 'When is the man\'s birthday?', [('五月九号', 'wǔ yuè jiǔ hào'), ('十月一号', 'shí yuè yī hào'), ('九月五号', 'jiǔ yuè wǔ hào')])])],
9: [D('When do you get up?', 'Practice', MF, [
    ('A', '你每天几点起床？', 'Nǐ měitiān jǐ diǎn qǐchuáng?', 'What time do you get up every day?'),
    ('B', '我每天六点半起床。', 'Wǒ měitiān liù diǎn bàn qǐchuáng.', 'I get up at 6:30 every day.'),
    ('A', '你几点吃早饭？', 'Nǐ jǐ diǎn chī zǎofàn?', 'When do you eat breakfast?'),
    ('B', '七点吃早饭，八点上课。', 'Qī diǎn chī zǎofàn, bā diǎn shàngkè.', 'Breakfast at seven, class at eight.'),
    ('A', '晚上几点睡觉？', 'Wǎnshang jǐ diǎn shuìjiào?', 'What time do you sleep?'),
    ('B', '十一点睡觉。', 'Shíyī diǎn shuìjiào.', 'At eleven.')],
    [('女的几点起床？', 'Nǚ de jǐ diǎn qǐchuáng?', 'When does she get up?', [('六点半', 'liù diǎn bàn'), ('七点', 'qī diǎn'), ('八点', 'bā diǎn')]),
     ('她几点上课？', 'Tā jǐ diǎn shàngkè?', 'When does her class start?', [('八点', 'bā diǎn'), ('七点', 'qī diǎn'), ('十一点', 'shíyī diǎn')])]),
   D('Are you free this afternoon?', 'Practice', FM, [
    ('A', '你下午有课吗？', 'Nǐ xiàwǔ yǒu kè ma?', 'Do you have class this afternoon?'),
    ('B', '没有。下午我去图书馆。', 'Méiyǒu. Xiàwǔ wǒ qù túshūguǎn.', 'No. I\'m going to the library this afternoon.'),
    ('A', '晚上我们一起吃饭吧？', 'Wǎnshang wǒmen yìqǐ chī fàn ba?', 'Shall we have dinner together tonight?'),
    ('B', '好啊，六点见！', 'Hǎo a, liù diǎn jiàn!', 'Sure, see you at six!')],
    [('他们几点见？', 'Tāmen jǐ diǎn jiàn?', 'What time will they meet?', [('六点', 'liù diǎn'), ('四点', 'sì diǎn'), ('八点', 'bā diǎn')])])],
}

S_ROLES = {6: [{'A': ['大卫', 'm'], 'B': ['王老师', 'f']}, {'A': ['大卫', 'm'], 'B': ['王老师', 'f']}],
           7: [{'A': ['大卫', 'm'], 'B': ['安娜', 'f']}, {'A': ['莎莉', 'f'], 'B': ['妈妈', 'f']}],
           8: [{'A': ['莎莉', 'f'], 'B': ['妈妈', 'f']}, {'A': ['妈妈', 'f'], 'B': ['大卫', 'm']}],
           9: [{'A': ['尼克', 'm'], 'B': ['病人', 'm']}, {'A': ['医生', 'f'], 'B': ['尼克', 'm']}]}
S_NEW = {
6: [D('At the fruit shop', 'Practice', FM, [
    ('A', '请问，这儿有苹果吗？', 'Qǐngwèn, zhèr yǒu píngguǒ ma?', 'Excuse me, do you have apples?'),
    ('B', '有，苹果在后面。', 'Yǒu, píngguǒ zài hòumiàn.', 'Yes, the apples are at the back.'),
    ('A', '这些苹果上有字！', 'Zhèxiē píngguǒ shang yǒu zì!', 'These apples have characters on them!'),
    ('B', '对，这个字是“爱”。', 'Duì, zhège zì shì “ài”.', 'Yes, this character is "ài".')],
    [('苹果在哪儿？', 'Píngguǒ zài nǎr?', 'Where are the apples?', [('后面', 'hòumiàn'), ('前面', 'qiánmiàn'), ('学校里', 'xuéxiào li')])])],
7: [D('Hot or cold?', 'Practice', MF, [
    ('A', '你喝什么？', 'Nǐ hē shénme?', 'What will you drink?'),
    ('B', '我喝热水。', 'Wǒ hē rè shuǐ.', 'I\'ll have hot water.'),
    ('A', '你不喜欢冷水吗？', 'Nǐ bù xǐhuan lěng shuǐ ma?', 'Don\'t you like cold water?'),
    ('B', '不喜欢，冷水不好喝。', 'Bù xǐhuan, lěng shuǐ bù hǎo hē.', 'No, cold water doesn\'t taste good.')],
    [('女的喝什么？', 'Nǚ de hē shénme?', 'What does the woman drink?', [('热水', 'rè shuǐ'), ('冷水', 'lěng shuǐ'), ('茶', 'chá')])])],
8: [D('What time is the plane?', 'Practice', MF, [
    ('A', '你哪天回国？', 'Nǐ nǎ tiān huí guó?', 'Which day are you going home?'),
    ('B', '一月二十号。', 'Yī yuè èrshí hào.', 'January 20th.'),
    ('A', '坐几点的飞机？', 'Zuò jǐ diǎn de fēijī?', 'What time is your flight?'),
    ('B', '下午三点的飞机。', 'Xiàwǔ sān diǎn de fēijī.', 'The 3 p.m. flight.')],
    [('女的几点的飞机？', 'Nǚ de jǐ diǎn de fēijī?', 'What time is her flight?', [('下午三点', 'xiàwǔ sān diǎn'), ('上午三点', 'shàngwǔ sān diǎn'), ('下午二点', 'xiàwǔ èr diǎn')])])],
9: [D('Meeting a new friend', 'Practice', MF, [
    ('A', '你认识他吗？', 'Nǐ rènshi tā ma?', 'Do you know him?'),
    ('B', '认识，他叫尼克。', 'Rènshi, tā jiào Níkè.', 'Yes, his name is Nick.'),
    ('A', '他在哪儿工作？', 'Tā zài nǎr gōngzuò?', 'Where does he work?'),
    ('B', '他在医院工作，是医生。', 'Tā zài yīyuàn gōngzuò, shì yīshēng.', 'He works at a hospital, he\'s a doctor.')],
    [('尼克是做什么的？', 'Níkè shì zuò shénme de?', 'What does Nick do?', [('医生', 'yīshēng'), ('老师', 'lǎoshī'), ('学生', 'xuésheng')])])],
}
S_Q = {6: [[('苹果上的字是什么？', 'Píngguǒ shang de zì shì shénme?', 'What characters are on the apples?', [('爱和囍', 'ài hé xǐ'), ('好和爱', 'hǎo hé ài'), ('大和小', 'dà hé xiǎo')])],
            [('学校的医院在哪儿？', 'Xuéxiào de yīyuàn zài nǎr?', 'Where is the school hospital?', [('水果商店后面', 'shuǐguǒ shāngdiàn hòumiàn'), ('学校前面', 'xuéxiào qiánmiàn'), ('商店里', 'shāngdiàn li')])]],
       7: [[('男的喜欢喝什么水？', 'Nán de xǐhuan hē shénme shuǐ?', 'What water does the man like?', [('冷水', 'lěng shuǐ'), ('热水', 'rè shuǐ'), ('茶', 'chá')])],
           [('妈妈能在北京住几天？', 'Māma néng zài Běijīng zhù jǐ tiān?', 'How long can Mom stay?', [('一个星期', 'yí gè xīngqī'), ('一个月', 'yí gè yuè'), ('三天', 'sān tiān')])]],
       8: [[('妈妈坐几点的飞机？', 'Māma zuò jǐ diǎn de fēijī?', 'What time is Mom\'s flight?', [('上午八点', 'shàngwǔ bā diǎn'), ('下午五点', 'xiàwǔ wǔ diǎn'), ('下午六点', 'xiàwǔ liù diǎn')])],
           [('大卫几点吃饭？', 'Dàwèi jǐ diǎn chī fàn?', 'When does David eat?', [('六点', 'liù diǎn'), ('五点', 'wǔ diǎn'), ('八点', 'bā diǎn')])]],
       9: [[('第一个人是几号？', 'Dì-yī gè rén shì jǐ hào?', 'What number is the first speaker?', [('二十五号', 'èrshíwǔ hào'), ('二十四号', 'èrshísì hào'), ('十五号', 'shíwǔ hào')])],
           [('医生说要多做什么？', 'Yīshēng shuō yào duō zuò shénme?', 'What does the doctor say to do more?', [('多喝热水', 'duō hē rè shuǐ'), ('多喝冷水', 'duō hē lěng shuǐ'), ('多睡觉', 'duō shuìjiào')])]]}
S_TITLE = {6: ['Where are the apples?', 'Is there a hospital in our school?'], 7: ['Can I drink this water?', 'Calling Mom'],
           8: ['Mom\'s flight', 'Have you eaten?'], 9: ['In the queue', 'At the doctor\'s']}
S_SPLIT = {6: [(0, 5), (5, 10)], 7: [(0, 5), (5, 10)], 8: [(0, 4), (4, 8)], 9: [(0, 3), (3, 8)]}
S_ROLE_OF = {6: [['A', 'B', 'A', 'A', 'B'], ['A', 'B', 'A', 'B', 'A']], 7: [['A', 'B', 'A', 'B', 'A'], ['A', 'A', 'B', 'A', 'B']],
             8: [['A', 'B', 'A', 'B'], ['A', 'B', 'A', 'B']], 9: [['A', 'B', 'A'], ['A', 'B', 'A', 'B', 'A']]}

R = {
1: [D('Phone numbers and ages', 'Practice', MF, [
    ('A', '你今年多大？', 'Nǐ jīnnián duō dà?', 'How old are you this year?'),
    ('B', '我十九岁。你呢？', 'Wǒ shíjiǔ suì. Nǐ ne?', 'I\'m nineteen. And you?'),
    ('A', '我二十岁。这个手机多少钱？', 'Wǒ èrshí suì. Zhège shǒujī duōshao qián?', 'I\'m twenty. How much is this phone?'),
    ('B', '两千八百块。', 'Liǎngqiān bābǎi kuài.', '2,800 yuan.'),
    ('A', '太贵了！', 'Tài guì le!', 'Too expensive!')],
    [('手机多少钱？', 'Shǒujī duōshao qián?', 'How much is the phone?', [('两千八百块', 'liǎngqiān bābǎi kuài'), ('两百八十块', 'liǎngbǎi bāshí kuài'), ('八千两百块', 'bāqiān liǎngbǎi kuài')])])],
2: [D('My family', 'Practice', FM, [
    ('A', '你家有几口人？', 'Nǐ jiā yǒu jǐ kǒu rén?', 'How many people are in your family?'),
    ('B', '五口人：爸爸、妈妈、奶奶、弟弟和我。', 'Wǔ kǒu rén: bàba, māma, nǎinai, dìdi hé wǒ.', 'Five: Dad, Mom, Grandma, my little brother and me.'),
    ('A', '你弟弟几岁？', 'Nǐ dìdi jǐ suì?', 'How old is your brother?'),
    ('B', '他九岁，很可爱。', 'Tā jiǔ suì, hěn kě\'ài.', 'He\'s nine, very cute.')],
    [('男的家有几口人？', 'Nán de jiā yǒu jǐ kǒu rén?', 'How many people are in his family?', [('五口', 'wǔ kǒu'), ('四口', 'sì kǒu'), ('九口', 'jiǔ kǒu')])])],
3: [D('A birthday on a rainy day', 'Practice', FM, [
    ('A', '今天是我的生日。', 'Jīntiān shì wǒ de shēngrì.', 'Today is my birthday.'),
    ('B', '生日快乐！可是外面下雨了。', 'Shēngrì kuàilè! Kěshì wàimiàn xià yǔ le.', 'Happy birthday! But it\'s raining outside.'),
    ('A', '没关系，我们在家吃西瓜吧。', 'Méi guānxi, wǒmen zài jiā chī xīguā ba.', 'No problem, let\'s eat watermelon at home.'),
    ('B', '好！我还想喝牛奶。', 'Hǎo! Wǒ hái xiǎng hē niúnǎi.', 'Great! I also want some milk.')],
    [('他们吃什么？', 'Tāmen chī shénme?', 'What do they eat?', [('西瓜', 'xīguā'), ('苹果', 'píngguǒ'), ('鱼', 'yú')])])],
4: [D('Weekend plans', 'Practice', MF, [
    ('A', '今天几点下课？', 'Jīntiān jǐ diǎn xiàkè?', 'What time does class end today?'),
    ('B', '十二点下课。', 'Shí\'èr diǎn xiàkè.', 'At twelve.'),
    ('A', '周末你做什么？', 'Zhōumò nǐ zuò shénme?', 'What are you doing at the weekend?'),
    ('B', '太阳好的话，我去公园。', 'Tàiyáng hǎo dehuà, wǒ qù gōngyuán.', 'If it\'s sunny, I\'ll go to the park.')],
    [('几点下课？', 'Jǐ diǎn xiàkè?', 'When does class end?', [('十二点', 'shí\'èr diǎn'), ('十点', 'shí diǎn'), ('两点', 'liǎng diǎn')])])],
5: [D('A walk after class', 'Practice', MF, [
    ('A', '我们去散步吧？', 'Wǒmen qù sànbù ba?', 'Shall we go for a walk?'),
    ('B', '我很累，想休息。', 'Wǒ hěn lèi, xiǎng xiūxi.', 'I\'m tired, I want to rest.'),
    ('A', '那明天呢？', 'Nà míngtiān ne?', 'What about tomorrow?'),
    ('B', '好，明天和朋友一起去。', 'Hǎo, míngtiān hé péngyou yìqǐ qù.', 'OK, tomorrow with friends.')],
    [('他们什么时候去散步？', 'Tāmen shénme shíhou qù sànbù?', 'When will they walk?', [('明天', 'míngtiān'), ('今天', 'jīntiān'), ('周末', 'zhōumò')])])],
6: [D('Sisters', 'Practice', FM, [
    ('A', '她是你姐姐吗？', 'Tā shì nǐ jiějie ma?', 'Is she your older sister?'),
    ('B', '不是，她是我妹妹。', 'Bú shì, tā shì wǒ mèimei.', 'No, she\'s my younger sister.'),
    ('A', '她很漂亮！她会说汉语吗？', 'Tā hěn piàoliang! Tā huì shuō Hànyǔ ma?', 'She\'s pretty! Does she speak Chinese?'),
    ('B', '会一点儿。她喜欢唱中文歌。', 'Huì yìdiǎnr. Tā xǐhuan chàng Zhōngwén gē.', 'A little. She likes singing Chinese songs.')],
    [('她是谁？', 'Tā shì shéi?', 'Who is she?', [('男的的妹妹', 'nán de de mèimei'), ('男的的姐姐', 'nán de de jiějie'), ('男的的妈妈', 'nán de de māma')])]),
   D('Going swimming', 'Practice', MF, [
    ('A', '晚上你有时间吗？', 'Wǎnshang nǐ yǒu shíjiān ma?', 'Are you free this evening?'),
    ('B', '有。怎么了？', 'Yǒu. Zěnme le?', 'Yes. Why?'),
    ('A', '我们去游泳吧。', 'Wǒmen qù yóuyǒng ba.', 'Let\'s go swimming.'),
    ('B', '好啊！游泳以后喝果汁。', 'Hǎo a! Yóuyǒng yǐhòu hē guǒzhī.', 'Sure! Juice after swimming.')],
    [('他们晚上做什么？', 'Tāmen wǎnshang zuò shénme?', 'What will they do tonight?', [('游泳', 'yóuyǒng'), ('唱歌', 'chàng gē'), ('吃饭', 'chī fàn')])])],
7: [D('Reading new words', 'Practice', {'A': ['老师', 'f'], 'B': ['学生', 'm']}, [
    ('A', '谁能读一下这个词？', 'Shéi néng dú yíxià zhège cí?', 'Who can read this word?'),
    ('B', '我来读：“睡觉”。', 'Wǒ lái dú: “shuìjiào”.', 'I\'ll read it: "shuìjiào".'),
    ('A', '很好！“睡”是什么旁？', 'Hěn hǎo! “Shuì” shì shénme páng?', 'Very good! What radical does 睡 have?'),
    ('B', '目字旁，和眼睛有关系。', 'Mùzìpáng, hé yǎnjing yǒu guānxi.', 'The eye radical — it\'s about the eyes.')],
    [('“睡”是什么旁？', '“Shuì” shì shénme páng?', 'What radical does 睡 have?', [('目字旁', 'mùzìpáng'), ('木字旁', 'mùzìpáng'), ('日字旁', 'rìzìpáng')])]),
   D('Snow!', 'Practice', MF, [
    ('A', '你看，外面下雪了！', 'Nǐ kàn, wàimiàn xià xuě le!', 'Look, it\'s snowing outside!'),
    ('B', '真的！今天零度。', 'Zhēn de! Jīntiān líng dù.', 'Really! It\'s zero degrees today.'),
    ('A', '我们喝一杯热茶吧。', 'Wǒmen hē yì bēi rè chá ba.', 'Let\'s have a cup of hot tea.'),
    ('B', '杯子在桌子上。', 'Bēizi zài zhuōzi shang.', 'The cups are on the table.')],
    [('杯子在哪儿？', 'Bēizi zài nǎr?', 'Where are the cups?', [('桌子上', 'zhuōzi shang'), ('床上', 'chuáng shang'), ('楼上', 'lóu shang')])])],
8: [D('After the exam', 'Practice', FM, [
    ('A', '考试怎么样？', 'Kǎoshì zěnmeyàng?', 'How was the exam?'),
    ('B', '我觉得不太难。', 'Wǒ juéde bú tài nán.', 'I think it wasn\'t too hard.'),
    ('A', '我们去食堂吃饭，还是喝咖啡？', 'Wǒmen qù shítáng chī fàn, háishi hē kāfēi?', 'Shall we eat in the canteen, or have coffee?'),
    ('B', '先吃饭，食堂又方便又便宜。', 'Xiān chī fàn, shítáng yòu fāngbiàn yòu piányi.', 'Eat first — the canteen is convenient and cheap.')],
    [('他们先做什么？', 'Tāmen xiān zuò shénme?', 'What do they do first?', [('去食堂吃饭', 'qù shítáng chī fàn'), ('喝咖啡', 'hē kāfēi'), ('去商店', 'qù shāngdiàn')])]),
   D('Hobbies', 'Practice', MF, [
    ('A', '你的爱好是什么？', 'Nǐ de àihào shì shénme?', 'What\'s your hobby?'),
    ('B', '我喜欢音乐，也喜欢打篮球。', 'Wǒ xǐhuan yīnyuè, yě xǐhuan dǎ lánqiú.', 'I like music and playing basketball.'),
    ('A', '周末我们去长城，好吗？', 'Zhōumò wǒmen qù Chángchéng, hǎo ma?', 'Shall we visit the Great Wall at the weekend?'),
    ('B', '太好了！我很快乐。', 'Tài hǎo le! Wǒ hěn kuàilè.', 'Great! I\'m so happy.')],
    [('他们周末去哪儿？', 'Tāmen zhōumò qù nǎr?', 'Where are they going at the weekend?', [('长城', 'Chángchéng'), ('食堂', 'shítáng'), ('商店', 'shāngdiàn')])])],
9: [D('In a restaurant', 'Practice', {'A': ['服务员', 'f'], 'B': ['客人', 'm']}, [
    ('A', '你好，这是菜单。', 'Nǐ hǎo, zhè shì càidān.', 'Hello, here is the menu.'),
    ('B', '我要一个鸡肉，一碗面条儿。', 'Wǒ yào yí gè jīròu, yì wǎn miàntiáor.', 'One chicken dish and a bowl of noodles.'),
    ('A', '喝什么？', 'Hē shénme?', 'Anything to drink?'),
    ('B', '一杯水。可以用现金吗？', 'Yì bēi shuǐ. Kěyǐ yòng xiànjīn ma?', 'A glass of water. Can I pay cash?'),
    ('A', '可以。', 'Kěyǐ.', 'Yes.')],
    [('男的要什么？', 'Nán de yào shénme?', 'What does the man order?', [('鸡肉和面条儿', 'jīròu hé miàntiáor'), ('面包和牛奶', 'miànbāo hé niúnǎi'), ('鸡肉和米饭', 'jīròu hé mǐfàn')])]),
   D('Buying sneakers', 'Practice', FM, [
    ('A', '我想买一双运动鞋。', 'Wǒ xiǎng mǎi yì shuāng yùndòngxié.', 'I want to buy a pair of sneakers.'),
    ('B', '你喜欢什么颜色？', 'Nǐ xǐhuan shénme yánsè?', 'What colour do you like?'),
    ('A', '白色的。我要踢足球。', 'Báisè de. Wǒ yào tī zúqiú.', 'White. I\'m going to play football.'),
    ('B', '这双怎么样？', 'Zhè shuāng zěnmeyàng?', 'How about this pair?')],
    [('女的想买什么颜色的鞋？', 'Nǚ de xiǎng mǎi shénme yánsè de xié?', 'What colour shoes does she want?', [('白色', 'báisè'), ('红色', 'hóngsè'), ('蓝色', 'lánsè')])])],
}

S_PASS = {6: (10, 12, 'Our school'), 8: (8, 9, 'Sally is happy'), 9: (8, 10, 'A new friend at the hospital')}
