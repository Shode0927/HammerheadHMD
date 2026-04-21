# HammerheadHMD — プロジェクトコンテキスト

## プロジェクト概要
水中VR（スキューバダイビング的な使用）を想定した頭部装着型デバイス2種の**水中CFD流体力学解析**。

- **Hammerhead**: ハンマーヘッドシャーク形状にインスパイアされた水中VR用カスタムデバイス
- **VR HMD**: Meta Quest 3をベースとした水中対応VRヘッドセット

---

## STLファイル（ローカルパス）
- `C:/Users/shonk/Downloads/hammerhead.stl` — ハンマーヘッド（mm単位、221×115×56 mm、32722 faces）
- `C:/Users/shonk/Downloads/HMD.stl` — VR HMD（mm単位、188×127×100 mm、4014 faces）

---

## 座標系
```
Y+ = 進行方向（前方）/ 水流が最初に当たる面
Y- = 後方
Z+ = 上方向
X  = 横方向（+X=右、-X=左）
水流方向: FLOW_DIR = [0, -1, 0]  (+Y → -Y)
```

---

## ファイル構成
| ファイル | 役割 |
|---|---|
| `cfd_simulation_v2.py` | メイン解析スクリプト（修正ニュートン圧力理論 + ITTC-57） |
| `check_orient_v2.py` | 方向確認図（PolyCollectionで実メッシュ描画） |
| `make_pdf2.py` | PDFレポート生成（fpdf2 + NotoSansJP-VF.ttf） |
| `output/` | 生成済み図・PDF・マークダウン |

出力先: `C:/Users/shonk/cfd_output_v2/`
PDF: `output/CFD_Analysis_Report.pdf`（11ページ、2081 KB）

---

## 解析条件
- 流体: 水（rho=997 kg/m³、nu=1.004e-6 m²/s）
- 流速: U=1.5 m/s
- 手法: 修正ニュートン圧力理論（Cp_max=2.0）+ ITTC-57 乱流摩擦
- 検証姿勢: 直進・ヨー±15度・ピッチ±15度（計5ケース×2モデル）

---

## 主要シミュレーション結果
| 条件 | HH Drag | HMD Drag |
|---|---|---|
| 直進 0/0 | 2.47 N | 25.69 N |
| ヨー +15° | 2.65 N | 24.67 N |
| ヨー -15° | 2.66 N | 24.67 N |
| ピッチ +15°（上） | 3.35 N | 23.79 N |
| ピッチ -15°（下） | 4.77 N | 26.49 N |

- HH は直進時に HMD より **90.4% 抗力が低い**（Cd: 0.421 vs 1.321）
- 正面投影面積: HH 52.2 cm² vs HMD 173.3 cm²（HH が 70% 小）

---

## 物理実装の重要ポイント
```python
# 風上パネルの判定
cos_th = -(normals @ flow_dir)  # 正 = 風上向き
Cp = np.where(cos_th > 0, 2.0 * cos_th**2, -0.1)

# HMD のストラップ除去
keep = dists[mesh.faces].max(axis=1) < 1.6 * median

# スケール自動検出（mm → m）
if m.extents.max() > 2.0:
    m.apply_scale(1e-3)

# 特性長 = Y方向（流れ方向）
L_char = mesh.extents[1]
```

---

## PDF依存関係
- `fpdf2` ライブラリ
- `C:/Windows/Fonts/NotoSansJP-VF.ttf`（日本語フォント）

---

## 使用文脈
- ヨー回転 = **周囲確認・方向転換動作**（スキューバで横を向く）
- ピッチ +15° = 水面方向確認（浮上確認）
- ピッチ -15° = 海底方向確認（探索・観察）
- 通常巡航姿勢 = ピッチ 0度付近

---

## 過去のエラーと解決策
- `IndexError` in HMD orient: `area_faces`（元mesh）と`face_normals`（filtered body）のサイズ不一致 → 問題の行を削除
- 負の抗力値: `cos_theta`の符号反転 → `-(normals @ d)`で修正
- ハンマーヘッド形状の歪み: ConvexHullでなくPolyCollectionで実メッシュを描画
- PDF文字化け: 非BMP Unicode文字を全て除去、ASCII安全な文字のみ使用
