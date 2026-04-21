"""PDF Report — CFD Analysis Swimming HMD Devices"""
from fpdf import FPDF, XPos, YPos
import os

FONT  = "C:/Windows/Fonts/NotoSansJP-VF.ttf"
ODIR  = "C:/Users/shonk/cfd_output_v2"
OPDF  = f"{ODIR}/CFD_Analysis_Report.pdf"
IMGS  = {
    "hh_ori":  f"{ODIR}/orient_v2_hammerhead.png",
    "hmd_ori": f"{ODIR}/orient_v2_hmd.png",
    "fig1":    f"{ODIR}/fig1_force_vs_angle.png",
    "fig2":    f"{ODIR}/fig2_moments.png",
    "fig3":    f"{ODIR}/fig3_area_drag.png",
    "fig4":    f"{ODIR}/fig4_streamlines.png",
}

class R(FPDF):
    def __init__(self):
        super().__init__("P","mm","A4")
        self.add_font("J","",FONT)
        self.set_auto_page_break(True,20)

    def header(self):
        if self.page_no()==1: return
        self.set_font("J",size=7.5); self.set_text_color(140,140,140)
        self.cell(0,5,"水中CFD解析レポート  —  ハンマーヘッド vs VR HMD",
                  new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.set_draw_color(200,200,200); self.set_line_width(0.2)
        self.line(self.l_margin,self.get_y(),self.w-self.r_margin,self.get_y())
        self.ln(2); self.set_text_color(0,0,0)

    def footer(self):
        if self.page_no()==1: return
        self.set_y(-13)
        self.set_font("J",size=7.5); self.set_text_color(140,140,140)
        self.set_draw_color(200,200,200); self.set_line_width(0.2)
        self.line(self.l_margin,self.get_y(),self.w-self.r_margin,self.get_y())
        self.ln(1); self.cell(0,5,f"— {self.page_no()} —",align="C")
        self.set_text_color(0,0,0)

    def sec(self,n,t):
        self.ln(4)
        self.set_fill_color(22,60,145); self.set_text_color(255,255,255)
        self.set_font("J",size=13)
        self.cell(0,9,f"  {n}. {t}",fill=True,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.set_text_color(0,0,0); self.ln(3)

    def sub(self,t):
        self.set_font("J",size=10.5); self.set_text_color(22,60,145)
        self.set_fill_color(228,236,255)
        self.cell(0,7,f"  {t}",fill=True,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.set_text_color(0,0,0); self.ln(2)

    def body(self,t,sz=9.5,ind=0):
        self.set_font("J",size=sz); self.set_x(self.l_margin+ind)
        self.multi_cell(self.w-self.l_margin-self.r_margin-ind,5.5,t,
                        new_x=XPos.LMARGIN,new_y=YPos.NEXT)

    def bul(self,t,sz=9.2):
        self.set_font("J",size=sz); self.set_x(self.l_margin+4)
        self.multi_cell(self.w-self.l_margin-self.r_margin-6,5.3,
                        f"● {t}",new_x=XPos.LMARGIN,new_y=YPos.NEXT)

    def pic(self,key,w=185,cap=None):
        p=IMGS.get(key,key)
        if not os.path.exists(p): return
        self.image(p,x=(self.w-w)/2,w=w)
        if cap:
            self.set_font("J",size=7.8); self.set_text_color(80,80,80)
            self.cell(0,5,cap,new_x=XPos.LMARGIN,new_y=YPos.NEXT,align="C")
            self.set_text_color(0,0,0)
        self.ln(2)

    def tbl(self,heads,rows,ws=None,hc=(22,60,145),ac=(235,242,255)):
        u=self.w-self.l_margin-self.r_margin
        if ws is None: ws=[u/len(heads)]*len(heads)
        self.set_font("J",size=8.5); self.set_fill_color(*hc)
        self.set_text_color(255,255,255); self.set_draw_color(180,180,180)
        self.set_line_width(0.2)
        for h,w in zip(heads,ws):
            self.cell(w,7.5,h,border=1,align="C",fill=True)
        self.ln(); self.set_text_color(0,0,0)
        for ri,row in enumerate(rows):
            self.set_fill_color(*(ac if ri%2==0 else (255,255,255)))
            for ci,(v,w) in enumerate(zip(row,ws)):
                self.cell(w,6.8,str(v),border=1,
                          align="L" if ci==0 else "R",fill=True)
            self.ln()
        self.ln(2)

    def mbox(self,title,items,bg,tc):
        bw=self.w-self.l_margin-self.r_margin
        self.set_fill_color(*tc); self.set_text_color(255,255,255)
        self.set_font("J",size=10)
        self.cell(bw,8,f"  {title}",fill=True,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.set_fill_color(*bg)
        for it,ib in items:
            self.set_x(self.l_margin); self.set_text_color(*tc)
            self.set_font("J",size=9)
            self.cell(bw,6.2,f"  >> {it}",fill=True,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
            self.set_text_color(40,40,40); self.set_font("J",size=8.5)
            self.set_x(self.l_margin+5)
            self.multi_cell(bw-5,5.2,ib,fill=True,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.set_draw_color(200,200,200); self.set_line_width(0.2); self.ln(2)

    def sumbox(self,t):
        bw=self.w-self.l_margin-self.r_margin
        self.set_fill_color(234,241,255); self.set_draw_color(22,60,145)
        self.set_line_width(0.7)
        self.rect(self.l_margin,self.get_y(),bw,34,style="FD")
        self.ln(3)
        self.set_font("J",size=10); self.set_text_color(22,60,145)
        self.cell(0,6,"  ■  結論",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.set_font("J",size=9); self.set_text_color(30,30,30)
        self.set_x(self.l_margin+4)
        self.multi_cell(bw-8,5.3,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.set_line_width(0.2); self.set_draw_color(200,200,200)

p=R()

# ── Cover ─────────────────────────────────────────────────────────────────────
p.add_page()
p.set_fill_color(18,52,125); p.rect(0,0,210,58,style="F")
p.set_fill_color(240,244,255); p.rect(0,58,210,179,style="F")
p.set_y(16); p.set_font("J",size=21); p.set_text_color(255,255,255)
p.cell(0,12,"水中CFD 流体力学解析レポート",align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
p.set_font("J",size=12)
p.cell(0,8,"頭部装着型デバイス  —  ハンマーヘッド vs VR HMD",align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
p.set_y(70); p.set_font("J",size=10); p.set_text_color(22,60,145)
p.cell(0,7,"Hydrodynamic Performance Comparison for Underwater VR Devices",
       align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
p.set_y(82); p.set_draw_color(22,60,145); p.set_line_width(0.8)
p.line(30,p.get_y(),180,p.get_y()); p.ln(5)
for lbl,val in [
    ("解析対象",  "ハンマーヘッド形状デバイス  /  VR HMD（Quest 3）"),
    ("流体条件",  "水  rho=997 kg/m3   nu=1.004e-6 m2/s   U=1.5 m/s"),
    ("解析手法",  "修正ニュートン圧力理論  +  ITTC-57 乱流摩擦モデル（パネル法）"),
    ("検証姿勢",  "直進・ヨー+/-15度・ピッチ+/-15度（計5ケース×2モデル）"),
    ("座標系",    "Y+ = 進行方向（前方）   Z+ = 上方向   X = 横方向"),
    ("作成日",    "2026年4月21日"),
]:
    p.set_x(35); p.set_font("J",size=9.5)
    p.set_text_color(22,60,145); p.cell(42,7,f"{lbl}：")
    p.set_text_color(35,35,35); p.multi_cell(0,7,val,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
p.set_y(222); p.set_draw_color(160,160,160); p.set_line_width(0.3)
p.line(25,p.get_y(),185,p.get_y()); p.ln(3)
p.set_font("J",size=7.5); p.set_text_color(120,120,120)
p.multi_cell(0,4.5,
    "※ 本解析はパネル法（修正ニュートン圧力理論）による工学的推定値です。乱流剥離・ウェイク・"
    "流体構造連成は考慮していないため、OpenFOAM等のフルNavier-Stokesソルバーによる検証を推奨します。",
    align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
p.set_text_color(0,0,0)

# ── 1. Model Overview ─────────────────────────────────────────────────────────
p.add_page()
p.sec("1","モデル概要・形状と座標系")
p.body("両モデルとも Y+ 方向が水の進行方向（正面）、Z+ が上方向に設定されています。"
       "水流はモデルの正面（+Y側）に当たり、背面（-Y側）へ抜けていきます。")
p.ln(2)
p.sub("1-1  ハンマーヘッド（Hammerhead Device）")
p.pic("hh_ori",w=185,cap="図1-1  ハンマーヘッド 3面図（左：上面 / 中：正面（水衝突面）/ 右：側面）")
p.sub("1-2  VR HMD（Quest 3）")
p.pic("hmd_ori",w=185,cap="図1-2  VR HMD 3面図（左：上面 / 中：正面（水衝突面）/ 右：側面）")

# ── 2. Geometry ───────────────────────────────────────────────────────────────
p.add_page()
p.sec("2","形状特性と流体力学パラメータ比較")
p.sub("2-1  基本形状寸法比較")
p.tbl(["項目","ハンマーヘッド","VR HMD","比率・備考"],
    [["横幅 X方向","22.1 cm","18.0 cm","HH が 23% 広い"],
     ["前後長 Y方向（流れ方向）","11.5 cm","10.6 cm","ほぼ同等"],
     ["高さ Z方向"," 5.6 cm","10.0 cm","HMD が 79% 高い"],
     ["正面投影面積（直進0度）","52.2 cm2","173.3 cm2","HH が 70% 小さい  ★"],
     ["全濡れ面積","421.6 cm2","715.5 cm2","HH が 41% 小さい"],
     ["レイノルズ数","1.72e+05","1.59e+05","ほぼ同等"],
     ["ITTC-57 摩擦係数 Cf","0.00716","0.00732","ほぼ同等"],
     ["抗力係数 Cd（直進）","0.421","1.321","HH が 68% 低い  ★★"]],
    ws=[60,34,34,62])
p.body("▶ 正面投影面積の 70% 削減が、すべての力学的優位性の根本原因です。\n"
       "▶ HMD Cd=1.321 は直方体に近い値（典型値：1.0〜1.5）。\n"
       "▶ HH  Cd=0.421 は扁平翼型として理想的な範囲内です。")
p.ln(3)
p.sub("2-2  座標系・水流方向の定義")
p.tbl(["軸","方向","説明"],
    [["Y+","進行方向（前方）","水流が最初に当たる面 / 潜水前進方向"],
     ["Y-","後方","デバイス背面 / 水流の出口側"],
     ["Z+","上方向","頭頂部方向"],
     ["X","横方向（左右）","+X = 右側、-X = 左側"]],
    ws=[16,48,126])

# ── 3. Results Table ──────────────────────────────────────────────────────────
p.add_page()
p.sec("3","シミュレーション結果  —  全ケース比較表")
p.tbl(["姿勢条件","モデル","Drag(N)","Lift(N)","Side(N)","My(Nm)","Mz(Nm)","A(cm2)"],
    [["直進 0/0","Hammerhead"," 2.47","-1.13"," 0.01","-0.005"," 0.000","52.2"],
     ["直進 0/0","VR HMD","25.69","-2.12","-0.01","-0.002"," 0.000","173.3"],
     ["ヨー +15","Hammerhead"," 2.65","-0.87","-0.51","-0.023","-0.039","—"],
     ["ヨー +15","VR HMD","24.67","-1.91","+2.31","+0.015","+0.146","—"],
     ["ヨー -15","Hammerhead"," 2.66","-1.35","+0.50","+0.008","+0.017","—"],
     ["ヨー -15","VR HMD","24.67","-1.92","-2.31","-0.020","-0.020","—"],
     ["ピッチ+15(上)","Hammerhead"," 3.35","+4.03","-0.22","-0.004"," 0.010","—"],
     ["ピッチ+15(上)","VR HMD","23.79","-2.86"," 0.01","-0.005"," 0.000","—"],
     ["ピッチ-15(下)","Hammerhead"," 4.77","-5.91","+0.24","-0.006"," 0.010","—"],
     ["ピッチ-15(下)","VR HMD","26.49","-0.73"," 0.02"," 0.000"," 0.000","—"]],
    ws=[27,27,19,19,19,17,17,18],hc=(18,52,125))
p.body("Drag(正)=前進抵抗   Lift(正)=上向き揚力   Side(正)=右向き横力\n"
       "My=ピッチモーメント（X軸まわり）   Mz=ヨーモーメント（Z軸まわり）\n"
       "A=正面投影面積（直進時のみ計測）")

# ── 4. Graphs ─────────────────────────────────────────────────────────────────
p.add_page()
p.sec("4","グラフによる可視化")
p.sub("4-1  角度別 抗力・揚力・モーメント変化")
p.pic("fig1",w=185,cap="図4-1  ヨー角・ピッチ角に対する各力・モーメントの変化（6パネル）")
p.sub("4-2  モーメント比較（全5条件）")
p.pic("fig2",w=185,cap="図4-2  全条件のロール・ピッチ・ヨーモーメント棒グラフ")
p.add_page()
p.sub("4-3  正面投影面積と抗力内訳（圧力 / 摩擦）")
p.pic("fig3",w=185,cap="図4-3  (左) 正面投影面積比較   (右) 抗力の圧力成分と摩擦成分への分解")
p.sub("4-4  流線概念図（直進0度・側面視および上面視）")
p.pic("fig4",w=185,cap="図4-4  水流がモデル周囲を流れる様子の概念図（上段：側面視 / 下段：上面視）")

# ── 5. Detailed Analysis ──────────────────────────────────────────────────────
p.add_page()
p.sec("5","条件別 詳細分析")
p.sub("5-1  直進時（ヨー0度・ピッチ0度）— 最重要ケース")
p.tbl(["指標","Hammerhead","VR HMD","差（HH優位率）"],
    [["抗力 Drag"," 2.47 N","25.69 N","HH が 90.4% 低い"],
     ["揚力 Lift","-1.13 N","-2.12 N","両者とも下向き"],
     ["抗力係数 Cd","0.421","1.321","HH が 68.1% 低い"],
     ["正面投影面積","52.2 cm2","173.3 cm2","HH が 69.9% 小さい"],
     ["体幹ピッチモーメント(Drag x 0.3m)","0.74 Nm","7.71 Nm","HH が 90.4% 小さい"]],
    ws=[68,28,28,66])
p.bul("抗力差は約 23 N（2.3 kgf）。VR HMD は直進するだけで 23 N の水の壁を常時押し続けている。")
p.bul("Cd=1.321（HMD）は箱型物体の典型値（1.0〜1.5）。HH の Cd=0.421 は翼型として優秀な値。")
p.bul("体幹ピッチモーメント差（7.71 vs 0.74 Nm）：HMD は頸椎疲労閾値（2〜5 Nm）を超過している。")
p.ln(2)
p.sub("5-2  ヨー回転（+/-15度）— 周囲確認・方向転換動作")
p.tbl(["指標","HH +15度","HMD +15度","HH 優位率"],
    [["抗力 Drag"," 2.65 N","24.67 N","−89.3%"],
     ["横力 |Side Force|"," 0.51 N"," 2.31 N","−77.7%"],
     ["ヨーモーメント |Mz|","0.039 Nm","0.146 Nm","−73.2%"],
     ["0度比での抗力変化率","+7%増","−4%減","—"]],
    ws=[64,32,32,62])
p.bul("横力：HMD=2.31 N vs HH=0.51 N（77% 小）→ 周囲確認のために横を向いたとき、体が横にブレる力が 1/4 以下。")
p.bul("ヨーモーメント：HMD=0.146 Nm vs HH=0.039 Nm（73% 小）→ 胸鎖乳突筋の回転抵抗が約 1/4。水中VRでの長時間探索でも首への累積負担が少ない。")
p.bul("水中VR使用中の頭部旋回（周囲スキャン・ナビゲーション確認）は頻繁に発生する。HH はその都度の横力・ヨーモーメントが小さく、自然な動作を妨げない。")
p.bul("HH はヨー時に抗力が +7% 増（HMD は逆に減少）。翼状突起が斜め流れで抵抗源になるため。絶対値は依然 HH が圧倒的に低い。")
p.ln(2)
p.sub("5-3  ピッチ回転（+/-15度）— 上向き・下向き")
p.tbl(["指標","HH +15(上)","HMD +15(上)","HH -15(下)","HMD -15(下)"],
    [["抗力 Drag"," 3.35 N","23.79 N"," 4.77 N","26.49 N"],
     ["揚力 Lift","+4.03 N(上)","-2.86 N(下)","-5.91 N(下)","-0.73 N(下)"],
     ["|My| Nm","0.004","0.005","0.006","0.000"],
     ["0度比抗力変化","+36%","−7%","+93%","+3%"]],
    ws=[42,34,34,34,30])
p.bul("上向き（+15度）で HH に +4.03 N の上向き揚力が発生 → 顔を上げると頭部が浮こうとする。")
p.bul("下向き（-15度）で HH に -5.91 N の大きな下向き力 → 顔を下に向けると頭部が沈もうとする。")
p.bul("HH の抗力はピッチ-15度で 0度比 +93% 増。水中VRの水平巡航姿勢（0度付近）では 2.47 N だが、海底探索で下を向くシーンでは実効抗力が増加する。")
p.bul("HMD はピッチ変化に対してロバスト（抗力変化 +3% のみ）で、姿勢によらず安定した抵抗特性。")

# ── 6. Merits/Demerits ────────────────────────────────────────────────────────
p.add_page()
p.sec("6","ハンマーヘッドのメリット・デメリット")
p.mbox("メリット（ハンマーヘッドの優位点）",
    [("① 直進抗力が 90% 低い — 最大のメリット",
      "直進時の抗力：2.47 N vs 25.69 N。差は約 23 N（2.3 kgf の常時負荷差）。"
      "Cd=0.421 の扁平翼型プロファイルにより正面投影面積を 70% 削減（52.2 vs 173.3 cm2）。"
      "毎ストロークのエネルギー消費を直接削減し、スピードと持久力の両面に貢献する。"),
     ("② 周囲確認・方向転換時の首回転負荷が 73% 小さい",
      "ヨーモーメント Mz：0.039 Nm vs 0.146 Nm。頸部回転筋（胸鎖乳突筋・頸板状筋）の負担が約 1/4。"
      "水中VRでの長時間潜水における周囲スキャン・ナビゲーション確認での累積疲労リスクが大幅に低減される。"),
     ("③ 体幹への伝達モーメントが 90% 小さい",
      "体幹ピッチモーメント（Drag×0.3m）：0.74 Nm vs 7.71 Nm。"
      "HMD は頸椎疲労閾値（2〜5 Nm）を超過しているのに対し、HH は余裕がある。"
      "体幹・腰部筋（脊柱起立筋・多裂筋）の持続的緊張が少なく、長距離使用に適している。"),
     ("④ 横力が小さく直進性が高い",
      "ヨー時の横力：0.51 N vs 2.31 N（77.7% 小）。頭を横に向けても体軸がずれにくい。"
      "水中ナビゲーション・サイト確認時の直進性維持に有利で、体幹筋の不要な安定化収縮を抑制できる。"),
     ("⑤ 全体的に濡れ面積・摩擦抵抗が小さい",
      "全表面積 421.6 vs 715.5 cm2（41% 小）。摩擦抵抗成分も HH が低く、高速域でも有利。")],
    bg=(230,248,236),tc=(16,108,52))
p.mbox("デメリット（ハンマーヘッドの課題点）",
    [("① ピッチ角変化で抗力が大きく変動する — 最大の課題",
      "ピッチ-15度（下向き）で抗力が 0度比 +93% 増加（2.47→4.77 N）。"
      "水中VRの通常巡航姿勢（0度付近）は最適だが、海底探索で下を向くシーンでは実効抗力が約 2 倍になる可能性がある。"
      "HMD はピッチ変化でも +3% と安定（抗力のピッチ感受性が低い）。"),
     ("② 大きな揚力変動（扁平翼型断面の宿命）",
      "上向き+15度で +4.03 N（頭が浮こうとする）、下向き-15度で -5.91 N（頭が沈もうとする）。"
      "揚力変動幅は約 10 N で、頸部屈伸筋（後頭下筋群・胸鎖乳突筋）に"
      "姿勢維持の余分な負担をかける。HMD の揚力変動は -0.73〜-2.86 N と小さく安定している。"),
     ("③ ヨー時の抗力がわずかに増加する",
      "ヨー+/-15度で抗力 +7% 増（HMD は逆に -4% 減）。"
      "翼状突起が水流と角度を持つと局所的な抵抗源になる。絶対値では依然 HH が低いが、"
      "より大きなヨー角では非線形に悪化する可能性がある。"),
     ("④ 横幅が広く、大きなヨー角でのリスクがある",
      "X 方向 22.1 cm（HMD より 23% 広い）。+/-15度では大きな問題はないが、"
      "+/-30度以上の大きなヨー角では横断面積増大により抵抗が非線形に増す可能性がある。")],
    bg=(255,236,236),tc=(145,22,22))

# ── 7. Biomechanics ───────────────────────────────────────────────────────────
p.add_page()
p.sec("7","バイオメカニクス考察  —  人体への影響")
p.sub("7-1  頸部（首）への負荷評価")
p.tbl(["評価項目","Hammerhead","VR HMD","参照基準値"],
    [["直進時の体幹ピッチモーメント(Drag x 0.3m)","0.74 Nm","7.71 Nm","疲労閾値：2〜5 Nm"],
     ["ヨー時のヨーモーメント |Mz| (+/-15度)","0.039 Nm","0.146 Nm","最大随意：10〜15 Nm"],
     ["ピッチ-15度時の揚力","-5.91 N","-0.73 N","頭部重量：約 40〜50 N"]],
    ws=[84,24,24,58])
p.bul("VR HMD の体幹ピッチモーメント（7.71 Nm）は長時間潜水での頸椎疲労閾値（2〜5 Nm）を超過。"
      "30 分以上の連続潜水では頸部伸筋（頭板状筋・後頭下筋群）の疲労が問題となる。")
p.bul("Hammerhead の 0.74 Nm は閾値を大きく下回り、長時間の水中VRコンテンツ視聴・潜水ナビゲーションに適している。")
p.bul("ピッチ-15度時の HH 揚力（-5.91 N）は頭部重量の約 12% に相当する付加荷重。"
      "頸部屈曲に対して後頭下筋群が追加の等尺性収縮を要求される。")
p.ln(2)
p.sub("7-2  周囲確認・方向転換動作時の頸部回転筋 累積負荷")
p.bul("水中VRでは周囲環境の確認・ナビゲーション・コンテンツ視聴のため、頭部のヨー回転が頻繁に発生する（ここでは±15度の中間域を検証）。")
p.bul("30分間の潜水で推定 120〜200 回の頭部旋回動作を行うとした場合の積算ヨーモーメント：\n"
      "  HH  ：0.039 × 160 ≈ 6.2 Nm・回\n"
      "  HMD ：0.146 × 160 ≈ 23.4 Nm・回（約 3.7 倍）\n"
      "  胸鎖乳突筋・頸板状筋の反復収縮疲労（DOMS）リスクは HMD で著しく高い。")
p.ln(2)
p.sub("7-3  体幹・コア筋群への影響")
p.bul("ヨー時の横力（2.31 N vs 0.51 N）が大きいほど体幹の側屈・回旋安定筋"
      "（腹斜筋・多裂筋・腰方形筋）の等尺性収縮が必要となり、潜水効率を低下させる。")
p.bul("HMD の抗力（25.69 N）は体幹を後方に傾ける力（7.71 Nm）を生む。脊柱起立筋・多裂筋が"
      "常時このモーメントを補償し続けなければならない。HH の 0.74 Nm では体幹筋への"
      "要求がほぼゼロで、フィン推進・姿勢制御への集中が可能。")
p.ln(2)
p.sub("7-4  揚力変動が姿勢制御に与える影響")
p.tbl(["ピッチ条件","HH 揚力","HMD 揚力","体幹への主な影響"],
    [["0度（直進）","-1.13 N（下）","-2.12 N（下）","両者とも軽微な沈み傾向"],
     ["+15度（上向き）","+4.03 N（上）","-2.86 N（下）","HH：浮力補助 / HMD：依然沈み方向"],
     ["-15度（下向き）","-5.91 N（下）","-0.73 N（下）","HH：強い沈み力 → 体幹代償必要"]],
    ws=[34,36,36,84])
p.bul("HMD は全姿勢で下向き揚力が一定。予測しやすいが常に浮力を消費している。")
p.bul("HH は上向き時に正の揚力（+4.03 N）が発生 → 水面方向（浮上確認）を向くとき、水流が頭部を持ち上げる方向に補助する。")
p.bul("HH の下向き時の揚力（-5.91 N）は頭部を沈める力として働く。海底探索・観察姿勢では頸部屈曲を維持するために後頭下筋群の追加収縮が必要。")

# ── 8. Summary ────────────────────────────────────────────────────────────────
p.add_page()
p.sec("8","総合評価・設計提言")
p.sub("8-1  総合スコア（定性評価）")
p.tbl(["評価項目","Hammerhead","VR HMD","重要度"],
    [["直進時の抗力低減","優（90%低）","×","[5/5]"],
     ["周囲確認時の頸部モーメント","優（73%低）","条件付き可","[4/5]"],
     ["体幹疲労リスク（長距離）","優 低リスク","× 高リスク","[5/5]"],
     ["直進性（横ブレ抑制）","優（77%小）","条件付き可","[4/5]"],
     ["姿勢変化への抵抗安定性","条件付き可（変動大）","良 安定","[3/5]"],
     ["揚力の安定性","条件付き可（変動大）","良 安定","[3/5]"],
     ["ヨー時の抗力安定性","条件付き可（+7%増）","良（−4%減）","[2/5]"]],
    ws=[68,36,34,22])
p.sub("8-2  用途別推奨度")
p.tbl(["用途","Hammerhead","VR HMD","推奨理由"],
    [["水中観光・サイトシーイング","強く推奨","×","抗力 90% 減でフィン負担大幅軽減"],
     ["長時間VRコンテンツ視聴（30分+）","強く推奨","×","体幹・頸部疲労リスクが大幅低減"],
     ["水中ナビゲーション・探索","推奨","条件付き可","頭部旋回時の横力小で直進性維持"],
     ["ケーブダイビング・狭所探索","推奨","条件付き可","横幅に注意、抗力優位は有効"],
     ["海底観察（下向き姿勢多い）","条件付き可","良","ピッチ-15度での抗力増加に注意"]],
    ws=[48,26,26,90])
p.sub("8-3  ハンマーヘッド設計改善の方向性")
p.bul("ピッチ感度の低減：断面形状を対称翼型（NACA00XX相当）に近づけることで揚力変動を抑制可能。"
      "現在の非対称断面がピッチ±15度での大きな揚力変動（約±5 N）を生んでいる。")
p.bul("側面形状の最適化：翼状突起側面に後退角を付与することでヨー時の抗力増加（+7%）を抑制可能。")
p.bul("水中VR巡航姿勢（ピッチ 0度付近）への最適化：現設計はすでに 0度で最適に近い。"
      "海底探索シーン（ピッチ約-10〜-20度）での使用が多い場合は、キャンバー角の微調整を検討すべき。")
p.bul("下向き時の揚力（-5.91 N）対策：後縁形状の非対称修正またはデバイス重心位置の調整により"
      "負の揚力を低減し、海底探索姿勢での頸部・体幹負担を減らせる。")
p.ln(2)
p.sub("8-4  設計目標値（水中VR用デバイスの推奨スペック）")
p.tbl(["指標","現HH値","現HMD値","目標値（水中VR用）"],
    [["抗力係数 Cd（直進）","0.421","1.321","≤ 0.40"],
     ["体幹ピッチモーメント","0.74 Nm","7.71 Nm","≤ 0.50 Nm"],
     ["|Mz| ヨー+/-15度","0.039 Nm","0.146 Nm","≤ 0.030 Nm"],
     ["ピッチ感度（-15度/0度）","+93%","+3%","≤ +20%"],
     ["揚力変動幅（+/-15度範囲）","±5 N","±2 N","≤ ±2 N"]],
    ws=[68,28,28,66])
p.ln(2)
p.sumbox(
    "ハンマーヘッド形状は「水中VRデバイスとして根本的に正しい設計方向性」を持ちます。"
    "直進時 90% の抗力削減と体幹疲労リスクの大幅低減は、長時間潜水・水中VRコンテンツ視聴双方において"
    "決定的な優位性です。改善すべき課題（ピッチ感度・揚力変動）は形状微調整により対処可能であり、"
    "現状でも実用レベルの性能を示しています。VR HMD との比較において、"
    "水中VR専用デバイスとしての設計思想の差が数値に明確に現れています。"
    "次のステップとして、実際の潜水使用姿勢（ピッチ 0〜-15度）での実測検証と"
    "OpenFOAM による高精度 CFD 解析を推奨します。")

p.output(OPDF)
print(f"PDF saved : {OPDF}")
print(f"Size      : {os.path.getsize(OPDF)/1024:.0f} KB")
print(f"Pages     : {p.page}")
