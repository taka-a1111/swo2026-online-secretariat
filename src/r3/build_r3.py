# -*- coding: utf-8 -*-
"""SWOオンライン事務局LP 12月修正（2026-11-30 永田様の修正依頼＋同日の回答3点）
10月納品版（ver1.10）の template.html に、件数を数えた置換で修正を重ねて index.html を作る。
使い方: python3 build_r2.py <出力フォルダ>
"""
import json, re, sys, base64, os

HERE = os.path.dirname(os.path.abspath(__file__))
R2 = os.path.join(os.path.dirname(HERE), "r2")
SRC = os.path.dirname(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
TAG = 'swo2026_online_secretariat_ver2.1 / 2026-12-01'

t = open(os.path.join(SRC, 'template.html'), encoding='utf8').read()

def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, n, old[:80])
    t = t.replace(old, new)

# ---- BUILD_TAG・GAタグ（10/6 納品版と同じ G-75V5K5C3SR） ----
rep('<!-- BUILD_TAG: swo2026_online_secretariat_ver1.10 / 2026-10-01 -->', '<!-- BUILD_TAG: %s -->' % TAG)
rep('<meta name="build-tag" content="swo2026_online_secretariat_ver1.10 / 2026-10-01">',
    '''<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-75V5K5C3SR"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'G-75V5K5C3SR');
</script>
<meta name="build-tag" content="%s">''' % TAG)

# ---- 追加のCSS ----
CSS = '''
/* ===== 2026-12 修正（11/30 永田様のご依頼）：ここから ===== */
section[id]{scroll-margin-top:88px}
/* 1 ヘッダー（公開中のページと同じ並び：ロゴ・社名・メニュー・お問い合わせボタン） */
.site-header{position:sticky;top:0;z-index:100;background:#fff;border-bottom:1px solid #e1e8ed}
.header-inner{max-width:1100px;margin:0 auto;padding:10px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.site-logo{display:flex;align-items:center;gap:12px;text-decoration:none;color:#1a4472;font-weight:700;font-size:18px;white-space:nowrap;letter-spacing:.02em}
.site-logo img{width:auto;height:64px}
.site-logo .swo{margin-left:.35em}
.header-nav ul{display:flex;align-items:center;gap:22px}
.header-nav a{text-decoration:none;color:#1a4472;font-weight:700;font-size:15px;white-space:nowrap}
.header-nav a:hover{color:var(--blue)}
.header-nav .nav-btn{display:inline-block;background:#0b6cb8;color:#fff;padding:7px 16px;border-radius:4px}
.header-nav .nav-btn:hover{color:#fff;background:#0a5a9a}
/* 2 リード文 */
.about-lead{font-size:clamp(18px,calc(2.4*var(--u)),38px);font-weight:700;color:var(--navy);letter-spacing:.03em;margin:calc(-.6*var(--u)) 0 calc(2.6*var(--u)) calc(1.3*var(--u))}
/* 5 お問い合わせボタンのメールアイコン */
.badge svg{width:56%;height:56%;display:block}
/* 6・8 電話番号・メールの枠 */
.cta{margin-bottom:calc(2*var(--u))}
.tel-box,.mail-box{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px 18px;margin:0 auto;padding:14px 20px;border:3px solid var(--navy);border-radius:14px;background:#fff;max-width:860px;text-align:center}
.cta+.tel-box{margin-bottom:calc(3.9*var(--u))}
.box-lbl{display:inline-block;font-size:15px;font-weight:700;color:#fff;background:var(--navy);border-radius:4px;padding:3px 12px;white-space:nowrap}
.tel-num{color:var(--navy);font-size:clamp(26px,calc(3.4*var(--u)),40px);font-weight:900;text-decoration:none;letter-spacing:.03em;white-space:nowrap;line-height:1.2}
.tel-time{font-size:clamp(14px,calc(1.6*var(--u)),18px);font-weight:700;color:#111;white-space:nowrap}
.mail-link{display:block;width:min(100%,480px)}
.mail-link img{width:100%;height:auto}
.contact-boxes{display:grid;gap:16px;margin:0 0 calc(3.9*var(--u))}
.contact-boxes .tel-box,.contact-boxes .mail-box{width:100%;background:#f3f5ff}
.proposal{margin-bottom:calc(2*var(--u))}
/* 3 改行の位置 */
.nobr{display:inline-block}
/* 7 料金（特別割引のプラン）・お支払い期限 */
.plans{grid-template-columns:repeat(4,minmax(0,1fr))}
.plan-special .plan-price .num{font-size:clamp(26px,calc(3.6*var(--u)),56px)}
.plan-special{background:#fff1e8;color:var(--red)}
.plan-special .plan-name{line-height:1.35}
.plan-tag{display:inline-block;margin-top:calc(.6*var(--u));font-size:clamp(14px,calc(1.6*var(--u)),24px);font-weight:900;color:#fff;background:var(--red);border-radius:99px;padding:1px 14px}
.plan-special .plan-price{margin-top:calc(.5*var(--u))}
.plan-special ul{color:#111}
/* 9 F.A.Q. の「こちら」 */
.qa dd a{color:inherit;text-decoration:underline;text-underline-offset:3px}
@media (max-width:1023px){.header-nav li.nav-link{display:none}}
@media (max-width:768px){
  section[id]{scroll-margin-top:70px}
  .header-inner{padding:8px 14px;gap:10px}
  .site-logo{gap:8px;font-size:15px}
  .site-logo img{height:44px}
  .header-nav .nav-btn{padding:6px 10px;font-size:13px}
  .about-lead{margin:-8px 0 20px}
  .cta{margin-bottom:16px}
  .cta+.tel-box{margin-bottom:40px}
  .tel-box,.mail-box{padding:12px 14px;gap:6px 12px}
  .contact-boxes{margin-bottom:40px}
}
@media (max-width:900px){.plans{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:480px){.plan-special .plan-name{font-size:15px;letter-spacing:0}.plan-special .plan-price .num{font-size:26px}.plan-price .unit{display:block;margin:4px 0 0}.plan-special ul{font-size:13px}}
@media (max-width:400px){
  .site-logo{font-size:13px;gap:6px;white-space:normal;line-height:1.3}
  .site-logo img{height:38px}
  .header-nav .nav-btn{padding:5px 8px;font-size:12px}
}
@media print{.site-header{position:static}}
/* ===== 2026-12 修正：ここまで ===== */
</style>'''
rep('</style>', CSS)

# ---- 1 ヘッダー ----
rep('<body>\n\n<main>', '''<body>

<!-- ===== ヘッダー（2026-12 追加） ===== -->
<header class="site-header">
  <div class="header-inner">
    <a class="site-logo" href="#"><img src="{{IMG:logo_saj}}" alt="研究開発支援 サイエンス・アライアンス・ジャパン" width="216" height="200"><span class="site-name"><span class="nobr">Science Web株式会社</span><span class="swo">SWO</span></span></a>
    <nav class="header-nav" aria-label="ページ内メニュー">
      <ul>
        <li class="nav-link"><a href="#about">オンライン事務局とは</a></li>
        <li class="nav-link"><a href="#price">料金案内</a></li>
        <li class="nav-link"><a href="#faq">よくある質問</a></li>
        <li><a class="nav-btn" href="mailto:secretariat@science-web.online">お問い合わせ</a></li>
      </ul>
    </nav>
  </div>
</header>

<main>''')

# ---- 2 「月額定額制の１パッケージ業務委託」 ----
rep('<div class="sec-title"><h2 id="about-title">オンライン事務局とは</h2></div>\n',
    '<div class="sec-title"><h2 id="about-title">オンライン事務局とは</h2></div>\n  <p class="about-lead">月額定額制の１パッケージ業務委託</p>\n')

# ---- 3・4 最後の項目と飛行機のアイコン ----
rep('<li class="item"><img src="{{IMG:hotel_w}}" alt="" width="72" height="72"><div><p class="item-head">新幹線・ホテルの予約</p><p class="item-sub">招へい講演者</p></div></li>',
    '<li class="item"><img src="{{IMG:air_w}}" alt="" width="72" height="72"><div><p class="item-head is-long"><span class="nobr">海外招へい研究者／</span><span class="nobr">連絡・予約・発券</span></p><p class="item-sub">国際線航空券・<span class="nobr">空港出迎え・</span><span class="nobr">交通・ホテル</span></p></div></li>')

# ---- 5 ボタン ----
MAIL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="5" width="19" height="14" rx="1.5"/><path d="M3 6l9 7 9-7"/></svg>'
rep('<a class="btn btn-price" href="#price"><span class="badge" aria-hidden="true">¥</span><span>料金をご案内します</span><span class="arrow" aria-hidden="true">＞</span></a>',
    '<a class="btn btn-price" href="mailto:secretariat@science-web.online"><span class="badge" aria-hidden="true">%s</span><span>お問い合わせはこちら</span><span class="arrow" aria-hidden="true">＞</span></a>' % MAIL_SVG)

TEL = '<p class="tel-box"><span class="box-lbl">電話番号</span><a class="tel-num" href="tel:05035387006">050-3538-7006</a><span class="tel-time">受付時間：（平日10：00～15：00）</span></p>'

# ---- 6 二つのボタンの下に電話番号 ----
rep('''  </div>
</section>

<!-- ===== 料金・サービス内容 ===== -->''', '''  </div>
  %s
</section>

<!-- ===== 料金・サービス内容 ===== -->''' % TEL)

# ---- 7 料金・特別割引（貴社で書き換えやすいよう、金額と日付は文字で記載） ----
old_plans = t[t.index('  <div class="plans">'):t.index('  <h3 class="sub-title">基本サービス・対応条件</h3>')]
assert t.count(old_plans) == 1
new_plans = '''  <!-- ▼料金（ここから）：金額・期間を変えるときは、下の「num」の数字と、特別割引の日付の行を書き換えてください -->
  <div class="plans">
    <div class="plan"><h3 class="plan-name">３ヶ月プラン</h3><p class="plan-price"><span class="num">30,000</span><span class="unit">円 / 月額</span></p><ul><li>・メール送受信</li><li>・Zoomヒアリング</li></ul></div>
    <div class="plan"><h3 class="plan-name">６ヶ月プラン</h3><p class="plan-price"><span class="num">25,000</span><span class="unit">円 / 月額</span></p><ul><li>・メール送受信</li><li>・Zoomヒアリング</li></ul></div>
    <div class="plan"><h3 class="plan-name">年間プラン</h3><p class="plan-price"><span class="num">20,000</span><span class="unit">円 / 月額</span></p><ul><li>・メール送受信</li><li>・Zoomヒアリング</li></ul></div>
    <!-- 特別割引の欄：不要になったら、この div を1つ消してください -->
    <div class="plan plan-special"><h3 class="plan-name"><span class="nobr">脆弱性に勝つ</span><span class="nobr">プラン</span><br>4ヶ月間</h3><p class="plan-tag">特別割引</p><p class="plan-price"><span class="num">100,000</span><span class="unit">円</span></p><ul><li>2026年12月1日から</li><li>2027年3月31日まで</li></ul></div>
  </div>
  <!-- ▲料金（ここまで） -->

  <h3 class="sub-title">お支払い期限</h3>
  <ul class="notes">
    <li>カード決済にて、完了（納品）日から７日間以内にて願います。</li>
    <li>公費払い（銀行振込）は、完了（納品）日から21日間以内の約定とし、別途事務手数料10%を申受けます。</li>
  </ul>

'''
t = t.replace(old_plans, new_plans)

# ---- 8 「大会にあわせた業務プランをご提案します。」の下にメールと電話 ----
rep('  <p class="proposal">大会にあわせた業務プランをご提案します。</p>\n',
    '''  <p class="proposal">大会にあわせた業務プランをご提案します。</p>
  <div class="contact-boxes">
    <p class="mail-box"><span class="box-lbl">メールでのご相談</span><a class="mail-link" href="mailto:secretariat@science-web.online"><img src="{{IMG:mail_secretariat}}" alt="secretariat@science-web.online" width="912" height="96"></a></p>
    %s
  </div>
''' % TEL)

# ---- 10 フッター：電話を追記、「佐藤加奈」を削除 ----
rep('<span class="c-name">佐藤加奈</span>', '')
PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>'
rep('''        <div><span class="c-label">Zoomヒアリング</span><span class="c-text u">月曜〜金曜／10時〜15時</span></div>
      </li>
''', '''        <div><span class="c-label">Zoomヒアリング</span><span class="c-text u">月曜〜金曜／10時〜15時</span></div>
      </li>
      <li>
        %s
        <div><span class="c-label">電話</span><span class="c-text"><a href="tel:05035387006">050-3538-7006</a>　<span class="nobr">受付時間：（平日10：00～15：00）</span></span></div>
      </li>
''' % PHONE_SVG)


# ===== 12/1 永田様の校正（再校 ver2.1） =====
# 修正3 はみ出し：項目の文字を小さくし、枠内に収める（他の項目もそろえる）
rep('/* ===== 2026-12 修正：ここまで ===== */', """/* 12/1 校正：項目の文字を小さくして枠内に収める（両方の枠をそろえる） */
@media (min-width:769px){
  .item-head{font-size:clamp(15px,calc(1.8*var(--u)),27px)}
  .item-sub{font-size:clamp(13px,calc(1.5*var(--u)),23px);letter-spacing:.01em}
  .item-head.is-long{letter-spacing:0}
}
@media (min-width:769px) and (max-width:959px){.item-head.is-long{white-space:normal}}
/* 12/1 校正：フッターの最後の行 */
.footer-copy{margin:0;text-align:center;font-size:13px;letter-spacing:.04em;padding:0 16px calc(1.6*var(--u));color:#fff}
/* ===== 2026-12 修正：ここまで ===== */""")

rep('<p class="item-head is-long">請求書発行／経費精算／記帳補助</p>', '<p class="item-head is-long"><span class="nobr">請求書発行／</span><span class="nobr">経費精算／</span><span class="nobr">記帳補助</span></p>')
rep('<p class="item-sub">運営委員会・組織委員会から外注先</p>', '<p class="item-sub">運営委員会・<span class="nobr">組織委員会から</span><span class="nobr">外注先</span></p>')
rep('<p class="item-sub">主催者・運営委員会・組織委員会</p>', '<p class="item-sub">主催者・<span class="nobr">運営委員会・</span><span class="nobr">組織委員会</span></p>')
# ご確認1：2つ目の項目を原稿どおり
rep('<li class="item"><img src="{{IMG:mail_w}}" alt="" width="72" height="72"><div><p class="item-head">メール対応</p><p class="item-sub">参加登録者</p></div></li>',
    '<li class="item"><img src="{{IMG:web_w}}" alt="" width="72" height="72"><div><p class="item-head">ウェブ更新&ensp;/&ensp;<span class="nobr">修正・削除</span></p><p class="item-sub">主催者・<span class="nobr">運営委員会・</span><span class="nobr">制作先</span></p></div></li>')
# ご確認2：フッターの最後の行
rep('<p class="footer-band">Science Web株式会社<span class="band-swo">ＳＷＯ</span></p>',
    '<p class="footer-band">Science Web株式会社<span class="band-swo">ＳＷＯ</span></p>\n  <p class="footer-copy">© Science Web株式会社 All Rights Reserved.</p>')

# ---- 9 F.A.Q.（原稿の8問に差し替え。費用は回答「詳細はこちら」→料金へ） ----
faq = [
 ("初めてでも相談できますか？", "準備内容が決まっていなくても大丈夫です。", ["お話を伺い、必要な事務作業と準備の進め方を一緒に整理します。"]),
 ("どこまで任せられますか？", "ご希望に合わせて、幅広い事務業務に対応します。", ["お問い合わせ対応、資料作成、請求・入金管理、海外研究者の渡航・宿泊手配など、ご希望に合わせて対応します。"]),
 ("費用はいくらですか？", '詳細は<a href="#price">こちら</a>をごらんください。', ["業務内容や期間を伺い、必要な業務に合わせてお見積もりします。"]),
 ("いつ相談すればよいですか？", "開催が決まった段階からご相談いただけます。", ["参加登録の受付開始など、業務が増える前のご相談がおすすめです。"]),
 ("直前でも依頼できますか？", "まずは開催日とお困りのことをお聞かせください。", ["残りの期間で対応できる作業を整理し、ご案内します。"]),
 ("一部の業務だけ頼めますか？", "はい。必要な業務だけご依頼いただけます。", ["参加登録者へのメール対応や請求・入金管理など、必要な業務だけご依頼いただけます。"]),
 ("主催者側の対応も必要ですか？", "日々の事務作業は、ご相談のうえ決定した範囲で進めます。", ["大会の方針や予算など、主催者側での判断が必要な事項については、ご確認・ご判断をお願いいたします。"]),
 ("相談前に資料は必要ですか？", "事前に資料をそろえる必要はありません。", ["開催概要や前回大会の資料があれば参考にしながら、必要な情報は相談時に確認します。"]),
]
blocks = []
for q, a, subs in faq:
    sub = ''.join('<span class="sub">%s</span>' % x for x in subs)
    blocks.append('      <dl class="qa"><dt><span class="mark">Q</span><span>%s</span></dt><dd><span class="mark">A</span><span><span>%s</span>%s</span></dd></dl>' % (q, a, sub))
strip = lambda s: re.sub(r'<[^>]+>', '', s)
ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a) + "".join(subs)}} for q, a, subs in faq]}

imgs = json.load(open(os.path.join(SRC, 'imgs.json')))
for name, fn in [('web_w', 'web_w.png'), ('air_w', 'air_w.png'), ('logo_saj', 'logo_saj.png'), ('mail_secretariat', 'mail_secretariat.png')]:
    imgs[name] = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(HERE if fn=='web_w.png' else R2, fn), 'rb').read()).decode()

s = t.replace('{{FAQ}}', '\n'.join(blocks)).replace('{{JSONLD}}', json.dumps(ld, ensure_ascii=False, indent=1))
for k, v in imgs.items():
    s = s.replace('{{IMG:%s}}' % k, v)
assert '{{' not in s
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8').write(s)
print(len(s.encode()) // 1024, 'KB', TAG)
