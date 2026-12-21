# PandaTV 女性主播 m3u 生成器（GitHub Actions 每5分钟运行）
# 只包含未登录可公开观看的房间；19+/密码/付费房接口会拒绝，不绕过。
import json, urllib.parse, urllib.request, concurrent.futures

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

def one(item):
    name, uid = item
    try:
        body = urllib.parse.urlencode({"action":"watch","userId":uid,"password":"","shareLinkType":""}).encode()
        req = urllib.request.Request("https://api.pandalive.co.kr/v1/live/play", data=body, headers={
            "User-Agent":"Mozilla/5.0","Origin":"https://www.pandalive.co.kr",
            "Referer":f"https://www.pandalive.co.kr/play/{uid}"})
        d = json.load(urllib.request.urlopen(req, timeout=15))
        m = d.get("media") or {}
        if d.get("result") and m.get("isLive") and not m.get("isAdult") and not m.get("isPw"):
            return name, uid, d["PlayList"]["hls"][0]["url"]
    except Exception:
        pass
    return None

with concurrent.futures.ThreadPoolExecutor(8) as ex:
    res = [r for r in ex.map(one, ROOMS) if r]
lines = ["#EXTM3U"]
for name, uid, url in res:
    lines.append(f'#EXTINF:-1 tvg-id="{uid}" group-title="PandaTV女性",{name}')
    lines.append(f'#EXTVLCOPT:http-referrer=https://www.pandalive.co.kr/play/{uid}')
    lines.append('#EXTVLCOPT:http-origin=https://www.pandalive.co.kr')
    lines.append(f'#KODIPROP:inputstream.adaptive.stream_headers=Origin=https://www.pandalive.co.kr&Referer=https://www.pandalive.co.kr/play/{uid}')
    lines.append('#EXTHTTP:{"Origin":"https://www.pandalive.co.kr","Referer":"https://www.pandalive.co.kr/play/'+uid+'"}')
    lines.append(url)
open("pandatv.m3u","w").write("\n".join(lines)+"\n")
print("live", len(res))
