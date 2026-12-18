# SESSION 1 — RESEARCH & OPTIMIZATION OF ADDITIVES FOR SiO2-BASED FINAL POLISHING SLURRY (v2)

> HOGV – PE Polishing · RS-F (FP) · **Phiên bản 2** · 2026-12-18
> **Thay thế v1** (`S1_Additive_SiO2_FP_Slurry.md`, giữ để truy vết). v2 cập nhật theo:
> - item mục tiêu **HPG1**;
> - baseline D20 có **PC2508C-X3**;
> - dữ liệu P.rate và W50;
> - patent D14 và patent Kao US 9,053,736 **đã đọc bản gốc**, trong đó có bảng so sánh 11 polymer.
>
> Báo cáo tổng hợp kế hoạch: `S1_Final_HPG1_Additive_Report.md`. Protocol R1/R2: `S02_Round2_HPG1.md`. R6: `S02_R6_Run_Sheet.md`. Template: `templates/S1_HPG1_Data_Templates.xlsx`.
>
> **Phạm vi:** chỉ hệ SiO2. Không dùng kết quả CeO2 để suy luận. Polishing program **khóa** ở Ref hiện hành trong mọi test của Session 1. Không bịa tài liệu hay dữ liệu, không đặt nồng độ tùy ý.

**Nhãn nhận định**
| Nhãn | Ý nghĩa |
|---|---|
| **[CF]** | CONFIRMED FINDING: dữ liệu HOYA, hoặc kiến thức hóa học đã thiết lập, hoặc số liệu đọc trực tiếp từ tài liệu gốc (ghi rõ nguồn và hệ thí nghiệm) |
| **[SH]** | SCIENTIFICALLY SUPPORTED HYPOTHESIS: có tài liệu hỗ trợ nhưng chưa kiểm chứng ở HOYA FP |
| **[EV]** | EXPERIMENTAL VALIDATION REQUIRED |

Loại tài liệu: **(A)** SiO2 abrasive + glass substrate · **(B)** colloidal silica dispersion · **(C)** semiconductor CMP · **(D)** hệ khác.

---

# PART 1 — EXECUTIVE SUMMARY

1. **Hệ thực tế HPG1 [CF – D20, người dùng xác nhận]**
   - Slurry: SIH-18PH 19%; citric 0.65% + Na3PO4 0.65%; Na2SO4 10% dùng 0.50%.
   - **PC2508C-X3 15 mL/tank 9 kg** (additive đang dùng).
   - **pH 2** (chỉnh bằng H2SO4 5%, refill 5 mL/batch); slurry life 30 batch; filter tại máy 1 µm → 0.1 µm; additive qua filter 0.04 µm.
   - Glass HPG1 chứa Ba, Ca, Mg (W37).
2. **Vấn đề thật là suy giảm theo slurry life, không phải "lắng".**
   - PR giảm **~26–29%** từ slurry 2–6 đến 25–30 **[CF – 1 MC]**.
   - Bảng code 50 bù gần đủ phần giảm này bằng cách kéo dài thời gian ~33%.
   - ExDO vẫn giảm (ski-jump) sau #20. Thêm thời gian không sửa được (W50, 4 MC) **[SH theo S01]**.
   - ⇒ Additive được đánh giá theo: **ExDO #20–30 (chính), PR/thời gian code 50 (capacity), chất lượng bề mặt, độ bền slurry**. Sedimentation có trọng số thấp.
3. **Phát hiện mới quan trọng nhất của v2 [CF – US 9,053,736 B2, Kao, bản gốc]:**
   - Patent so sánh 11 polymer ở pH 1.5 (colloidal silica 25 nm, 9 wt%, glass aluminosilicate). Chỉ **β-naphthalenesulfonate–formaldehyde condensate (NSF, Mw 14,000)**, **co-condensate butyl-NSF/NSF (Mw 3,500)** và **copolymer styrene–styrenesulfonic acid (Mw 7,400)** giảm waviness (relative 84–88 so với 100).
   - **PSS homopolymer, PVS, AA/AMPS, PAA** và NSF Mw thấp (1,400) **không có hiệu quả** (97–105).
   - Tỷ lệ hấp phụ của các polymer này **lên colloidal silica chỉ 0–1.1%**. Patent giải thích cơ chế là polymer hấp phụ lên **site Al2O3 mang điện dương của glass aluminosilicate**. Hiệu quả chỉ thấy trên glass aluminosilicate, không thấy trên silicate glass thuần hay Ni–P.
   - ⇒ **Sửa v1:** ở pH acid, polymer sulfonate **không phải dispersant cho silica**. Chúng là **chất điều chỉnh bề mặt glass**. Hiệu quả trên HPG1 phụ thuộc vào việc **HPG1 có Al hay không** (chưa có thành phần) **[EV]**.
4. **Ổn định silica ở pH 2** chủ yếu dựa vào lớp hydration (non-DLVO) **[SH (B)]**. Cation đa hóa trị (Ba, Ca, Mg leach từ HPG1) làm mất ổn định mạnh **[SH (B)]**. Vì vậy các đòn bẩy cho "độ bền slurry theo life" là:
   - (i) kiểm soát pha rắn / ion (filtration, refresh, sequestrant, inhibitor);
   - (ii) **không** phải dispersant polymer.
   - Patent D14 (Asahi Glass) mô tả đúng nguy cơ "slurry silica acid + glass chứa kiềm thổ → elution → coagulation/gel" **[SH (A)]**.
5. **Top 5 cho lab test (Part 7):**
   1. NSF (Mw trong vùng hiệu quả của patent).
   2. Copolymer styrene–styrenesulfonic acid.
   3. PC2508C-X3 — tối ưu dose (đang dùng; cần TDS).
   4. Citric acid — tối ưu dose. Kao Example 3 dùng citric + NSF ở pH 2.5, cho thấy tương thích.
   5. PVS cho nhánh BaSO4 (gate: R1 xác nhận Ba+S).
   - Dự phòng: SHMP.
   - **Không có nồng độ nào được đề xuất sẵn.** Dose được xác định bằng isotherm hấp phụ lên **bột glass HPG1** (phương pháp của patent), hoặc theo tỷ lệ mol với ion ICP.
6. **Gate:** screening chính trên slurry đã dùng (#20–30) chạy **sau** khi R1 (lấy mẫu) hoặc R6 (slurry swap @#20) cho thấy nguyên nhân nằm ở slurry và đảo ngược được. Sàng lọc tương thích trên slurry tươi có thể làm ngay.

---

# PART 2 — SCIENTIFIC LITERATURE REVIEW

> Chỉ tài liệu đã xác minh tồn tại. "Bản gốc" = đã đọc claim, ví dụ hoặc bảng trên Google Patents (host được người dùng cho phép). Trường không đọc được ghi "n/a".

| # | Tài liệu (năm) | Loại | Hệ thí nghiệm | Additive | Nồng độ | pH | Abrasive | Kết quả chính | Liên quan HOYA FP |
|---|---|---|---|---|---|---|---|---|---|
| **L1** | **US 9,053,736 B2** – *Method for manufacturing an aluminosilicate glass substrate for hard disks*. Kao Corp; Doi H., Uchino Y., Nishimoto K. (cấp 2015; priority JP 2010) — **bản gốc** | (A) patent | DSP glass aluminosilicate HDD (Al 8.6 / Si 27.1 / Na 6.0 wt%, ESCA) | 11 polymer: NSF (Mw 14,000 và 1,400), butyl-NSF/NSF co-condensate (3,500), styrene–styrenesulfonic (7,400), AA/AMPS (2,000), PVS (6,000), PSS (10,000), sulfonic copolymers, carboxylic copolymer, PAA | 0.01 wt% polymer (ví dụ); claim 0.0001–5 wt% | 1.5 (H2SO4 + HEDP); Ex 3: **citric 1.5 wt%, pH 2.5** | Colloidal silica 25 nm, 9 wt% | Waviness relative: NSF 84, co-cond. 86 / 88, St-StS 87; PSS 100, PVS 99, AA/AMPS 100, PAA 103. Hấp phụ lên silica 0–1.1%. Hằng số hấp phụ Langmuir trên glass K = 1.5–5.0 L/g là điều kiện claim. Cơ chế: hấp phụ lên site Al2O3 (+). Không có hiệu quả trên silicate thuần hay Ni–P. **US patent hết hiệu lực 2023-07-17 (không nộp phí)**; family JP5715472B2, CN102858494B, MY, PH | **Rất cao** (gần hệ nhất). Giới hạn: đo waviness, không đo ExDO; RR không báo cáo trong bảng; HPG1 chưa biết có Al |
| **L-a** | **US 8,349,042 B2** – *Polishing liquid and polishing method*. Asahi Glass; Miyatani K. (2013) — **bản gốc** | (A) patent | Glass silicate (Na/K/Mg), FAM12B | NaNO3, Na2SO4; polyetheramine + HNO3 | 0.01–0.1 mol/L | 9–10 | ST-XL 50 nm, 12% | Muối tăng RR ở pH kiềm (n = 1). **Summary:** slurry silica acid + glass chứa oxide kiềm thổ → elution → coagulation/gel | Không chuyển RR sang pH 2. Hỗ trợ giả thuyết W37 ở mức mô tả |
| L2 | US 9,038,417 – HOYA, *Method for producing glass substrate for magnetic disk* | (A) patent | Mirror polishing | H2SO4 + organic acid buffer | Ví dụ H2SO4 0.15 mass% | ≤ 3 | Colloidal silica | Buffer giữ pH | Cao: cơ sở cho citric (theo tóm tắt; chưa đọc lại bản gốc) |
| L3 | CN102863943B (Kao) | (A) patent | Polishing glass | Sulfonic-acid surfactant + acid | n/a | 0–3 | Silica | n/a | Trung bình |
| L3b | US 8,956,430 B2 – Kao, *Polishing composition* | (A/C) patent | HDD substrate | Surfactant có nhóm sulfonic acid + acid | n/a | 0–4 | Silica | Giảm roll-off (theo tóm tắt tìm kiếm) | Trung bình: hướng surfactant sulfonate cho edge. Chưa đọc bản gốc |
| L4 | *Particle size and surfactant effects on CMP of glass using silica-based slurry*, Applied Optics 49(28), 2010 | (A) | CMP glass | Surfactant | n/a | n/a | Silica | Rq phụ thuộc surfactant | Trung bình. Tác giả chưa xác minh |
| L5 | Depasse & Watillon, JCIS 33 (1970) 430, DOI 10.1016/0021-9797(70)90235-3 | (B) | Silica sol + muối kiềm | — | — | Nhiều | Silica | Silica bền dù điện ly cao; cơ chế acid–base bonding | Cao: vì sao slurry pH 2 vẫn bền |
| L6 | Kobayashi et al., Langmuir 21 (2005) 5761, DOI 10.1021/la046829z | (B) | Aggregation silica | KCl | — | — | Silica | Aggregation phụ thuộc cỡ hạt | Trung bình: phương pháp |
| L7 | Metin et al., J. Nanopart. Res. 13 (2011) 839, DOI 10.1007/s11051-010-0085-1 | (B) | Silica trong brine | NaCl, CaCl2, MgCl2, BaCl2 | CSC | — | Silica | Cation đa hóa trị mất ổn định mạnh hơn Na⁺ | **Cao**: ion leach từ HPG1 |
| **L21** | **Tiraferri A., Maroni P., Borkovec M.**, Phys. Chem. Chem. Phys. (2015), DOI 10.1039/c5cp00910c (tiêu đề chính xác cần đối chiếu) | (B) | PSS + silica (cùng dấu điện tích) | PSS | n/a | **6.0** | Silica (bề mặt phẳng) | Hấp phụ PSS lên silica **không đáng kể với Na⁺**; được **thúc đẩy mạnh bởi counterion đa hóa trị** | **Cao**: (i) PSS không ổn định silica bằng hấp phụ; (ii) **cảnh báo**: trong slurry đã dùng có Ba/Ca/Mg, polysulfonate có thể bắc cầu lên silica [SH – khác pH] |
| L8 | Trompette & Meireles, JCIS 263 (2003) 522 | (B) | Gel silica | Muối | — | — | Ludox | Hofmeister | Trung bình |
| L9 | van der Linden et al., J. Phys. Chem. Lett. (2015), arXiv 1508.07020 | (B) | Gel silica | LiCl…CsCl | — | — | Silica | Thời gian gel đổi > 4 bậc theo cation | Trung bình |
| L10–L12 | Rubio & Kitchener JCIS 57 (1976) 132; Kawasaki & Kobayashi Colloids Surf. A (2018) 10.1016/j.colsurfa.2017.10.033; Hommel Z. Phys. Chem. 215 (2001) 593 | (B) | PEO trên silica | PEO | — | Theo pH | Silica | PEO hấp phụ mạnh ở pH thấp (H-bond) → bridging | Cao: cảnh báo nonionic polymer ở pH 2 |
| L13 | PMAA trên silica (HAL hal-03576299) | (B) | PMAA | — | — | gồm pH 3 | Silica | Hấp phụ mạnh hơn ở pH 3 | Cao: polycarboxylate có thể bridging |
| L14 | Choi, Lee, Abiade, Singh, J. Electrochem. Soc. 151 (2004) G185 | (C) | Oxide CMP | Muối ion | — | — | Silica | Muối tăng RR oxide | Trung bình |
| L16 | Amjad, Water Treatment 9 (1994) 47 | (D) | BaSO4 | PAA, phosphonate, polyphosphate | — | — | — | Hiệu quả phụ thuộc nhóm chức, Mw | Trung bình |
| L17 | US 4,710,303 – *Low Mw polyvinyl sulfonate for low pH barium sulfate scale control* | (D) patent | Scale BaSO4 | PVS | n/a | **< 4** | — | PVS hiệu quả ở pH < 4, nơi inhibitor thông thường kém | **Cao cho nhánh BaSO4** |
| L18 | US 5,486,294 – PESA cho BaSO4/SrSO4 ở pH thấp | (D) patent | Scale | PESA | n/a | < ~4 | — | — | Trung bình |
| L19 | Iler, *The Chemistry of Silica*, Wiley 1979 | (B) sách | — | — | — | — | — | Ổn định silica theo pH; polymer hóa silica hòa tan | Cao (cần đối chiếu trang) |
| L20 | US 8,821,215 B2 (PVP polishing) | (C) patent | CMP | PVP | n/a | — | Silica | — | Trung bình; khoảng nồng độ PVP chưa xác định đúng patent |

**Khoảng trống [CF]:**
- Không tìm thấy bài peer-reviewed nào nghiên cứu trực tiếp additive cho colloidal silica ở pH 2–4 trên glass HDD có Ba/Ca/Mg.
- Bằng chứng (A) chủ yếu là patent: n = 1, không có thống kê.
- ⇒ Mọi ứng viên đều cần **[EV]** tại HOYA.

---

# PART 3 — ADDITIVE CANDIDATE DISCOVERY

### GROUP 1 — Available at HOYA
| Candidate | Class | Mechanism | Expected benefit | Evidence | SiO2 compat. (pH 2) | pH sensitivity | RR impact | Surface risk | Safety | Priority |
|---|---|---|---|---|---|---|---|---|---|---|
| **Citric acid** (đang dùng) | Organic acid / buffer / chelant yếu | Buffer pKa1 ≈ 3.1; tạo phức Ca/Mg yếu ở pH 2 | Ổn định pH theo life | L2; L1 Ex 3 (citric 1.5 wt% + NSF, pH 2.5) [CF – patent] | Tốt | Cao | Trung tính [SH] | Thấp | Thấp | **P1** (dose; nền cho combo) |
| **SHMP** | Polyphosphate | Sequester Ca/Mg; threshold inhibition | Giảm ion đa hóa trị tự do | Kiến thức chuẩn; L16 | TB | **Thủy phân nhanh ở pH thấp** [CF] | Chưa rõ | Tăng IS; P nước thải | Thấp | P2 (dự phòng; gate R1) |
| Trisodium phosphate | Buffer | — | — | Đang dùng | — | — | — | — | Kiềm khi pha | Biến buffer, không phải ứng viên |
| H2SO4 | pH modifier | — | — | Đang dùng | — | — | — | Nguồn SO4 cho BaSO4 [SH] | Ăn mòn | Biến pH/anion (R3) |

### GROUP 2 — Need verification (TDS/SDS)
| Candidate | Thông tin hiện có | Cần xác minh | Priority |
|---|---|---|---|
| **PC2508C-X3** | **Đang dùng trong Ref HPG1**, 15 mL/9 kg [CF] | TDS/SDS: nhóm chức (có sulfonate không?), Mw, active %; lý do áp dụng; kết quả D20 Test 2 "GD7S + PC2508C-X3" | **P1** |
| PC2506C | 0.5% cho H10-N105Z, pH 4 [CF] | TDS; quan hệ với PC2508C-X3 | P2 |
| Actos | Mẫu do user cung cấp | TDS (carboxylate hay sulfonate?) | P2 → P1 nếu là NSF/St-StS |
| EFFECT G-AD18-HY | Chưa rõ | TDS/SDS | Chưa xếp hạng |

### GROUP 3 — New candidates
| Candidate | Class | Mechanism | Evidence | SiO2 compat. & pH | RR impact | Risk | Priority |
|---|---|---|---|---|---|---|---|
| **NSF** (β-naphthalenesulfonate–formaldehyde condensate, Na), Mw trong vùng hiệu quả (L1: 14,000 có hiệu quả; 1,400 không) | Polyelectrolyte thơm, strong acid | **Hấp phụ lên site Al2O3 (+) của glass** (Langmuir K 1.5–5.0 L/g), gần như không hấp phụ lên silica → giảm waviness | L1 [CF – patent, n = 1] | Không làm mất ổn định silica trong ví dụ (pH 1.5–2.5) [CF – patent]; trong slurry đã dùng có Ba/Ca/Mg: [EV] (L21) | Chưa báo cáo trong L1 → [EV] | Phụ thuộc HPG1 có Al; COD; family JP/CN còn hiệu lực? (IP) | **P1** |
| **Styrene–styrenesulfonic acid copolymer** (Mw 7,400 trong L1) | Polyelectrolyte thơm có phần kỵ nước | Như NSF (K 1.8 L/g) | L1 [CF – patent] | Như NSF | [EV] | Như NSF; nguồn cung | **P1** |
| **PVS** (polyvinyl sulfonate Na, Mw thấp) | Polysulfonate aliphatic | **Threshold inhibition BaSO4 ở pH < 4** (L17). Không giảm waviness (L1: 99) | L17 (D); L1 (âm tính cho waviness) | Hấp phụ silica 0% (L1) | Trung tính (L1 không báo RR) | Chỉ có ý nghĩa nếu BaSO4 được xác nhận | **P2 → P1 nếu R1 Ba+S dương tính** |
| PSS homopolymer | Polysulfonate thơm | — | L1: **không hiệu quả** (100); L21: không hấp phụ lên silica với Na⁺ | — | — | — | **Hạ xuống P3** (v1 xếp cao) |
| AA/AMPS copolymer | Sulfonate/carboxylate | Scale inhibitor | L1: **không hiệu quả** cho waviness (100) | — | — | — | P3 |
| Phosphonates (HEDP, ATMP) | Chelant | L1 dùng HEDP 0.13 wt% trong nền | L16; L1 (nền) | Tương thích với silica ở pH 1.5 [CF – patent nền] | — | P nước thải | P3 |
| PESA | Polycarboxylate không P | BaSO4 ở pH thấp | L18 | [EV] | — | — | P3 |
| Nonionic polymer (PEG/PVP/HEC) | H-bond polymer | Steric / boundary lubrication | L4, L10–L13, L20 | **Bridging ở pH thấp** [SH] | Thường giảm RR | Nghẹt filter | P3 (chỉ khi ưu tiên defect) |
| Surfactant sulfonate | Anionic surfactant | Hấp phụ lên glass; roll-off | L3, L3b | [EV] | [EV] | Bọt; residue | P3 |
| EDTA | Chelant | — | Kiến thức chuẩn | **H4EDTA kết tủa ở pH 2–3** [CF] | — | — | Loại |
| Polyamine + acid (claim L-a) | Cationic ở pH 2 | — | L-a (pH ≥ 8) | Cationic → trung hòa / bridging silica [SH] | — | Phạm vi claim IP | Loại |

---

# PART 4 — REVIEW OF AVAILABLE HOYA CHEMICALS

| # | Hóa chất | Phù hợp? | Lý do khoa học | Bằng chứng với SiO2 | RR | Aggregation | Viscosity | Glass | Compatibility | Lab screening? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **SHMP** | Có điều kiện | Sequester Ca/Mg; P đã có sẵn (Na3PO4) | Gián tiếp (D) | Chưa rõ | Tăng IS; ortho-P sau thủy phân có thể tạo Ca/Ba phosphate [SH] | Không đáng kể | Có thể hấp phụ site Al/Ca [SH] | **Thủy phân ở pH 2** | Dự phòng, kèm đo ortho-P; gate R1 |
| 2 | Trisodium phosphate | Không (đã là buffer) | Ở pH 2 là H3PO4/H2PO4⁻ | — | — | — | — | — | Sinh nhiệt khi trung hòa | Chỉ là biến buffer |
| 3 | **Citric acid** | **Có** (reference + dose) | Buffer + chelant yếu | L2; L1 Ex 3 (citric + NSF, pH 2.5) | Trung tính | Thấp | Không | Có thể tăng leach [SH] | Thấp | **Có**: 0.5×/1×/1.5× mức 0.65% hiện hành |
| 4 | Ascorbic acid | **Không** | Chất khử; không có cặp redox cần xử lý trên SiO2/glass | Không | — | Sản phẩm phân hủy đổi theo thời gian | — | — | **Không pha với H2O2** | Không (trừ khi ICP thấy Fe liên quan defect) |
| 5 | Erythorbic acid | **Không** | Như ascorbic | Không | — | — | — | — | Như trên | Không |
| 6 | H2O2 50% | **Không** | Không có đích oxy hóa trên SiO2/glass. L1 chỉ dùng H2O2 cho Ni–P, không cho glass | Không | — | Phân hủy → bọt O2 [SH] | — | — | **Oxidizer mạnh**: không pha với hữu cơ (citric, polymer, IPA) | Không. Chỉ kiểm tra H2O2 tồn dư từ carrier |
| 7 | KOH 86% / 48% | **Không** (trong slurry acid) | Nâng pH về vùng kém bền (pH 5–6) [SH, L19] | L5 | — | **Cao** nếu pH trôi | — | Ăn mòn glass ở pH cao | Trung hòa acid sinh nhiệt | Không (chỉ làm base cho REF-pH nếu cần) |
| 8 | CEOLUS RC-591 | **Không** | Giảm lắng nhờ viscosity/network ("false stability"); CMC không ion hóa ở pH 2 → bridging [SH] | Không | Khó dự đoán | Bridging | **Tăng mạnh** | Residue | **Nghẹt filter 0.1 / 0.04 µm** [SH] | Không |
| 9 | CATALOID SIH-18PH | Không phải additive: **abrasive** | — | — | — | — | — | — | — | Nền mọi thí nghiệm; cần CoA từng lot |
| 10 | EFFECT G-AD18-HY | **Chưa xác định** | Không có thành phần | — | — | — | — | — | — | Chỉ sau TDS/SDS |
| — | IPA | Không | Dung môi; dễ cháy | — | — | — | — | — | EHS | Không |
| — | Fluorosilicic acid | **Không – cấm test trực tiếp** | Fluoride → ăn mòn glass, HF | — | — | — | — | Ăn mòn | EHS nghiêm trọng | Không, khi chưa có EHS |
| — | SHOROX A-10, LUMINOX TE-98 | Abrasive CeO2 (công đoạn khác) | Ngoài phạm vi | — | — | — | — | — | — | Không |
| — | FO#1000, A#800 | Lapping abrasive | — | — | — | — | — | Scratch nếu nhiễm chéo | Kiểm soát nhiễm chéo | Không |

---

# PART 5 — SCIENTIFIC MECHANISM ANALYSIS

### 5.A Particle surface chemistry
- **Silanol và điện tích:** IEP của silica thấp (thường báo cáo quanh pH 2–3) **[CF – kiến thức chuẩn]**. Ở pH 2, mật độ Si–O⁻ rất thấp → |zeta| nhỏ. Ionic strength cao (citric, phosphate, sulfate, Na⁺) → double layer mỏng.
- **Vì sao slurry pH 2 vẫn bền:** lớp hydration / non-DLVO (L5) **[SH (B)]**. Iler (L19): silica metastable quanh pH ~2, kém bền nhất quanh pH 5–6 **[SH – cần đối chiếu trang]**.
- **Glass HPG1 không phải SiO2 tinh khiết** (Ba, Ca, Mg [CF – W37]; Al **chưa biết**):
  - Ở pH acid, cation modifier bị leach → bề mặt là lớp silica hydrat hóa, và ion tích lũy trong slurry tuần hoàn **[SH]**.
  - Patent L-a mô tả đúng hiện tượng này ở mức định tính **[SH (A)]**.
- **Site Al2O3 trên glass aluminosilicate** mang điện dương ở pH acid. Đây là nơi polymer sulfonate hấp phụ (L1) **[SH (A) – giả định của patent]**. ⇒ Câu hỏi then chốt: **HPG1 có Al2O3 không, bao nhiêu?**

### 5.B Particle interaction
| Lực | Ở pH 2, IS cao | Ảnh hưởng additive |
|---|---|---|
| Van der Waals | Không đổi theo pH | — |
| Electrostatic | Yếu | Polysulfonate **không** tăng được charge của silica vì **không hấp phụ lên silica** (L1: 0–1.1%; L21: không hấp phụ với Na⁺) **[CF – patent / (B)]** |
| Hydration (non-DLVO) | Cơ chế ổn định chính [SH] | Cation đa hóa trị phá lớp hydration (L7) [SH] |
| Bridging bằng cation đa hóa trị | Ba²⁺/Ca²⁺/Mg²⁺ có thể làm cầu giữa polysulfonate và silica (L21, pH 6) | **Rủi ro trong slurry đã dùng** [SH] → phải test trên M2 |
| Steric / bridging bằng polymer H-bond | PEO, PAA, CMC hấp phụ bằng H-bond ở pH thấp (L10–L13) | Rủi ro bridging |
| Depletion | Polymer không hấp phụ ở nồng độ cao | Polysulfonate dư → depletion flocculation [SH] |

### 5.C Solution chemistry
- **pH:** auto-refill H2SO4 5 mL/batch → bổ sung SO4²⁻ liên tục. pH trôi theo life chưa có dữ liệu → R1.
- **Ion hòa tan:** Na⁺, citrate, phosphate, SO4²⁻; theo life thêm Ba/Ca/Mg (và Al nếu có), Si(OH)4. **BaSO4 Ksp ~10⁻¹⁰** [CF] → nguy cơ kết tủa [SH]. Chỉ số bão hòa tính từ ICP + IC → R1.
- **Nhiệt độ:** plate 22 °C; RO/mixing 23.5 °C (D20). Ảnh hưởng tốc độ leach, thủy phân SHMP, aggregation.
- **Aging:** slurry hủy sau 2 ngày; trong 30 batch tuần hoàn có thêm debris, ion và aggregate. P.rate giảm ~26–29% **[CF – 1 MC]**.

### 5.D Polishing mechanism (silica–glass)
- **Removal:** hạt silica + lớp hydrat hóa của glass → liên kết Si–O–Si tạm thời + cắt cơ học. RR ∝ số tiếp xúc hiệu dụng × lực mỗi hạt × tốc độ hydrat hóa **[SH]**.
- **Pad:** pha rắn (BaSO4, aggregate) bịt pore → ít hạt hoạt động, PR giảm, phân bố áp lực gần mép đổi → ski-jump **[SH – W37, SH-1]**.
- **Additive hấp phụ lên glass** (NSF): lớp polymer trên vùng Al2O3 điều chỉnh tốc độ removal cục bộ → giảm waviness (L1). Có thể cũng làm giảm RR **[SH]** (L1 không báo RR).

### 5.E Ba câu hỏi bắt buộc
1. **Vì sao additive có thể cải thiện stability nhưng giảm RR?**
   - Polymer hấp phụ làm giảm tiếp xúc trực tiếp giữa silanol của hạt và lớp hydrat của glass, và tạo lớp bôi trơn biên. Số "chemical contact" giảm → RR giảm **[SH]**.
   - Với polysulfonate ở pH acid, phần hấp phụ chủ yếu nằm **trên glass** (L1), nên tác động lên RR có thể lớn hơn tác động lên độ bền hạt.
   - Vì vậy L1 dùng hằng số hấp phụ lên glass làm thông số thiết kế, và chỉ khoảng K 1.5–5.0 L/g mới cho hiệu quả.
2. **Vì sao hạt nhỏ hơn không nhất thiết cho RR cao hơn?**
   - Cùng % khối lượng, hạt nhỏ hơn thì nhiều hạt hơn nhưng lực và độ sâu tác động mỗi hạt nhỏ hơn. Hạt quá nhỏ dễ "chìm" trong asperity của pad.
   - Phá aggregate mềm có thể làm mất các cụm đóng góp removal.
   - Ngược lại, loại **aggregate cứng** đang bịt pore pad lại làm PR tăng. D18 (filter 0.1 µm → Prate +5–9%) và D13 phù hợp với trường hợp này **[SH]**.
3. **Vì sao thay đổi pH làm slurry bền hơn hoặc kém bền hơn?**
   - Silica bền không đơn điệu theo pH: metastable quanh pH 2, kém nhất quanh pH 5–6, bền điện tĩnh ở pH kiềm (L19) **[SH]**.
   - Đồng thời mức ion hóa của additive đổi theo pH: carboxylate (PAA, CMC, citrate) ion hóa dần khi pH tăng, còn sulfonate ion hóa ở mọi pH.
   - Điện tích site Al của glass cũng đổi theo pH. Vì vậy cùng một additive có thể đổi vai trò khi pH đổi (pH 2 so với 3–4 giữa các item).

---

# PART 6 — ADDITIVE COMPARISON MATRIX

### 6.1 Phương pháp
- Điểm 1–5 (5 = tốt nhất cho HPG1 FP).
- Evidence level: E3 = dữ liệu (A) có bảng so sánh hoặc dữ liệu HOYA; E2 = (B)/(C); E1 = (D) hoặc suy luận; E0 = không có thông tin.
- Ô thiếu dữ liệu = **3/E0**. Thiếu bằng chứng **không** bị tính là hiệu quả kém.
- Trọng số (tổng 100) bám theo mục tiêu của HPG1: Y1 ExDO cuối life và Y2 PR được ưu tiên hơn sedimentation.

| Tiêu chí | W | Tiêu chí | W |
|---|---|---|---|
| 1 Scientific evidence | 12 | 8 Polishing rate potential | 10 |
| 2 SiO2 compatibility (pH 2, có ion leach) | 12 | 9 Surface quality / edge risk | 12 |
| 3 Dispersion improvement | 6 | 10 Chemical stability | 8 |
| 4 Sedimentation reduction | 2 | 11 Safety | 7 |
| 5 PSD stability theo life | 8 | 12 Availability | 4 |
| 6 pH sensitivity (ít = cao) | 5 | 13 Cost | 3 |
| 7 Viscosity impact (ít = cao) | 3 | 14 Implementation complexity | 8 |

### 6.2 Ma trận (điểm/evidence) — đánh giá chuyên môn, cập nhật sau lab
| Tiêu chí (W) | NSF | St-StS copolymer | PC2508C-X3 (dose) | Citric (dose) | PVS | SHMP | PSS homo | Nonionic | RC-591 | H2O2 |
|---|---|---|---|---|---|---|---|---|---|---|
| Evidence (12) | 4/E3 | 4/E3 | 3/E0 | 4/E3 | 3/E1 | 2/E1 | 2/E3† | 3/E2 | 1/E1 | 1/E1 |
| SiO2 compat. (12) | 4/E3 | 4/E3 | 4/E1‡ | 5/E3 | 4/E3 | 3/E1 | 4/E3 | 2/E2 | 2/E1 | 2/E1 |
| Dispersion (6) | 2/E3§ | 2/E3§ | 3/E0 | 3/E1 | 2/E3§ | 3/E1 | 2/E3§ | 3/E2 | 1/E1 | 1/E1 |
| Sedimentation (2) | 3/E0 | 3/E0 | 3/E0 | 3/E0 | 3/E0 | 3/E0 | 3/E0 | 3/E2 | 5/E1 | 3/E0 |
| PSD stability (8) | 3/E0 | 3/E0 | 3/E0 | 3/E1 | 4/E1¶ | 3/E1 | 3/E0 | 3/E2 | 1/E1 | 2/E1 |
| pH sensitivity (5) | 5/E2 | 5/E2 | 3/E0 | 2/E3 | 5/E2 | 2/E2 | 5/E2 | 3/E2 | 2/E1 | 3/E0 |
| Viscosity (3) | 4/E1 | 4/E1 | 4/E1 | 5/E3 | 4/E1 | 5/E1 | 4/E1 | 3/E2 | 1/E1 | 5/E1 |
| RR potential (10) | 3/E0 | 3/E0 | 3/E0 | 4/E3 | 3/E0 | 3/E0 | 3/E0 | 2/E2 | 2/E1 | 2/E1 |
| Surface / edge (12) | 4/E3 | 4/E3 | 4/E1 | 4/E3 | 3/E0 | 3/E1 | 2/E3† | 4/E2 | 1/E1 | 2/E1 |
| Chem. stability (8) | 4/E1 | 4/E1 | 3/E0 | 4/E2 | 4/E1 | 2/E2 | 4/E1 | 4/E1 | 3/E1 | 1/E2 |
| Safety (7) | 4/E1 | 4/E1 | 3/E0 | 5/E3 | 4/E1 | 4/E2 | 4/E1 | 4/E1 | 4/E1 | 1/E3 |
| Availability (4) | 1/E3 | 1/E3 | 5/E3 | 5/E3 | 1/E3 | 5/E3 | 1/E3 | 1/E3 | 5/E3 | 5/E3 |
| Cost (3) | 3/E1 | 3/E1 | 4/E1 | 5/E1 | 3/E1 | 5/E1 | 3/E1 | 3/E1 | 3/E1 | 4/E1 |
| Complexity (8) | 3/E1 | 3/E1 | 5/E3 | 5/E3 | 3/E1 | 3/E1 | 3/E1 | 3/E1 | 1/E1 | 2/E1 |
| **Weighted score (/5)** | **3.50** | **3.50** | **3.54** | **4.11** | **3.34** | **3.02** | **3.02** | **2.97** | **1.94** | **2.01** |
| Tỷ lệ ô E0 | 21% | 21% | 57% | 7% | 21% | 14% | 21% | 0% | 0% | 14% |

- † PSS homopolymer: E3 **âm tính** trong L1 (waviness 100). Đây là bằng chứng không hiệu quả, không phải thiếu bằng chứng.
- ‡ PC2508C-X3 đang chạy production, không có báo cáo bất tương thích.
- § L1: polysulfonate không hấp phụ lên silica → không có cơ chế dispersant (bằng chứng âm tính cho tiêu chí "dispersion").
- ¶ PVS: chỉ khi BaSO4 là nguyên nhân (L17).
- **Diễn giải:**
  - Citric điểm cao chủ yếu vì khả thi và an toàn (đang dùng), không phải vì kỳ vọng tác dụng mới.
  - NSF và St-StS có điểm kỳ vọng kỹ thuật cao nhất cho **bề mặt/edge**, nhưng phụ thuộc HPG1 có Al.
  - PC2508C-X3 có độ bất định cao nhất (57% E0) → TDS là việc số 1.
  - Điểm trọng số đã được tính lại từ đúng các ô trên (Σ W·điểm / 100).
  - Xếp hạng ở Part 7 **không** chỉ theo điểm. NSF/St-StS xếp trên PC2508C-X3 vì có bằng chứng E3 cho mục tiêu bề mặt. Điểm của PC2508C-X3 cao chủ yếu nhờ khả thi (đang dùng) và nhiều ô trung tính E0. Nếu TDS cho thấy PC2508C-X3 là NSF/St-StS thì nó lên hạng 1 (tối ưu dose).

---

# PART 7 — TOP 5 ADDITIVE RECOMMENDATIONS (HPG1)

| Rank | Additive | Mục tiêu | Lý do chọn | Gate / điều kiện |
|---|---|---|---|---|
| **1** | **NSF** (β-naphthalenesulfonate–formaldehyde condensate, Na), Mw trong vùng hiệu quả của L1 (ví dụ có hiệu quả: 14,000; không hiệu quả: 1,400) | Y1 (bề mặt/edge), Y3 | Bằng chứng gần hệ nhất có so sánh đối chứng: L1 Ex 1 (waviness 84 so với 100); tương thích với citric ở pH 2.5 (Ex 3) | **Thành phần HPG1 (Al?)**; đo hằng số hấp phụ K trên bột glass HPG1; TDS/Mw từ supplier; FTO (US đã hết hiệu lực; kiểm tra JP/CN/VN với IP) |
| **2** | **Styrene–styrenesulfonic acid copolymer** | Như #1 | L1 Ex 4 (87) | Như #1 |
| **3** | **PC2508C-X3 – tối ưu dose** (đang dùng) | Y1/Y2 tùy thành phần | Không phải hóa chất mới; triển khai nhanh nhất | **TDS**. Nếu là NSF/St-StS → gộp vào #1 (tối ưu dose thay vì thêm chất mới). Kết quả D20 Test 2 |
| **4** | **Citric acid – tối ưu dose / combo** | Ổn định pH theo life; nền cho #1/#2 | Đang dùng; L1 Ex 3 dùng citric + polymer sulfonate | Kết quả "đánh giá citric acid mới" |
| **5** | **PVS** (polyvinyl sulfonate, Mw thấp) | Nhánh **BaSO4** (Y2, Y1 qua SH-1) | Inhibitor BaSO4 ở pH < 4 (L17); không hấp phụ silica (L1) → ít rủi ro cho hạt | **Chỉ khi R1 xác nhận Ba+S trong cặn**; không kỳ vọng giảm waviness (L1: 99) |

- **Dự phòng:** SHMP (sequestrant Ca/Mg; thủy phân ở pH 2; gate R1).
- **Hạ hạng so với chat ngày 2026-12-17:** **PSS homopolymer** từ hạng 2 xuống P3, vì L1 cho thấy không hiệu quả và không hấp phụ lên silica.
- **Không đề xuất:** nonionic polymer (bridging ở pH 2; chỉ khi ưu tiên defect), H2O2, ascorbic/erythorbic, KOH, IPA, RC-591, EDTA, polyamine, fluorosilicic acid (cấm khi chưa có EHS).

---

# PART 8 — LAB SCREENING MATRIX

### 8.1 Nền và matrix
- **REF** = công thức Ref HPG1 D20 **có PC2508C-X3 15 mL/9 kg**, pH 2, cùng lot SIH-18PH. Không tự đặt công thức mới.
- **M1** = slurry tươi: tương thích và dispersion.
- **M2** = slurry HPG1 đã dùng ở #20–30, lấy trong R1/R6: môi trường thật có ion, debris và aggregate. Không spike muối Ba nếu chưa có EHS.

### 8.2 Controls bắt buộc
| Control | Mục đích |
|---|---|
| REF | Baseline |
| REF-pH | Additive đổi pH → chỉnh REF về cùng pH bằng H2SO4 |
| REF-IS | Additive mang ion (muối Na của polymer, SHMP) → thêm Na2SO4 vào REF cho cùng conductivity |
| Test-pH-adj | Test chỉnh về pH 2 (điều kiện production) |
| **REF − PC2508C-X3** (tùy chọn) | Biết đóng góp của PC2508C-X3 và tương tác với additive mới |

### 8.3 Xác định dải nồng độ (không đặt tùy ý)
| Loại | Phương pháp | Mức screening |
|---|---|---|
| **Polymer sulfonate (NSF, St-StS, PVS)** | (1) **Isotherm hấp phụ lên bột glass HPG1** theo phương pháp L1: dung dịch polymer ở pH slurry → thêm bột glass (cỡ hạt và tỷ lệ rắn/lỏng theo L1) → ly tâm → TOC của dịch → Langmuir: c/A = 1/(K·A_m) + c/A_m → **K (L/g) và A_m**. (2) Song song đo hấp phụ lên silica SIH-18PH (kỳ vọng thấp, theo L1). (3) Quét PSD/LPC theo dose để phát hiện bridging/depletion | Theo A_m: 0, 0.25, 0.5, 1, 2 × lượng đủ phủ diện tích glass tiếp xúc trong 9 L. Giá trị 0.01 wt% của L1 **chỉ dùng để kiểm tra chéo** |
| Sequestrant (SHMP) | ICP slurry M2 → n(Ba+Ca+Mg) mol/L | 0, 0.5, 1, 2 × stoichiometric |
| Citric | Mức production 0.65% | 0.5×, 1×, 1.5× |
| PC2508C-X3 | Mức đang dùng 15 mL/9 kg | 0, 0.5×, 1×, 2× |

### 8.4 Ma trận giai đoạn 1 (OFAT dose-response)
| Run | Matrix | Additive | Dose | Controls |
|---|---|---|---|---|
| 1–2 | M1, M2 | — | 0 | REF |
| 3–12 | M1, M2 | NSF | 5 mức (8.3) | REF-pH, REF-IS ở dose cao nhất |
| 13–22 | M1, M2 | St-StS | 5 mức | như trên |
| 23–28 | M1, M2 | PC2508C-X3 | 0 / 0.5× / 2× (1× = REF) | REF-pH |
| 29–34 | M1, M2 | Citric | 0.5× / 1.5× | REF-pH |
| 35–40 | M2 | PVS (chỉ khi R1 Ba+S) | 3 mức | REF-IS |
| (41–46) | M2 | SHMP (dự phòng) | 0.5 / 1 / 2 × stoich. | REF-IS |

- **Giai đoạn 2:** 2 ứng viên tốt nhất × 2 dose × (± citric 1.5×) → factorial 2³, có lặp lại.
- **Test bề mặt ở lab** (nếu có máy polish nhỏ hoặc coupon): đo removal và Ra/Wa trên coupon HPG1, so với REF.

### 8.5 Chuẩn bị mẫu và thứ tự trộn
1. DI water (ghi conductivity).
2. Citric, Na3PO4, H2SO4 theo SOP production (WS GVW04-I008).
3. Na2SO4.
4. PC2508C-X3 (như REF).
5. **Additive mới pha loãng trước** (stock; đo pH stock), thêm chậm dưới khuấy.
6. **Silica thêm sau cùng**, chậm, dưới khuấy.
7. Chỉnh pH cuối bằng H2SO4.

- Thiết bị khuấy, tốc độ và thời gian khuấy theo SOP mixing production (không tự đặt). Nhiệt độ theo RO mixing 23.5 ± 0.5 °C (D20). Ghi lại mọi thông số.
- **Shear aging:** tuần hoàn qua filter (hoặc khuấy liên tục) tương đương 1 slurry life, song song với lưu tĩnh. Cách quy đổi "30 batch → giờ lab" do PE xác nhận.

### 8.6 Lịch đo
| | 0 h | 2 h | 8 h | 24 h | 48 h |
|---|---|---|---|---|---|
| pH, conductivity | ● | ● | ● | ● | ● |
| PSD (DLS D10/D50/D90) | ● | ● | ● | ● | ● |
| **LPC > 0.5 / > 1 µm** | ● | | ● | ● | ● |
| Turbidity | ● | ● | ● | ● | ● |
| Viscosity | ● | | | ● | ● |
| Zeta (nếu có) | ● | | | ● | |
| Sedimentation (ly tâm gia tốc) | ● | | | ● | ● |
| **Filterability 0.1 µm và 0.04 µm** | ● | | | | ● |
| Polymer tự do (TOC dịch ly tâm) | ● | | | ● | ● |
| Ortho-P (chỉ SHMP) | ● | | ● | ● | ● |

### 8.7 Lặp lại
- ≥ 3 lần pha độc lập mỗi điều kiện; thứ tự ngẫu nhiên; REF chạy lại mỗi ngày.
- n cuối cùng tính theo σ từ MSA: n ≈ 2(z₁₋α/₂ + z₁₋β)² σ² / Δ².

### 8.8 Template dữ liệu (một dòng = một mẫu × một thời điểm)
`Date | Operator_code | Run_ID | Prep_rep | Matrix (M1/M2) | Slurry_lot | Abrasive_lot | PC2508C-X3_dose | Additive | Additive_lot | Mw (TDS) | Dose (mg/g SiO2 | ×A_m | mol ratio) | pH_target | pH_meas | Cond | Temp | Time_h | Storage (static/shear) | D10 | D50 | D90 | PDI | LPC>0.5 | LPC>1 | Turbidity | Viscosity (shear rate) | Zeta | Sediment | Redispersion | Filter 0.1 µm t/ΔP | Filter 0.04 µm t/ΔP | Free polymer (TOC) | Ortho-P | Notes`

(Mẫu R1/R2/R6 đã có sẵn trong `templates/S1_HPG1_Data_Templates.xlsx`.)

---

# PART 9 — LAB EVALUATION METHODOLOGY

### 9.1 Công thức
- ΔD50(t) = D50(t) − D50(0); tốc độ aggregation k ≈ dD50/dt (0–48 h).
- **Tail index = LPC > 0.5 µm**, hoặc D90/D50. Scratch liên quan đến đuôi phân bố, không phải D50.
- Sediment fraction = V_sed / V_tot; sedimentation rate = Δh/Δt.
- Redispersion: số lần đảo hoặc thời gian lắc để đồng nhất, rồi đo lại PSD. PSD trở về ban đầu → aggregate mềm.
- Filterability index = t(V)_Test / t(V)_REF ở 0.1 µm và 0.04 µm.
- Langmuir: c/A = 1/(K·A_m) + c/A_m → K, A_m (từ hồi quy c/A theo c).
- Stability ratio W ≈ k_fast / k (L6), nếu cần.

### 9.2 Thống kê
- Mixed model `Y ~ Additive × Dose × Time × Matrix + (1|Prep_rep) + (1|Day)`.
- So với REF: Dunnett. Chỉ tiêu "không xấu hơn" (pH drift, viscosity, filterability): TOST với margin chốt trước.
- Dose-response: hồi quy bậc 2 hoặc 4PL.

### 9.3 Biểu đồ
D50 và LPC theo thời gian (mỗi dose một đường, REF đậm); dose-response tại 24 / 48 h; interaction M1 × M2; isotherm Langmuir; box plot theo replicate; overlay PSD.

### 9.4 Nhận diện hiện tượng
| Hiện tượng | Dấu hiệu |
|---|---|
| **Stable dispersion** | D50, LPC, turbidity không đổi; không lắng; filterability ≈ REF; viscosity ≈ REF |
| **Aggregation** | D50/D90/LPC tăng dần; PSD lệch phải; redispersion phục hồi → aggregate mềm |
| **Flocculation (bridging)** | Tăng nhanh ở dose thấp–trung bình rồi giảm ở dose cao; floc xốp, thể tích sediment lớn; viscosity có thể tăng |
| **Bridging do cation đa hóa trị** (polysulfonate + Ba/Ca/Mg) | Chỉ xuất hiện ở **M2** mà không ở M1; LPC tăng theo dose; giảm khi thêm sequestrant [SH, L21] |
| **Sedimentation** | Cột trong phía trên, lớp đặc dưới đáy; nếu kèm D50 tăng thì do aggregation |
| **Viscosity-induced settling reduction** | Lắng giảm **nhưng** viscosity tăng rõ, D50/LPC không cải thiện → "false stability" (RC-591) |
| **Kết tủa ion (BaSO4…)** | Turbidity tăng trong khi D50 silica không đổi; LPC vùng lớn tăng; EDX cặn có Ba+S |

**Nguyên tắc:** sedimentation thấp chỉ được tính là cải thiện khi đồng thời D50/LPC không xấu đi **và** viscosity không tăng vượt margin.

### 9.5 Acceptance criteria (lab → machine)
| Tiêu chí | Ngưỡng |
|---|---|
| ΔD50(48 h), ΔLPC(48 h) trên **M2** | Không xấu hơn REF (TOST); tốt hơn REF là điểm cộng |
| pH drift, viscosity | Tương đương REF (TOST) |
| Filterability 0.1 µm **và 0.04 µm** | Không xấu hơn REF |
| Không có bridging | Trong dải ±50% quanh dose chọn, ở cả M1 và M2 |
| Polymer sulfonate | K trên glass HPG1 nằm trong vùng có hiệu quả của L1 (1.5–5.0 L/g) **hoặc** có bằng chứng bề mặt trên coupon |
| Chọn dose | Thấp nhất đạt yêu cầu (giảm rủi ro RR) |

---

# PART 10 — POLISHING PERFORMANCE TEST PLAN

### 10.1 Thiết kế
- **Program khóa = Ref hiện hành của MC:** slurry #1 600 kg / code 50 − 0.5 min; #2–30 650 kg theo bảng code 50 3 tier; speed 15/11 (< 40 h) / 15/8 (≥ 40 h). **Không** +1.5 min.
- **Trước machine test additive:** R6 (slurry swap @#20, `S02_R6_Run_Sheet.md`) phải cho kết quả SH-2 dương tính (nguyên nhân nằm ở slurry, đảo ngược được).
- **Paired MC / crossover:**
  - cặp MC cùng line, cùng item HPG1, cùng pad type, chạy Test/Ref **đồng thời**;
  - đổi vai trò sau mỗi pad life; hoặc A-B-A trên cùng MC.
  - MC ứng viên: 2PL-246/254/255/256 (đang chạy Ref).
- **Đơn vị thí nghiệm = 1 slurry life (30 batch)**. Phân tầng theo tier pad life.
- Không chạy cùng lúc với test program của Session 01 trên cùng MC.

### 10.2 Input ghi nhận
Additive type, lot, dose; PC2508C-X3 dose; slurry concentration; pH (đo, refill); slurry life #; MC; pad ID và pad life (h liên tục); dressing gần nhất; program ID; weight; speed; **t code 50 thực**; nhiệt độ plate và slurry trước/sau; carrier.

### 10.3 Output & sampling
| Output | Tần suất |
|---|---|
| SR / PR (= SR / t code 50) | Mọi batch |
| **ExDO / DO side A/B** (Microxam) | **≥ 2 disk/batch** ở #1, 5, 10, 15, 18–30 (tập trung cuối life) |
| Ra/Rq, HMS Wq, SectorMax OD | 2 pcs/ngày + slurry #1 và #25–30 |
| MW/NW (AVT) | 2 pcs/ngày |
| OSA, AOI map risky, NRD, disk dính joban | Theo QC flow |
| Slurry (pH, conductivity, PSD/LPC, ICP) | #1, 10, 20, 30 |

### 10.4 Thống kê
- `ExDO_disk ~ Additive × slurry_life + tier + pad_hour + t50 + (1|MC) + (1|Pad_ID) + (1|batch)`. **Hiệu ứng mục tiêu:** ExDO #20–30 và tương tác Additive × slurry_life.
- PR: `PR ~ Additive × slurry_bin + tier + (1|MC)`; tổng thời gian code 50 mỗi life.
- Non-inferiority cho Ra, defect, ExDO #1–19. Superiority cho ExDO #20–30 (hoặc NG LSL) và slope PR.

### 10.5 Go/No-Go (margin do PE Manager chốt trước khi test)
| Hạng mục | Go |
|---|---|
| ExDO #20–30 (mean, NG LSL) | Tốt hơn Ref vượt margin M1, CI 95% không chứa 0 |
| PR / tổng code 50 mỗi life | PR cuối life cao hơn, hoặc ít nhất không thấp hơn (margin) |
| ExDO #1–19, NG USL | Non-inferior |
| OSA, AOI, Z-channel, NRD, Ra/Rq, HMS Wq, MW/NW | Non-inferior, trong spec |
| Slurry | Không kết tủa, không nghẹt filter 0.1 / 0.04 µm; pH refill không tăng |
| EHS / nước thải | Được phê duyệt |

---

# PART 11 — INDUSTRIAL FEASIBILITY ANALYSIS

| Hạng mục | NSF / St-StS | PC2508C-X3 (dose) | Citric (dose) | PVS | SHMP |
|---|---|---|---|---|---|
| Chemical compatibility | Tương thích acid + citric trong L1 [CF – patent]; với PC2508C-X3: [EV]; với Ba/Ca/Mg (M2): [EV] | Đang dùng | Đang dùng | Tương thích acid [SH] | Thủy phân |
| Mixing | Thêm 1 stock, qua filter additive 0.04 µm | Không đổi | Không đổi | Thêm 1 stock | Hòa tan chậm |
| Circulation | L1 nêu "circulation durability" (claim) [SH]; bọt [EV] | — | — | [EV] | — |
| Filtration 0.1 / 0.04 µm | Polymer tan; [EV] | Đang qua 0.04 µm | — | [EV] | — |
| Dosing | Có thể cần bổ sung theo life (polymer bị tiêu thụ do hấp phụ lên glass mới) [SH] | Như hiện tại | Như hiện tại | Theo ion leach | Theo thời gian (thủy phân) |
| Slurry lifetime | Mục tiêu: ExDO/PR cuối life | ? | Ổn định pH | Mục tiêu: chặn BaSO4 | Hiệu lực giảm dần |
| Storage | Stock bền [SH] | Theo TDS | Bền | Bền | Stock thủy phân dần |
| Wastewater | COD; sulfonate thơm khó phân hủy sinh học [SH] | ? | COD | COD | **P** |
| Handling safety | Theo SDS | Theo SDS | Thấp | Theo SDS | Thấp |
| Cost | Mua mới + qualification | Có sẵn | Thấp | Mua mới | Thấp |
| IP | US 9,053,736 hết hiệu lực 2023; family JP/CN/MY/PH cần IP kiểm tra; VN không có trong family list | — | — | US 4,710,303 cũ | — |

Yêu cầu chung trước mass production: 4M change; EHS review (SDS, bảng tương thích hóa chất, nước thải); incoming QC (CoA); SOP pha và bổ sung; SPC slurry (pH, conductivity, LPC).

---

# PART 12 — PRACTICAL IMPLEMENTATION ROADMAP

| Phase | Nội dung | Gate |
|---|---|---|
| 0. Information | TDS/SDS: **PC2508C-X3**, PC2506C, SIH-18PH, Actos, EFFECT G-AD18-HY. **Thành phần glass HPG1 (Al2O3?)**. Kết quả citric mới, D20 Test 2. Mẫu NSF, St-StS, PVS kèm TDS/Mw. IP check | Biết thành phần; có mẫu |
| A. Diagnosis (không tốn giờ máy) | **R1**: slurry aging HPG1 (ICP, IC, PSD/LPC, silica hòa tan, SEM/EDX filter cake/pad). P.rate ≥ 2 MC; ExDO theo bin | Cơ chế: aggregation hay BaSO4 |
| A'. Lab compatibility (song song) | M1: các ứng viên trong nền REF (PSD/LPC, filterability 0.1 / 0.04 µm, pH drift). **Isotherm hấp phụ lên bột glass HPG1** | Loại ứng viên không tương thích |
| B. Causal test | **R6** slurry swap @#20 (4 MC × 2 period). R2 ultrasonic lab | SH-2 dương tính → mở screening |
| C. Lab screening | Part 8 trên M2, giai đoạn 1 → 2 | ≥ 1 ứng viên đạt §9.5 |
| D. Machine test | Part 10 (paired MC / crossover, Ref song song) | Go/No-Go §10.5 |
| E. Implementation | 4M, EHS, SOP, SPC; roll-out 10 → 20 → 50 → 100% | Duy trì 1–2 tháng |

---

# PART 13 — TOP 5 IMMEDIATE ACTIONS

1. **TDS/SDS PC2508C-X3** (và PC2506C) + **thành phần glass HPG1 (đặc biệt Al2O3, Ba, Ca, Mg)**. Hai thông tin này quyết định NSF/St-StS có ý nghĩa với HPG1 hay không.
2. **Chạy R1** (protocol `S02_Round2_HPG1.md` §1; template `R1_Sampling`/`R1_Decision`) trên MC chỉ định. Song song thu P.rate ≥ 2 MC và ExDO theo bin.
3. **Lên lịch R6** (`S02_R6_Run_Sheet.md`): chọn MC/tuần trong 2PL-246/254/255/256, ngày chuyển P3 → Ref, M1/M2 từ PE Manager, GR&R Microxam.
4. **Lấy mẫu NSF (Mw trong vùng hiệu quả), St-StS copolymer, PVS** kèm TDS/Mw. Bắt đầu **lab compatibility trên M1** và **isotherm hấp phụ lên bột glass HPG1** (không cần chờ gate).
5. **IP/EHS:** kiểm tra family của US 9,053,736 tại VN/JP/CN với bộ phận IP. EHS review cho NSF/St-StS/PVS (COD) và SHMP (P).

---

# PART 14 — REQUIRED INFORMATION FROM PROCESS ENGINEER

| # | Thông tin | Dùng cho |
|---|---|---|
| 1 | **Thành phần glass HPG1** (Al2O3, Ba, Ca, Mg, Na, B, Zn…) | Cơ chế hấp phụ NSF (site Al); dự đoán ion leach |
| 2 | **TDS/SDS PC2508C-X3**, PC2506C; lý do áp dụng; kết quả D20 Test 2 | Rank 3; đặc hiệu S trong EDX (R1) |
| 3 | TDS/CoA SIH-18PH, DGS-G0901 (D50, % solid, stabilizer, ion tạp) | Nền slurry |
| 4 | Kết quả đánh giá citric acid mới (file Judgment) | Rank 4 |
| 5 | SOP mixing production (thứ tự, thời gian, tốc độ khuấy); nghĩa của "19%" | REF, Part 8.5 |
| 6 | Thiết bị lab: DLS, LPC, zeta, viscometer, turbidimeter, **TOC**, ICP, IC, ly tâm, SEM-EDX, XRD; có máy polish nhỏ hoặc coupon không | Part 8–9, R1 |
| 7 | P.rate ≥ 2 MC; ExDO theo bin slurry life (cùng MC) | Baseline Y1/Y2 |
| 8 | Giới hạn xả thải (P, COD, nitrat) và quy trình EHS phê duyệt hóa chất mới | Part 11 |
| 9 | Margin M1/M2, non-inferiority (PR, defect, ExDO) do PE Manager chốt | Go/No-Go |
| 10 | MC và lịch cho R1/R6/machine test; ngày chuyển P3 → Ref | Part 10, R6 |

---

# PART 15 — VERIFIED SCIENTIFIC REFERENCES

> "Bản gốc" = đã đọc claim, ví dụ hoặc bảng trên Google Patents ngày 2026-12-17/18. Các mục còn lại: tồn tại bản ghi (DOI/URL) qua tra cứu, phần lớn **chưa đọc toàn văn**.

| ID | Trích dẫn | DOI / URL | Loại | Xác minh |
|---|---|---|---|---|
| L1 | Doi H., Uchino Y., Nishimoto K. (Kao Corp) – *Method for manufacturing an aluminosilicate glass substrate for hard disks*, US 9,053,736 B2 (2015); priority JP2010-096972 | https://patents.google.com/patent/US9053736 | (A) patent | **Bản gốc**: claim 1–13, Table 1 (11 polymer), phương pháp đo K, Example 3 (citric). Pháp lý US: hết hiệu lực 2023-07-17 do không nộp phí (theo Google Patents) |
| L-a | Miyatani K. (Asahi Glass) – *Polishing liquid and polishing method*, US 8,349,042 B2 (2013) | https://patents.google.com/patent/US8349042B2/en | (A) patent | **Bản gốc** (Round 1 §3) |
| L2 | HOYA – *Method for producing glass substrate for magnetic disk*, US 9,038,417 | https://patents.google.com/patent/US9038417 | (A) patent | Theo tóm tắt; chưa đọc lại bản gốc |
| L3 | Kao – CN102863943B | https://patents.google.com/patent/CN102863943B/en | (A) patent | Tóm tắt |
| L3b | Kao – *Polishing composition*, US 8,956,430 B2 | https://patents.google.com/patent/US8956430 | (A/C) patent | Theo kết quả tìm kiếm; chưa đọc bản gốc |
| L4 | *Particle size and surfactant effects on CMP of glass using silica-based slurry*, Applied Optics 49(28), 2010 | https://www.osti.gov/biblio/22036536 | (A) | Tác giả chưa xác minh |
| L5 | Depasse J., Watillon A. – *The stability of amorphous colloidal silica*, JCIS 33(3) (1970) 430–438 | 10.1016/0021-9797(70)90235-3 | (B) | DOI |
| L6 | Kobayashi M. et al. – *Aggregation and charging of colloidal silica particles: effect of particle size*, Langmuir 21 (2005) 5761 | 10.1021/la046829z | (B) | DOI |
| L7 | Metin C.O. et al. – *Stability of aqueous silica nanoparticle dispersions*, J. Nanopart. Res. 13 (2011) 839 | 10.1007/s11051-010-0085-1 | (B) | DOI |
| L8 | Trompette J.L., Meireles M. – JCIS 263 (2003) 522 | DOI chưa xác minh | (B) | Theo reference list |
| L9 | van der Linden M. et al. – J. Phys. Chem. Lett. (2015) | https://arxiv.org/abs/1508.07020 | (B) | Volume/pages chưa xác minh |
| L10 | Rubio J., Kitchener J.A. – JCIS 57 (1976) 132 | DOI chưa xác minh | (B) | Theo reference list |
| L11 | Kawasaki S., Kobayashi M. – Colloids Surf. A (2018) | 10.1016/j.colsurfa.2017.10.033 | (B) | Tiêu đề cần kiểm tra |
| L12 | Hommel H. et al. – Z. Phys. Chem. 215 (2001) 593 | 10.1524/zpch.2001.215.5.593 | (B) | Tác giả cần kiểm tra |
| L13 | PMAA adsorption on functionalized silica (HAL) | https://hal.archives-ouvertes.fr/hal-03576299 | (B) | Tác giả chưa xác minh |
| L14 | Choi W., Lee S.-M., Abiade J., Singh R.K. – J. Electrochem. Soc. 151(3) (2004) G185 | DOI chưa xác minh | (C) | Theo reference list |
| L16 | Amjad Z. – Water Treatment 9 (1994) 47 | https://lubrizol.com/-/media/Lubrizol/Water-Treatment/Documents/Carbosperse-Library/Inhibition-of-Barium-Sulfate-Precipitation--Effects-of-Additives-Solution-pH-and-Supersaturation.pdf | (D) | — |
| L17 | *Low molecular weight polyvinyl sulfonate for low pH barium sulfate scale control*, US 4,710,303 | https://patents.google.com/patent/US4710303 | (D) patent | Theo tóm tắt (most effective below pH 4) |
| L18 | US 5,486,294 – BaSO4/SrSO4 scale at low pH | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5486294 | (D) patent | — |
| L19 | Iler R.K. – *The Chemistry of Silica*, Wiley 1979, ISBN 978-0-471-02404-0 | https://search.worldcat.org/oclc/4492856 | (B) sách | Trang cụ thể cần đối chiếu |
| L20 | US 8,821,215 B2 – *Polypyrrolidone polishing composition* | https://patents.google.com/patent/US8821215 | (C) patent | Khoảng PVP chưa xác định đúng patent |
| **L21** | Tiraferri A., Maroni P., Borkovec M. – Phys. Chem. Chem. Phys. (2015) – hấp phụ PSS lên silica cùng dấu điện tích, được thúc đẩy bởi counterion đa hóa trị | 10.1039/c5cp00910c (https://pubs.rsc.org/en/content/articlehtml/2015/cp/c5cp00910c) | (B) | Theo tóm tắt kết quả tìm kiếm; **tiêu đề chính xác, volume và trang chưa đối chiếu**; pH 6.0 |

Tài liệu CeO2 trong `A_Additive_Slurry_FP.md` **không được dùng**.

---

# KẾT THÚC SESSION 1 (v2)

### 1. Recommended Additive Shortlist (HPG1)
1. **NSF** (β-naphthalenesulfonate–formaldehyde condensate, Mw trong vùng hiệu quả của L1).
2. **Styrene–styrenesulfonic acid copolymer.**
3. **PC2508C-X3** – tối ưu dose (đang dùng; TDS trước).
4. **Citric acid** – tối ưu dose / combo với #1–#2.
5. **PVS** – chỉ cho nhánh BaSO4 (gate R1).
- Dự phòng: SHMP.
- **Loại:** H2O2, ascorbic/erythorbic, KOH, IPA, RC-591, fluorosilicic acid, EDTA, polyamine. PSS homopolymer, AA/AMPS và nonionic polymer bị hạ xuống P3.
- **Không phải additive:** SIH-18PH, DGS-G0901, SHOROX A-10, LUMINOX TE-98, FO#1000, A#800.

### 2. Scientific Justification
- Ở pH 2, silica gần IEP; ổn định nhờ hydration (L5); cation đa hóa trị phá ổn định (L7). Suy giảm theo life của HPG1 phù hợp với tích lũy ion và pha rắn (W37, L-a, D18) **[SH]**.
- **Polysulfonate không hấp phụ lên silica ở pH acid** (L1: 0–1.1%; L21). Vai trò khả dĩ của chúng là **điều chỉnh bề mặt glass** qua site Al2O3 (NSF, St-StS; L1) hoặc **ức chế BaSO4** (PVS; L17). Không phải dispersant.
- Bằng chứng có đối chứng duy nhất cho glass HDD ở pH acid là bảng 11 polymer của L1. Bảng này chọn NSF / St-StS và loại PSS / PVS / AA-AMPS / PAA cho mục tiêu bề mặt.
- Mọi nhận định đều ở mức **[SH]** đối với HOYA. Chưa có [CF] tại HOYA FP.

### 3. Lab Screening Plan
- Nền REF có PC2508C-X3, pH 2. Matrix M1 (tươi) và **M2 (slurry HPG1 #20–30)**.
- Controls REF, REF-pH, REF-IS.
- Dose theo **isotherm hấp phụ lên bột glass HPG1** (K, A_m; phương pháp L1) hoặc theo tỷ lệ mol với ion ICP.
- Đo 0–48 h: pH, conductivity, DLS + **LPC**, turbidity, viscosity, zeta, filterability 0.1 / 0.04 µm, polymer tự do.
- ≥ 3 lần pha độc lập; mixed model + Dunnett + TOST.
- Gate: compatibility trên M1 làm ngay; screening trên M2 sau R1/R6.

### 4. Expected Technical Risks
| Rủi ro | Ứng viên | Kiểm soát |
|---|---|---|
| **HPG1 không có Al2O3 (hoặc rất ít)** → NSF / St-StS không hấp phụ, không hiệu quả | NSF, St-StS | Thành phần glass + isotherm trên bột HPG1 trước khi mua số lượng |
| Bridging bởi Ba/Ca/Mg giữa polysulfonate và silica trong slurry đã dùng | NSF, St-StS, PVS | Test bắt buộc trên M2; LPC theo dose |
| RR giảm do polymer hấp phụ lên glass | NSF, St-StS | Dose thấp nhất đạt yêu cầu; đo PR |
| Tương tác với PC2508C-X3 | Tất cả | REF luôn có PC2508C-X3; arm REF − PC2508C-X3 |
| Nghẹt filter 0.1 / 0.04 µm | Polymer | Filterability |
| Thủy phân, mất tác dụng | SHMP | Ortho-P |
| Giả thuyết BaSO4 sai | PVS, SHMP | R1 trước |
| Kết quả từ 1 MC hoặc patent n = 1 | Tất cả | ≥ 2 MC; mixed model; không roll-out từ pilot |
| IP (family JP/CN), EHS (COD, P) | NSF, St-StS, SHMP | IP + EHS review |

### 5. Immediate Next Actions
Xem Part 13:
1. TDS PC2508C-X3 và thành phần glass HPG1.
2. R1.
3. Lịch R6.
4. Mẫu NSF / St-StS / PVS; compatibility M1; isotherm trên bột HPG1.
5. IP / EHS.

---

**SESSION 1 COMPLETED.**
**READY TO START SESSION 2.**
