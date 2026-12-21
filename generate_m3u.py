# PandaTV 女性主播 m3u 生成器（GitHub Actions 每5分钟运行）
# 只包含未登录可公开观看的房间；19+/密码/付费房接口会拒绝，不绕过。
import json, os, urllib.parse, urllib.request, concurrent.futures, functools

ROOMS = [
    ("리유❤️","liu0819"),("세랑✿","se26se26"),("미요☀","haruh1"),("옥지ღ","dhrwl57"),
    ("세림ෆ","rim4164"),("노래하는마롱♥","marong2"),("ෆ옥순ෆ","imsolo"),("한서린❤️","kj122700"),
    ("유앙ෆ","pretty1216"),("ෆ비비ෆ","bibeeeeeeeeee"),("오연지♪","duswlakstpt0"),("❥이소","mmm99991"),
    ("리아♪","liaaaa7"),("차린✧","sssyy00"),("❤️봉선이❤️","jwk7777"),("채시아♡","chae0707"),
    ("박초롱ღ","dnwlppp19993"),("이태린ෆ","rriiiqp123"),("연화_s2","hae0512"),("✨윤도담✨","dodamyoon"),
    ("숨소리♥","qqq202610"),("ღ오예ღ","chaewon3429"),("차밍ღ","chamingming"),("ღ유리","hjsjsjs227"),
    ("박모아ෆ","moa529"),("이소요❤️","cc1107"),("ღ윤채아ღ","zxcvb261102"),("세봄찡❤️","dlatpfk1030"),
    ("ෆ애니ෆ","anyany"),("노래하는은율ღ","mayday529"),("ღ힐링♥앙상블ღ","orange2"),("❥서댕","seodaeng"),
    ("❤️빈우❤️","rladudwn1205"),("ღ꽃님이✨ღ✨","flower486"),("유니❥","yuuy11100"),("박소유ღ","psxxvely"),
    ("사월이❥","velyioo"),("❤️하율❤️","yuling1004"),("bj한지아","gdifuture11"),("만두ღ","lovely727"),
    ("❤️시하랑❤️","kissdov1"),("로지ෆ","lilyv1"),("이서⁀➷❤️","kgy940609"),("ღ빈돌ღ","bindoll"),
    ("김이서⭐","iiiseo23"),("윤아링ღ","dkwjd00"),("유정ღ","yujungg"),("oh❥르미♬","cyok2n1u"),
    ("유빈✨","k001120"),("태린❤️","jk123344"),("윤월☾","dbsquf0627"),("아루ෆ","aru1003"),
    ("김이설❥","seol1210"),("다닝❥","qwas2528"),("ღ밍냥ღ","miaou0w0"),("민화❤️","mmhh70"),
    ("IR♦️이린","bing111461"),("소율❤️","oxxx139"),("✨한로아✨","erurida72"),("BJ유키❤️","ejy0318"),
    ("박하*_*","qkrgk005"),("유지우❤️","summer8510"),("백설콩ෆ","clvm1975"),("채롱ෆ","longlong223"),
    ("ෆ루시ෆ","7785634"),("ෆBJ마루ෆ","akfn1004"),("임수향ෆ","lshsh1005"),("백돌ෆ","100doll"),
    ("다미_ෆ","uri0123"),("BJ주이ෆ","jue002"),("콩연두ღ","endusaos123"),("ღ키링ღ","s2bini"),
    ("메이ღ","may2744"),("클로이⛧","cloe77"),("라몽♡","wjdtj1105"),("이랑❤️","mmingz1"),
    ("❤️해은❤️","yaya923"),("혜린⛧","mamoru1236"),("차하루♡","wjdtnals38"),("ღ다인ღ","dain22"),
    ("ღ하영ღ","ha0001"),("쥬시닝ෆ","helloseung2"),("유윤e","youuu2"),("AEღ슈밍","shuming2"),
    ("서채린ღ","chaeya16"),("메찌ღ","mezi98"),("한채윤ღ","yoon112"),("리브ෆ","liv05238"),
    ("과즙연우❤️","yeonggoat59"),("✨서인✨","vosej5050"),("차유리ღ","lkh2858"),("ෆ최유나ෆ","yena99"),
    ("밍토리☾","mingtori929"),("아뮹","sjini0305"),("김마리ෆ","seyeon1719"),("미뇽v","su335122"),
    ("샤엘라✨","abcd242526"),("아람⭐◡⭐","fkdl8080"),("유주⚡","newbie77"),("떠돌이쥬이ღ","wnwndl"),
    ("ෆ인비ෆ","ari4521"),("❤️지구❤️","wwwsoojincokr"),("이아로ෆ","aroaro0310"),("연두_ღ","yeon96"),
    ("➷_설린","kwon061165"),("엔니❤️","nynyx0809"),("한봄ღ","metzzing"),("예화ෆ","airee1234"),
    ("연하♥","le86720"),("지히❤️","vottivotti"),("민설ෆ","minseol1111"),("두나ღ","harin0117"),
    ("레아ෆ","fpdktm22"),("채밍주ღ","cookie1021"),("ෆ해로ෆ","gofh0426"),("해원ෆ","ll2oo2ll"),
    ("정다민ღ","damini1004"),("순수세연❤️","seyeonlove77"),("✨신유주✨","yujoo0722"),("한이주","ej5725"),
    ("ෆ도윤서™ෆ","yunseo02"),("BJ나야ෆ","atom0022"),("장보리⛧","wjftpalsu"),("ෆ조코ෆ","jocobbang"),
    ("도도✧","ke7689"),("ෆ하랑","aram010"),("해솔ෆ","yoru8654"),("✨여밍⁀ღ","assarabiyo9"),
    ("윤슬~","db9710"),("♥소진♥","hushyam"),("❤️천사랑❤️ღღ","abcxx123"),("ღ소연ღ","hy0711"),
    ("민쯔✿","xkqql1818"),("나연이ღ","sohyun61"),("❤️깡리❤️","gangree2"),("☾직진☽유나ღ●㉦●","sall23"),
    ("마린ღ","kawaimarin"),("설아윤❤️","forever0710"),("ღ씨유ღ","tldb123"),("ღ고다혜ღ","wrwrwr1004"),
    ("민아ღ","hey1575"),("♥BJ쏭이♥","ssong4861004"),("나는워니","imwoni"),("도이안ෆ","rudrleh777"),
    ("ღ빡다롱ღ","parkdarong"),("뽀라미ෆ","bbbbb59"),("크레용ღ","eune94ww"),("YB김예삐","jisuzz0519"),
    ("하누아❤️","roses12"),("임솔ღ","dlathf477"),("[와우단]가윤❤️","juuni9613"),
]

# 主播名字中文翻译（频道名后括号里显示）；新增主播时同步在这里加一条
TRANS = {
    "liu0819":"李宥", "se26se26":"世朗", "haruh1":"美耀", "dhrwl57":"玉芝",
    "rim4164":"世林", "marong2":"唱歌的马龙", "imsolo":"玉顺", "kj122700":"韩瑞麟",
    "pretty1216":"宥央", "bibeeeeeeeeee":"薇薇", "duswlakstpt0":"吴延芝", "mmm99991":"李昭",
    "liaaaa7":"莉娅", "sssyy00":"车琳", "jwk7777":"小凤仙", "chae0707":"蔡西亚",
    "dnwlppp19993":"朴初蓉", "rriiiqp123":"李泰琳", "hae0512":"莲花", "dodamyoon":"尹道潭",
    "qqq202610":"呼吸声", "chaewon3429":"哦耶", "chamingming":"车明", "hjsjsjs227":"宥利",
    "moa529":"朴慕雅", "cc1107":"李昭谣", "zxcvb261102":"尹彩娥", "dlatpfk1030":"世春",
    "anyany":"安妮", "mayday529":"唱歌的恩律", "orange2":"治愈合奏团", "seodaeng":"徐丹",
    "rladudwn1205":"彬宇", "flower486":"花妮", "yuuy11100":"尤妮", "psxxvely":"朴昭律",
    "velyioo":"四月", "yuling1004":"夏律", "gdifuture11":"韩智雅", "lovely727":"饺子",
    "kissdov1":"诗河朗", "lilyv1":"露西", "kgy940609":"李瑞", "bindoll":"彬朵",
    "iiiseo23":"金李瑞", "dkwjd00":"尹雅玲", "yujungg":"宥贞", "cyok2n1u":"露美",
    "k001120":"宥彬", "jk123344":"泰琳", "dbsquf0627":"尹月", "aru1003":"阿露",
    "seol1210":"金李雪", "qwas2528":"多宁", "miaou0w0":"敏喵", "mmhh70":"敏华",
    "bing111461":"怡麟", "oxxx139":"昭律", "erurida72":"韩露雅", "ejy0318":"宥琪",
    "qkrgk005":"薄荷", "summer8510":"柳智宇", "clvm1975":"白雪豆", "longlong223":"彩蓉",
    "7785634":"露西", "akfn1004":"马鲁", "lshsh1005":"林秀香", "100doll":"白朵",
    "uri0123":"多美", "jue002":"珠伊", "endusaos123":"豆豆嫩绿", "s2bini":"琪玲",
    "may2744":"美伊", "cloe77":"克洛伊", "wjdtj1105":"拉梦", "mmingz1":"李朗",
    "yaya923":"海恩", "mamoru1236":"惠麟", "wjdtnals38":"车夏露", "dain22":"多仁",
    "ha0001":"夏英", "helloseung2":"朱诗宁", "youuu2":"宥允", "shuming2":"舒明",
    "chaeya16":"徐彩麟", "mezi98":"梅奇", "yoon112":"韩彩允", "liv05238":"丽芙",
    "yeonggoat59":"果汁妍宇", "vosej5050":"瑞仁", "lkh2858":"车宥利", "yena99":"崔宥娜",
    "mingtori929":"敏多利", "sjini0305":"阿蒙", "seyeon1719":"金玛丽", "su335122":"米娘",
    "abcd242526":"莎艾拉", "fkdl8080":"雅蓝", "newbie77":"宥珠", "wnwndl":"流浪的珠伊",
    "ari4521":"仁妃", "wwwsoojincokr":"地球", "aroaro0310":"李雅露", "yeon96":"嫩绿",
    "kwon061165":"雪麟", "nynyx0809":"恩妮", "metzzing":"韩春", "airee1234":"艺华",
    "le86720":"妍夏", "vottivotti":"智熙", "minseol1111":"敏雪", "harin0117":"杜娜",
    "fpdktm22":"蕾雅", "cookie1021":"蔡明珠", "gofh0426":"海露", "ll2oo2ll":"海源",
    "damini1004":"郑多敏", "seyeonlove77":"纯粹世妍", "yujoo0722":"申宥珠", "ej5725":"韩李珠",
    "yunseo02":"都允瑞", "atom0022":"娜雅", "wjftpalsu":"张宝利", "jocobbang":"乔可",
    "ke7689":"多多", "aram010":"夏朗", "yoru8654":"海松", "assarabiyo9":"汝明",
    "db9710":"尹瑟", "hushyam":"昭珍", "abcxx123":"千莎朗", "hy0711":"昭妍",
    "xkqql1818":"敏子", "sohyun61":"娜妍", "gangree2":"姜利", "sall23":"直进宥娜",
    "kawaimarin":"马琳", "forever0710":"雪雅允", "tldb123":"诗律", "wrwrwr1004":"高多惠",
    "hey1575":"敏雅", "ssong4861004":"宋伊", "imwoni":"我是元妮", "rudrleh777":"都伊安",
    "parkdarong":"朴多蓉", "bbbbb59":"波拉美", "eune94ww":"蜡笔", "jisuzz0519":"金艺碧",
    "roses12":"夏努雅", "dlathf477":"林松", "juuni9613":"哇呜团佳允",
}

def one(item, timeout=6):
    name, uid = item
    try:
        body = urllib.parse.urlencode({"action":"watch","userId":uid,"password":"","shareLinkType":""}).encode()
        req = urllib.request.Request("https://api.pandalive.co.kr/v1/live/play", data=body, headers={
            "User-Agent":"Mozilla/5.0","Origin":"https://www.pandalive.co.kr",
            "Referer":f"https://www.pandalive.co.kr/play/{uid}"})
        d = json.load(urllib.request.urlopen(req, timeout=timeout))
        m = d.get("media") or {}
        if d.get("result") and m.get("isLive") and not m.get("isAdult") and not m.get("isPw"):
            return name, uid, d["PlayList"]["hls"][0]["url"], m.get("user") or 0, m.get("likeCnt") or 0, m.get("fanCnt") or 0
    except Exception:
        pass
    return None

def collect(items, workers, timeout):
    with concurrent.futures.ThreadPoolExecutor(workers) as ex:
        return [r for r in ex.map(functools.partial(one, timeout=timeout), items) if r]
if os.path.exists("PAUSED"):  # chen 要求暂停扫描时仓库里放 PAUSED 文件，删掉即恢复
    print("paused")
    raise SystemExit(0)
res = collect(ROOMS, 20, 6)
got = {r[1] for r in res}
missing = [it for it in ROOMS if it[1] not in got]
if missing:  # 接口偶发失败/超时，慢速重试一轮没拿到的（没开播的会快速返回）
    res += collect(missing, 6, 10)
# 按人气从高到低排序：当前观看人数优先，其次点赞数、粉丝数
res.sort(key=lambda r: (-r[3], -r[4], -r[5]))
lines = ["#EXTM3U"]
for name, uid, url, viewers, likes, fans in res:
    disp = f"{name}（{TRANS[uid]}）" if uid in TRANS else name
    lines.append(f'#EXTINF:-1 tvg-id="{uid}" group-title="PandaTV女性",{disp}')
    lines.append(f'#EXTVLCOPT:http-referrer=https://www.pandalive.co.kr/play/{uid}')
    lines.append('#EXTVLCOPT:http-origin=https://www.pandalive.co.kr')
    lines.append(f'#KODIPROP:inputstream.adaptive.stream_headers=Origin=https://www.pandalive.co.kr&Referer=https://www.pandalive.co.kr/play/{uid}')
    lines.append('#EXTHTTP:{"Origin":"https://www.pandalive.co.kr","Referer":"https://www.pandalive.co.kr/play/'+uid+'"}')
    lines.append(url)
open("pandatv.m3u","w").write("\n".join(lines)+"\n")
print("live", len(res))
