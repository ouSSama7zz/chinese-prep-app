"""Hand-written content for the HSK 1–4 sections: level guide, key grammar, original dialogues.
Exam facts: HSK 3.0 syllabus (Chinese Proficiency Grading Standards for International Chinese Language Education, GF 0025—2021)
and the 2025 HSK syllabus. Grammar = the most important patterns of each level, not the full official list."""

GUIDE = {
 1: dict(words=(300, 300), read=(246, 246), write=(0, 0), gram=(70, 70),
   parts=[('听力 Listening', '20 questions', 'about 12 min'), ('阅读 Reading', '20 questions', '20 min')], total='about 32 minutes',
   about='Simple daily Chinese: greetings, numbers, time, family, food, shopping. Everything is in characters with pinyin help in the syllabus words.',
   tips=['Learn each word with its tone — say it out loud, then check with ▶.', 'Numbers, dates and time come up in many questions: practise 几点, 几月几号, 多少钱.',
         'In listening you hear each item twice. Read the answers first, then listen.', 'Learn whole short sentences, not only single words.']),
 2: dict(words=(200, 500), read=(125, 371), write=(100, 100), gram=(78, 148),
   parts=[('听力 Listening', '25 questions', 'about 17 min'), ('阅读 Reading', '25 questions', '25 min'), ('书写 Writing', '10 items', '10 min')], total='about 52 minutes',
   about='Everyday situations: directions, weather, health, hobbies, plans. Writing starts at this level: you must write 100 characters by hand.',
   tips=['Practise the 100 handwriting characters every day (Write ×15).', 'Learn 过 / 着 / 正在 / 比 — they are in many sentences.',
         'For reading, find the key word first (time, place, person), then choose.', 'Write the character, not the pinyin, when the question asks for characters.']),
 3: dict(words=(500, 1000), read=(284, 655), write=(150, 250), gram=(96, 244),
   parts=[('听力 Listening', '30 questions', 'about 23 min'), ('阅读 Reading', '30 questions', '30 min'), ('书写 Writing', '10 items', '20 min'), ('口语 Speaking', '15 items', 'about 15 min')], total='about 88 minutes',
   about='Study, work, travel and life in China. From HSK 3, speaking is part of the exam, and you write 250 characters by hand.',
   tips=['把 and 被 sentences, and complements like 听得懂 / 看不清 / 拿出来, are very common.', 'Speaking: answer in full sentences — 我觉得……，因为……。',
         'Read the whole sentence before you choose a word for the blank.', 'Use the Speak button on each word to check your tones.']),
 4: dict(words=(1000, 2000), read=(441, 1096), write=(150, 400), gram=(95, 339),
   parts=[('听力 Listening', '32 questions', 'about 20 min'), ('阅读 Reading', '32 questions', '30 min'), ('书写 Writing', '6 items', '25 min'), ('口语 Speaking', '5 items', 'about 20 min')], total='about 95 minutes',
   about='Longer texts about society, work, study and opinions. You need about 1,100 characters to read and 400 to write.',
   tips=['Learn linking words: 无论…都, 即使…也, 既然…就, 尽管…但是 — they show the logic of a text.', 'Writing: plan 3 parts — beginning, 2–3 reasons or examples, ending.',
         'Speaking: give your opinion, a reason and an example (观点 + 原因 + 例子).', 'Read Chinese every day — short news, posts, signs — to build speed.']),
}

# [pattern, short explanation, example, English]
GRAMMAR = {
 1: [
  ['A 是 B', 'A is B (nouns). Negative: 不是.', '我是学生，他不是老师。', 'I am a student; he is not a teacher.'],
  ['…吗？', 'Yes/no question: add 吗 at the end.', '你是中国人吗？', 'Are you Chinese?'],
  ['Question words', '什么 what · 谁 who · 哪儿 where · 几 how many (<10) · 多少 how many/much. Same place as the answer.', '你叫什么名字？', 'What is your name?'],
  ['…呢？', 'And you? / What about…?', '我很好，你呢？', "I'm fine, and you?"],
  ['很 + adjective', 'Adjectives need 很 (or another adverb) in simple statements.', '今天很冷。', "It's cold today."],
  ['的', 'Possession: 我的书. With close family it can drop: 我妈妈.', '这是我朋友的手机。', "This is my friend's phone."],
  ['不 / 没', '不 = not (now, future, habits). 没(有) = did not / have not.', '我不喝咖啡，昨天也没喝。', "I don't drink coffee; I didn't drink any yesterday either."],
  ['在', 'Be at (verb) or at (before a place + verb).', '我在学校学习汉语。', 'I study Chinese at school.'],
  ['有 / 没有', 'Have / there is. Negative: 没有 (never 不有).', '我家有三口人。', 'There are three people in my family.'],
  ['Number + measure word + noun', '一个人, 两本书, 三杯茶. Use 两 (not 二) before a measure word.', '我买了两本书。', 'I bought two books.'],
  ['Time words first', 'Time comes before the verb: Subject + time + place + verb.', '我明天上午在家学习。', "I'll study at home tomorrow morning."],
  ['想 / 要 / 会 / 能', 'want to · want/will · can (learned skill) · can (able/allowed).', '我会说一点儿汉语。', 'I can speak a little Chinese.'],
  ['了 (done)', 'Verb + 了 = the action is finished.', '我吃了饭就去。', "I'll go after I've eaten."],
  ['太…了', 'Too / so…!', '这个太贵了！', 'This is too expensive!'],
  ['…吧', 'Suggestion or guess.', '我们走吧。', "Let's go."],
 ],
 2: [
  ['过 (experience)', 'Verb + 过 = have done before.', '我去过北京。', 'I have been to Beijing.'],
  ['正在…(呢)', 'Action happening now.', '他正在打电话呢。', 'He is on the phone right now.'],
  ['着', 'Verb + 着 = state continues: 门开着, 穿着.', '她穿着一件红衣服。', 'She is wearing red clothes.'],
  ['A 比 B + adj', 'Comparison. Do not add 很: 他比我高 (not 很高).', '今天比昨天热。', "Today is hotter than yesterday."],
  ['A 没有 B + adj', 'A is not as … as B.', '我没有他高。', "I'm not as tall as him."],
  ['从…到…', 'From … to … (time or place).', '我从九点到十二点上课。', 'I have class from nine to twelve.'],
  ['离', 'Distance from: A 离 B 很近/远.', '我家离学校很近。', 'My home is close to the school.'],
  ['因为…所以…', 'Because … so ….', '因为下雨，所以我没去。', "Because it rained, I didn't go."],
  ['虽然…但是…', 'Although … (but) ….', '虽然很累，但是我很高兴。', "Although I'm tired, I'm happy."],
  ['要…了 / 快…了', 'About to happen.', '火车快要开了。', 'The train is about to leave.'],
  ['已经…了', 'Already.', '他已经回家了。', 'He has already gone home.'],
  ['Verb + 得 + comment', 'How well an action is done.', '你汉语说得很好。', 'You speak Chinese very well.'],
  ['就 / 才', '就 = early/easily · 才 = late/not until.', '他八点就来了，我十点才来。', 'He came at eight; I only came at ten.'],
  ['一边…一边…', 'Do two things at the same time.', '他一边吃饭一边看手机。', 'He looks at his phone while eating.'],
  ['还是 / 或者', '还是 in questions (or?), 或者 in statements.', '你喝茶还是咖啡？', 'Do you drink tea or coffee?'],
  ['让 / 叫', 'Make / let / ask someone to do.', '妈妈让我早点儿睡觉。', 'Mum tells me to go to bed earlier.'],
 ],
 3: [
  ['把 sentence', 'Subject + 把 + object + verb + result: what you do to the object.', '请把门关上。', 'Please close the door.'],
  ['被 sentence', 'Passive: object + 被 + (doer) + verb + result.', '我的手机被他拿走了。', 'My phone was taken by him.'],
  ['Result complements', 'Verb + 完/到/见/好/懂/错 shows the result.', '我听懂了老师的话。', "I understood what the teacher said."],
  ['Direction complements', 'Verb + 上/下/进/出/回/过/起 + 来/去.', '他从房间里走出来了。', 'He walked out of the room.'],
  ['Potential complements', 'Verb + 得/不 + result: can / cannot.', '字太小，我看不清楚。', "The characters are too small; I can't see clearly."],
  ['越来越…', 'More and more.', '天气越来越暖和了。', 'The weather is getting warmer and warmer.'],
  ['越…越…', 'The more … the more ….', '汉语越学越有意思。', 'The more you learn Chinese, the more interesting it gets.'],
  ['一…就…', 'As soon as.', '我一到家就给你打电话。', "I'll call you as soon as I get home."],
  ['只要…就…', 'As long as … then ….', '只要你努力，就能学好。', 'As long as you work hard, you can learn it well.'],
  ['只有…才…', 'Only if … then ….', '只有多练习，才能说得好。', 'Only with lots of practice can you speak well.'],
  ['除了…以外，…都/也/还…', 'Except / besides.', '除了他以外，我们都去了。', 'Everyone went except him.'],
  ['不但…而且…', 'Not only … but also ….', '她不但聪明，而且很努力。', 'She is not only clever but also hard-working.'],
  ['如果…(的话)，就…', 'If … then ….', '如果明天下雨，我们就不去了。', "If it rains tomorrow, we won't go."],
  ['先…然后/再…', 'First … then ….', '先洗手，然后吃饭。', 'Wash your hands first, then eat.'],
  ['是…的', 'Stress when/where/how a past action happened.', '我是坐飞机来的。', 'I came by plane.'],
  ['对…来说', 'For someone / as far as … is concerned.', '对我来说，汉字很难。', 'For me, Chinese characters are hard.'],
  ['又…又…', 'Both … and … (two qualities).', '这个苹果又大又甜。', 'This apple is big and sweet.'],
  ['疑问词 + 都/也', 'Any / every / no …: 什么都, 谁都, 哪儿也不.', '我今天什么都不想吃。', "I don't want to eat anything today."],
 ],
 4: [
  ['无论/不管…都…', 'No matter … (still) ….', '无论多忙，他都每天锻炼。', 'No matter how busy he is, he exercises every day.'],
  ['即使…也…', 'Even if ….', '即使下雨，比赛也会进行。', 'Even if it rains, the match will go ahead.'],
  ['既然…就…', 'Since (it is so) … then ….', '既然你不舒服，就早点儿休息吧。', "Since you don't feel well, rest early."],
  ['尽管…但是/可是…', 'Although / despite ….', '尽管很难，但是他没有放弃。', "Although it was hard, he didn't give up."],
  ['不仅…还/也…', 'Not only … but also … (formal).', '这里不仅风景美，空气也很好。', 'Here the scenery is beautiful, and the air is good too.'],
  ['由于…因此…', 'Due to … therefore … (formal).', '由于天气不好，因此航班推迟了。', 'Because of bad weather, the flight was delayed.'],
  ['…，否则…', 'Otherwise.', '快点儿走，否则要迟到了。', "Hurry up, otherwise we'll be late."],
  ['…，于是…', 'So / and then (result in a story).', '他很累，于是早早睡了。', 'He was tired, so he went to bed early.'],
  ['甚至', 'Even (stronger example).', '他忙得甚至没时间吃饭。', "He is so busy he doesn't even have time to eat."],
  ['竟然', 'Unexpectedly / to my surprise.', '这么简单的题，他竟然做错了。', 'Surprisingly, he got such an easy question wrong.'],
  ['难道…吗？', "Rhetorical: Don't tell me … / Surely not ….", '难道你不知道吗？', "Don't you know?"],
  ['到底 / 究竟', 'In questions: …on earth?', '你到底想去哪儿？', 'Where on earth do you want to go?'],
  ['随着', 'Along with / as … changes.', '随着经济的发展，生活越来越好。', 'As the economy develops, life gets better and better.'],
  ['对于 / 关于', '对于 = regarding (attitude) · 关于 = about (topic).', '这是一本关于中国历史的书。', 'This is a book about Chinese history.'],
  ['通过', 'By means of / through.', '通过这次比赛，我学到了很多。', 'Through this competition, I learned a lot.'],
  ['作为', 'As (a role).', '作为学生，我们应该努力学习。', 'As students, we should study hard.'],
  ['看起来 / 听起来', 'Looks / sounds (like).', '这个办法听起来不错。', 'This idea sounds good.'],
  ['并 + 不/没', 'Actually not (correcting an idea).', '这个问题并不难。', 'This question is actually not hard.'],
 ],
}

# Original dialogues. roles: {A:[name, voice f/m], B:[...]}; lines [role, zh, en]; q: [question zh, en, [correct, wrong, wrong]]
DLG = {
 1: [
  ('At the shop', {'A': ['店员', 'f'], 'B': ['大卫', 'm']}, [
    ['A', '你好！你想买什么？', 'Hello! What would you like to buy?'], ['B', '我想买苹果。多少钱一斤？', 'I want to buy apples. How much is one jin?'],
    ['A', '五块钱一斤。你要几斤？', 'Five yuan a jin. How many jin do you want?'], ['B', '我要两斤。', "I'll take two jin."],
    ['A', '一共十块。', "That's ten yuan altogether."], ['B', '好，谢谢！', 'OK, thank you!']],
   ['大卫买了几斤苹果？', 'How many jin of apples did David buy?', ['两斤', '五斤', '十斤']]),
  ('What time is it?', {'A': ['小王', 'm'], 'B': ['小李', 'f']}, [
    ['A', '现在几点？', 'What time is it now?'], ['B', '八点半。你几点上课？', 'Half past eight. What time is your class?'],
    ['A', '九点。我们一起去学校吧。', "Nine. Let's go to school together."], ['B', '好的，我们坐出租车去。', "OK, let's take a taxi."]],
   ['小王几点上课？', 'What time does Xiao Wang have class?', ['九点', '八点', '八点半']]),
  ('My family', {'A': ['玛丽', 'f'], 'B': ['王方', 'f']}, [
    ['A', '你家有几口人？', 'How many people are in your family?'], ['B', '我家有四口人：爸爸、妈妈、哥哥和我。', 'Four: my dad, my mum, my older brother and me.'],
    ['A', '你哥哥做什么工作？', 'What does your brother do?'], ['B', '他是医生，在医院工作。', 'He is a doctor; he works in a hospital.']],
   ['王方的哥哥在哪儿工作？', "Where does Wang Fang's brother work?", ['医院', '学校', '商店']]),
  ('The weather', {'A': ['大卫', 'm'], 'B': ['玛丽', 'f']}, [
    ['A', '今天天气怎么样？', "What's the weather like today?"], ['B', '很冷，下雨了。', "It's cold, and it's raining."],
    ['A', '明天呢？', 'And tomorrow?'], ['B', '明天是晴天，不太冷。', "Tomorrow will be sunny, not too cold."]],
   ['今天天气怎么样？', "What's the weather like today?", ['很冷，下雨', '晴天', '很热']]),
 ],
 2: [
  ('Asking the way', {'A': ['大卫', 'm'], 'B': ['路人', 'f']}, [
    ['A', '请问，去火车站怎么走？', 'Excuse me, how do I get to the train station?'], ['B', '往前走，到第二个路口往右走。', 'Go straight, and turn right at the second crossing.'],
    ['A', '离这儿远吗？', 'Is it far from here?'], ['B', '不远，走路十分钟就到了。', "Not far, it's only a ten-minute walk."],
    ['A', '太好了，谢谢您！', 'Great, thank you!']],
   ['走路去火车站要多长时间？', 'How long does it take to walk to the station?', ['十分钟', '两分钟', '二十分钟']]),
  ('At the doctor', {'A': ['医生', 'm'], 'B': ['小张', 'f']}, [
    ['A', '你哪儿不舒服？', "What's wrong?"], ['B', '我头疼，从昨天晚上开始发烧。', 'I have a headache, and a fever since last night.'],
    ['A', '我看看……你感冒了。这个药一天吃三次。', "Let me see… You have a cold. Take this medicine three times a day."],
    ['B', '要休息几天？', 'How many days should I rest?'], ['A', '休息两天，多喝水。', 'Rest for two days and drink lots of water.']],
   ['小张怎么了？', "What's wrong with Xiao Zhang?", ['感冒了', '眼睛疼', '没睡觉']]),
  ('Weekend plans', {'A': ['小李', 'f'], 'B': ['小王', 'm']}, [
    ['A', '这个周末你准备做什么？', 'What are you planning to do this weekend?'], ['B', '我想去公园跑步，你呢？', 'I want to go running in the park. And you?'],
    ['A', '我还没想好。我可以和你一起去吗？', "I haven't decided yet. Can I come with you?"], ['B', '当然可以！我们星期六早上七点见吧。', "Of course! Let's meet at seven on Saturday morning."]],
   ['他们什么时候见面？', 'When will they meet?', ['星期六早上七点', '星期天晚上', '星期六下午']]),
  ('Comparing', {'A': ['玛丽', 'f'], 'B': ['大卫', 'm']}, [
    ['A', '你觉得北京和上海哪个好？', 'Which do you think is better, Beijing or Shanghai?'], ['B', '我去过北京，没去过上海。', "I've been to Beijing, but not to Shanghai."],
    ['A', '上海比北京热，东西也比北京贵一点儿。', "Shanghai is hotter than Beijing, and a bit more expensive too."], ['B', '那我明年去看看。', "Then I'll go and see next year."]],
   ['大卫去过哪儿？', 'Where has David been?', ['北京', '上海', '北京和上海']]),
 ],
 3: [
  ('Moving house', {'A': ['小刘', 'm'], 'B': ['小陈', 'f']}, [
    ['A', '听说你搬家了，新房子怎么样？', "I heard you moved. How's the new place?"], ['B', '比以前的大，离公司也近，走路只要十分钟。', "It's bigger than the old one, and close to the office — only a ten-minute walk."],
    ['A', '房租贵不贵？', 'Is the rent expensive?'], ['B', '有点儿贵，不过环境很好，邻居也很热情。', "A bit, but the area is nice and the neighbours are friendly."],
    ['A', '周末我去你家看看，顺便帮你收拾一下。', "I'll come over at the weekend and help you tidy up."]],
   ['小陈的新房子离公司远吗？', "Is Xiao Chen's new home far from the office?", ['不远，走路十分钟', '很远，要坐地铁', '要开车半个小时']]),
  ('Lost phone', {'A': ['安娜', 'f'], 'B': ['服务员', 'm']}, [
    ['A', '你好，我的手机好像忘在这儿了。', 'Hello, I think I left my phone here.'], ['B', '是什么颜色的？', 'What colour is it?'],
    ['A', '黑色的，刚才我坐在窗户旁边。', 'Black. I was sitting by the window just now.'], ['B', '是这个吗？我们打扫的时候发现的。', 'Is it this one? We found it when we were cleaning.'],
    ['A', '就是它！太感谢你了！', "That's it! Thank you so much!"]],
   ['服务员是什么时候发现手机的？', 'When did the waiter find the phone?', ['打扫的时候', '吃饭的时候', '下班的时候']]),
  ('Preparing for an exam', {'A': ['老师', 'f'], 'B': ['大卫', 'm']}, [
    ['A', '下个月就要考试了，你准备得怎么样？', "The exam is next month. How is your preparation going?"], ['B', '听力还可以，可是阅读的时候我常常看不懂。', "Listening is OK, but in reading I often don't understand."],
    ['A', '只要每天读一点儿，就会越来越快。', "As long as you read a little every day, you'll get faster and faster."], ['B', '好的，我先把这本书看完。', "OK, I'll finish reading this book first."]],
   ['大卫哪方面有问题？', 'What part is difficult for David?', ['阅读', '听力', '写字']]),
  ('Taking the train', {'A': ['小王', 'm'], 'B': ['售票员', 'f']}, [
    ['A', '你好，我要一张明天去上海的高铁票。', "Hello, I'd like a high-speed train ticket to Shanghai for tomorrow."], ['B', '上午的票已经卖完了，下午三点的可以吗？', 'The morning tickets are sold out. Is three in the afternoon OK?'],
    ['A', '可以。几点到？', 'Yes. What time does it arrive?'], ['B', '晚上七点半。请把身份证给我。', 'Half past seven in the evening. Please give me your ID card.']],
   ['小王坐几点的火车？', "What time is Xiao Wang's train?", ['下午三点', '上午九点', '晚上七点半']]),
 ],
 4: [
  ('A job interview', {'A': ['经理', 'm'], 'B': ['李文', 'f']}, [
    ['A', '请你简单介绍一下自己。', 'Please briefly introduce yourself.'], ['B', '我叫李文，今年大学毕业，专业是经济学。', "My name is Li Wen. I graduated this year; my major is economics."],
    ['A', '你为什么来应聘这个职位？', 'Why are you applying for this position?'], ['B', '我对这个工作很感兴趣，而且我在一家公司实习过，积累了一些经验。', "I'm very interested in this job, and I've done an internship at a company, so I have some experience."],
    ['A', '好的，我们下周会通知你结果。', "OK, we'll let you know the result next week."]],
   ['李文的专业是什么？', "What is Li Wen's major?", ['经济学', '法律', '历史']]),
  ('Online shopping', {'A': ['妈妈', 'f'], 'B': ['儿子', 'm']}, [
    ['A', '你又在网上买东西了？', 'Are you shopping online again?'], ['B', '网购又方便又便宜，而且快递第二天就到。', "Online shopping is convenient and cheap, and the delivery comes the next day."],
    ['A', '可是有时候质量不太好，衣服也不一定合适。', "But sometimes the quality isn't good, and the clothes may not fit."], ['B', '不合适可以退，您放心吧。', "If they don't fit, I can send them back. Don't worry."]],
   ['妈妈担心什么？', 'What is the mother worried about?', ['质量不好', '快递太慢', '价格太高']]),
  ('Protecting the environment', {'A': ['小周', 'f'], 'B': ['小马', 'm']}, [
    ['A', '随着城市越来越大，空气污染也越来越严重了。', 'As the city grows, air pollution is getting worse and worse.'], ['B', '是啊。所以我现在尽量坐地铁，不开车了。', "Yes. That's why I take the subway now as much as I can, instead of driving."],
    ['A', '我也是。另外，我出门购物的时候都带着自己的袋子。', 'Me too. Also, I always take my own bag when I go shopping.'], ['B', '如果每个人都做一点儿，环境就会越来越好。', "If everyone does a little, the environment will keep getting better."]],
   ['小马现在怎么上班？', 'How does Xiao Ma get to work now?', ['坐地铁', '开车', '骑自行车']]),
  ('Learning a language', {'A': ['记者', 'f'], 'B': ['安娜', 'f']}, [
    ['A', '你的汉语说得这么流利，有什么好方法吗？', 'You speak Chinese so fluently. Do you have a good method?'], ['B', '我觉得最重要的是多听多说，不要怕说错。', "I think the most important thing is to listen and speak a lot, and not be afraid of mistakes."],
    ['A', '学汉字难不难？', 'Is learning characters hard?'], ['B', '开始的时候很难，但是只要每天写一点儿，就能记住。', "At first it's hard, but if you write a little every day, you'll remember them."]],
   ['安娜觉得学语言最重要的是什么？', 'What does Anna think is most important in learning a language?', ['多听多说', '多写汉字', '多看书']]),
 ],
}
