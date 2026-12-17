import json, os, sys
W = {
1: [("你","nǐ","you"),("您","nín","you (polite)"),("你们","nǐmen","you (plural)"),("好","hǎo","good, fine"),("你好","nǐ hǎo","hello"),("老师","lǎoshī","teacher"),("学生","xuésheng","student"),("男","nán","male"),("女","nǚ","female")],
2: [("是","shì","to be (am / is / are)"),("哪","nǎ","which"),("国","guó","country"),("人","rén","person"),("我","wǒ","I, me"),("我们","wǒmen","we, us"),("他","tā","he, him"),("她","tā","she, her"),("他们","tāmen","they, them"),("中国","Zhōngguó","China"),("美国","Měiguó","USA"),("英国","Yīngguó","UK"),("早上","zǎoshang","morning"),("上课","shàngkè","class begins"),("下课","xiàkè","class is over")],
3: [("姓","xìng","surname; to be surnamed"),("叫","jiào","to be called"),("什么","shénme","what"),("名字","míngzi","name"),("请问","qǐngwèn","may I ask…"),("贵姓","guìxìng","your surname (polite)"),("呢","ne","…and you? (particle)"),("日本","Rìběn","Japan"),("一","yī","one (1)"),("二","èr","two (2)"),("三","sān","three (3)"),("四","sì","four (4)"),("五","wǔ","five (5)"),("六","liù","six (6)"),("七","qī","seven (7)"),("八","bā","eight (8)"),("九","jiǔ","nine (9)"),("十","shí","ten (10)")],
4: [("这","zhè","this"),("那","nà","that"),("也","yě","also, too"),("吗","ma","yes/no question particle"),("不","bù","not, no"),("谁","shéi","who"),("的","de","'s (possessive)"),("书","shū","book"),("词典","cídiǎn","dictionary"),("汉语","Hànyǔ","Chinese (language)"),("英语","Yīngyǔ","English (language)"),("面包","miànbāo","bread"),("苹果","píngguǒ","apple"),("咖啡","kāfēi","coffee"),("茶","chá","tea"),("汽车","qìchē","car"),("同学","tóngxué","classmate")],
5: [("有","yǒu","to have; there is"),("几","jǐ","how many (small number)"),("多少","duōshao","how many, how much"),("本","běn","measure word for books"),("个","gè","general measure word"),("件","jiàn","measure word for clothes (tops)"),("条","tiáo","measure word for long things"),("两","liǎng","two (before a measure word)"),("都","dōu","all, both"),("和","hé","and"),("朋友","péngyou","friend"),("班","bān","class (group of students)"),("留学生","liúxuéshēng","international student"),("德国","Déguó","Germany"),("越南","Yuènán","Vietnam"),("一百","yìbǎi","one hundred")],
6: [("钱","qián","money"),("斤","jīn","jin (half a kilogram)"),("块","kuài","kuai, yuan (spoken)"),("元","yuán","yuan (written)"),("毛","máo","mao (0.10 yuan)"),("分","fēn","fen (0.01 yuan)"),("买","mǎi","to buy"),("一共","yígòng","altogether"),("找","zhǎo","to give change"),("种","zhǒng","kind, type"),("贵","guì","expensive"),("便宜","piányi","cheap"),("真","zhēn","really"),("特别","tèbié","especially, very"),("好吃","hǎochī","tasty"),("甜","tián","sweet"),("一定","yídìng","surely, must"),("梨","lí","pear"),("西瓜","xīguā","watermelon")],
}
out = []
chars = {}
base = "/tmp/hw/node_modules/hanzi-writer-data"
for l, ws in W.items():
    for h, p, e in ws:
        out.append({"l": l, "h": h, "p": p, "e": e})
        for c in h:
            f = os.path.join(base, c + ".json")
            if not os.path.exists(f):
                sys.exit("missing " + c)
            chars[c] = json.load(open(f))
os.makedirs("/home/claude/hw/site", exist_ok=True)
json.dump(chars, open("/home/claude/hw/site/strokes.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "words", len(chars), "chars", os.path.getsize("/home/claude/hw/site/strokes.json"))
print(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
