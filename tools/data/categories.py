"""Topic (category) of every Library word, for "Sort by: Topic" in the Library.
Writes the field "k" into each LIB entry of src/data/*.json. Re-run after adding words:
    python tools/data/categories.py
Every word must be in exactly one list below; the script stops and lists any word that is missing or listed twice.
Reading entries with c == "ex" (example characters for strokes) go to "chars" automatically.
The display names, emoji and order of the topics are in src/app/subj.js (const TOPICS).
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'src', 'data')

T = {
 'gr':    '你好 您好 早上好 请问 请 谢谢 不客气 再见 对不起 没关系 欢迎 喂 祝',
 'name':  '姓 贵姓 叫 名字 山田佑 李美丽 王英 大卫 莎莉 尼克 林小弟 张 王',
 'ppl':   '人 朋友 友 男 女 学生 同学 留学生 妈妈 爸爸 儿子 女儿 弟弟 妹妹 姐姐 哥哥 丈夫 妻子 孩子 家 小姐 先生 大家 家人 爷爷 奶奶 叔叔 阿姨 女朋友 国王 王后 王子',
 'pro':   '你 你们 您 我 我们 他 她 他们 它 这 那 这些 每',
 'q':     '哪 什么 谁 几 多少 哪儿 为什么 什么时候 怎么 怎么了 怎么样',
 'num':   '一 二 三 四 五 六 七 八 九 十 一百 两 百 千 万 零 四十 第一 半',
 'mw':    '本 个 件 条 支 双 口 斤 公斤 米 度 次 种 些 岁',
 'mon':   '钱 块 毛 元 分 人民币 现金 买 一共 找 贵 便宜 卡',
 'time':  '早上 今天 月 号 星期 星期一 星期二 星期三 星期四 星期五 星期六 星期天 星期日 明天 上午 后天 下午 以后 十一月 期末 时间 每天 天 点 点钟 分钟 有时候 现在 差 刻 经常 常常 晚上 时候 今年 中午 昨天 年 周末 生日 新年 去年 小时 早 晚 前 后 下 期 一直',
 'dir':   '前边 后边 东边 西边 南边 北边 里边 外边 旁边 上 里 后面 前面 下面 左边 右边 外面 外 中 这儿 那儿 往 离 近 远 路口 从',
 'plc':   '楼 体育馆 超市 图书馆 银行 商场 地方 中国银行 书店 医院 商店 北京 食堂 公司 长城 大学 饭店 房间 机场 火车站 学校 教室',
 'ctry':  '国 加拿大 英国 美国 中国 日本 德国 越南 韩国 英语 汉语 语 中文',
 'fruit': '葡萄 桃 芒果 菠萝 草莓 苹果 香蕉 西瓜 橙子 黄瓜 梨 西红柿 荔枝 猕猴桃 木瓜 石榴 水果 瓜 果 菜 南瓜 开心果',
 'food':  '可口可乐 巧克力 面包 牛奶 鸡蛋 咖啡 茶 饺子 包子 肉 饼干 蛋糕 馒头 米饭 粽子 饭 早饭 午饭 晚饭 早餐 午餐 晚餐 葡萄酒 水 热水 酒 油 果汁 奶 鸡肉 面条儿 面条 羊肉 牛肉 火腿 三文鱼 冰水 方便面 菜单 吃饭 好吃 甜',
 'clo':   '袜子 裤子 衬衫 鞋 T恤衫 毛衣 裙子 短裤 帽子 棉衣 围巾 领带 运动鞋 衣服 穿',
 'obj':   '盘子 碗 毛巾 书 词典 笔 纸 报纸 地图 画儿 光盘 桌子 床 筷子 杯子 手表 电话 电脑 椅子 电视 东西 事情 手机 铅笔 门 信 票 雨伞',
 'trans': '汽车 飞机 车 火车 出租车 自行车 公共汽车 坐 开 旅游 机 飞 路 走 到 开车',
 'ani':   '马 虎 鹅 鱼 老虎 牛 猫 狗 松鼠 燕子 几只',
 'nat':   '河 山 日 火 雨 月亮 下雨 太阳 林 森林 海 星星 树 雪 天气 热 冷 晴 阴 冰',
 'body':  '心 体 身体 眼睛 手 生病 药 出院 休息 休 睡觉 起床 睡懒觉',
 'hob':   '奥林匹克 音乐 电影 散步 步 唱 游泳 篮球 爱好 足球 羽毛球 踢足球 运动 跑步 打篮球 跳舞 唱歌 玩儿 上网 看 钓鱼 上山',
 'job':   '老师 医生 服务员 演员 工作 上班 下班',
 'cls':   '上课 跟我读 听我发音 很好 下课 打开书 听录音 听清了吗 有问题吗 再念一遍 课 口语 综合 听力 写字 学习 考试 班 汉字 字 词 意思 问题 题 数学 读 写 听 说 懂 教 习',
 'adj':   '好 真 高兴 对 错 不错 漂亮 美 新 高 忙 长 慢 快 白 黑 有意思 方便 快乐 开心 难 大 小 少 多 不少 安 明 蓝色 白色 红色 颜色 长大',
 'verb':  '是 问 有 没有 在 在家 去 认识 来 想 要 爱 能 喝 喜欢 住 回 吃 会 做 洗 告诉 结婚 准备 觉得 入 进 给 打电话 看见 回来 知道 送 接 开始 帮 帮助 介绍 让 等 过 希望 完 拿 笑 说话 比',
 'gram':  '呢 吗 吧 的 也 不 没 都 和 就 一起 很 一定 还 可以 了 太 最 更 非常 特别 又 再 别 正在 得 着 可能 因为 所以 但是 虽然 已经 一点儿 一下 们 哦 啊 行',
 'chars': '么 子 儿 末',
}

where = {}
dup = []
for k, words in T.items():
    for h in words.split():
        if h in where: dup.append((h, where[h], k))
        where[h] = k
if dup: sys.exit('Listed twice: ' + ', '.join(f'{h} ({a}/{b})' for h, a, b in dup))

missing, counts = [], {}
for f in ('data.json', 'data_S.json', 'data_R.json', 'data_C.json'):
    p = os.path.join(DATA, f)
    d = json.load(open(p, encoding='utf-8'))
    for w in d['LIB']:
        k = 'chars' if w.get('c') == 'ex' else where.get(w['h'])
        if not k: missing.append(f"{w['h']} ({w['e'][:30]}) in {f}"); continue
        w['k'] = k; counts[k] = counts.get(k, 0) + 1
    if not missing:
        s = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        open(p, 'w', encoding='utf-8').write(s)
if missing: sys.exit('No topic for: ' + '; '.join(missing))
print('topics written:', ', '.join(f'{k} {n}' for k, n in sorted(counts.items(), key=lambda x: -x[1])))
