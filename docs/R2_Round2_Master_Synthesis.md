# MASTER SYNTHESIS – ROUND 2 (HPG1, FP RS-F) · Topic A (Additive Slurry) & Topic B (FP Program)

> Master – Research Project Manager · 2026-12-17 · Item mục tiêu: **HPG1** (RS-F V1 Hamai)
>
> **Nguồn chính** (không chỉnh sửa, chỉ trích):
> - Session 02 (Topic A): `docs/S1_Final_HPG1_Additive_Report.md` (2e46602), `docs/S02_Round2_HPG1.md` (f1adb19), `docs/S1_Additive_SiO2_FP_Slurry.md`, template `templates/S1_HPG1_Data_Templates.xlsx` – nhánh `claude/session1-additive`.
> - Session 01 (Topic B): `docs/S01_Round1_FP_Program.md`, `docs/S01_Round2_HPG1.md` (62fb71b), `docs/S01_P1_Results_W50.md` (9f3376d) – nhánh `claude/session2-fp-program`.
> - Master: `docs/KB_Research_Knowledge_Base.md`, `docs/kb/HPG1_Ref_Condition.md`, `docs/B_FP_Program_Edge_Quality.md`, `docs/00_Executive_Summary_and_Actions.md` (danh mục R9–R15).
> - Raw data người dùng gửi (**không** có trong repo): `Sum_HPG1_V7.xlsm` (P.rate, 1 MC 2PL-254), `W50 - Raw data & charts report v2.xlsx` (ExDO/FPSR, 12 MC và 4 MC).
>
> **Nhãn:**
> - **[DATA]** = số liệu HOYA tính trực tiếp (không hàm ý nhân quả).
> - **[HYP]** = giả thuyết có cơ sở (tài liệu hoặc dữ liệu gián tiếp).
> - **[NEW]** = ý tưởng mới, chưa có dữ liệu.
> - **[EV]** = cần kiểm chứng thực nghiệm.
>
> **Nguyên tắc:** không có nồng độ, thông số máy hay điều kiện test mới. Mọi mức trong kế hoạch đều là mức **đã chạy** tại HOYA, hoặc được xác định bằng phương pháp đo (adsorption titration, ICP) **sau khi** có dữ liệu.

**Mục lục:**
1. Executive Summary
2. Topic A – Technical Review (Additive Slurry)
3. Topic B – Technical Review (FP Program)
4. Practical Implementation Plan
5. Management Report Outline
6. Final requests A–E
7. Truy vết nguồn

---

# 1. EXECUTIVE SUMMARY

### 1.1 Phát hiện quan trọng
| # | Phát hiện | Cơ sở | Mức |
|---|---|---|---|
| E1 | **Ski-jump cuối slurry life ở HPG1 là thành phần "shape", không đi qua FPSR.** Ref, pad < 50 h: ExDO 23.35 → 14.18 nm từ slurry #1 → #20–30, trong khi FPSR chỉ 0.899 → 0.861 µm. Độ dốc ExDO = −0.22 nm/batch [−0.36; −0.08], và **không đổi** khi đưa FPSR vào model. Pad ≥ 50 h: phẳng (+0.02 [−0.18; +0.22]) | W50 Ref-only, 4 MC, ~6 tuần | [DATA] → cơ chế [HYP] |
| E2 | **Thêm thời gian code 50 không chữa được ski-jump cuối life.** +1.5 min ở slurry #20–30: FPSR 0.861 → 1.005 µm, nhưng ExDO 14.18 → 10.43 nm, NG LSL 1.34 → 3.66%. So cùng kỳ với các MC khác: 10.43 vs 12.33 nm | W50 Phase 3, 4 MC, trước/sau + cùng kỳ | [DATA] |
| E3 | **Giảm tải 650 → 600 kg ở slurry #1 không giảm ExDO**: +0.43 nm [−0.20; +1.06]; FPSR −0.034 µm. ExDO **không phụ thuộc** FPSR đo ở mức disk (độ dốc +0.5 nm/µm [−0.6; +1.6]). Khác báo cáo 4M (−1.9 nm, 10 MC) | W50 "600 kg MP", 12 MC, chỉ slurry #1 | [DATA]; độ dốc có thể bị kéo về 0 do FPSR phân giải 0.1 µm |
| E4 | **PR giảm ~26–29% theo slurry life** (bin 2–6 → 25–30), ở cả 3 tier pad life. Bảng code 50 hiện hành bù gần đủ (tỷ lệ thực/cần = 0.95–1.02). Riêng slurry 1, SR có thể thấp hơn 4–15% | Sum_HPG1_V7, 1 MC 2PL-254 | [DATA – 1 MC] |
| E5 | **Bằng chứng HOYA cho thấy slurry là yếu tố chính của suy giảm cuối life.** Refresh slurry @#15 "solved ExDO drop"; simulation W37: "slurry là factor chính, pad thứ yếu" | W37 (`02` §3.3, §3.8), 1 MC | [DATA – n nhỏ] |
| E6 | **Glass HPG1 chứa Ba/Ca/Mg, và slurry được bổ sung SO4²⁻ liên tục** (Na2SO4 + H2SO4 refill 5 mL/batch) → nguy cơ BaSO4 / keo tụ silica do cation đa hóa trị | W37; D20; Metin 2011; US 8,349,042 | [HYP] |
| E7 | **P1-3 (bất đối xứng side A/B tại 40 h) đóng.** Disk có thể bị lật ngẫu nhiên khi đo Microxam → side A/B không gắn với platen | Người dùng xác nhận | [DATA] |

### 1.2 Hướng nghiên cứu tiềm năng
1. **R6 – Slurry swap @#20** (phép thử nhân quả trực tiếp cho E1/E5): nếu slurry mới hồi phục ExDO thì nguyên nhân nằm ở slurry và đảo ngược được → mở đường cho additive. Nếu không → chuyển hướng sang pad/program.
2. **R1 – Phân tích slurry aging** (ICP, IC, LPC, SEM-EDX theo slurry #): phân biệt BaSO4 / silica aggregation / glass debris.
3. **Additive hướng "duy trì slurry cuối life"**: sulfonated anionic polymer là ứng viên duy nhất có cơ sở cho cả dispersion ở pH 2 lẫn ức chế BaSO4 ở pH < 4 [HYP].
4. **Program cuối chu kỳ (yếu tố A – khối sau main)**, thu hẹp về slurry #20–30, pad < 50 h. Chỉ làm sau safe check S1–S8.
5. **Capacity**: nếu giữ được PR ở mức bin 2–6, tổng code 50/life giảm tối đa ~30 min (~13–15%) [HYP, cận trên, 1 MC].

### 1.3 Rủi ro kỹ thuật chính
- Kết luận dựa trên ít MC (1 MC cho PR; 4 MC, ~6 tuần cho Ref slurry life). Các so sánh trước/sau theo thời gian có thể bị nhiễu.
- FPSR phân giải 0.1 µm → không phát hiện được hiệu ứng SR nhỏ.
- Additive mới tương tác với PC2508C-X3 (chưa có TDS); nguy cơ bridging, nghẹt filter 0.1/0.04 µm, giảm RR.
- Đổi khối step (A1) **chưa từng chạy trên HPG1** → cần safe check thiết bị.
- R6 và Phase 3 của S01 cạnh tranh cùng MC/pad → nhiễu nếu chạy song song.

### 1.4 Đề xuất ưu tiên
| Ưu tiên | Việc | Lý do |
|---|---|---|
| **P1** | R6 slurry swap @#20 + R1 lấy mẫu trong cùng run | Một run trả lời câu hỏi gate cho cả hai topic |
| **P1** | Mở rộng dữ liệu Ref: ExDO theo **mọi** slurry #, ≥ 4 MC, ≥ 3 tháng, kèm P.rate ≥ 2 MC | Xác nhận E1, E4 trước khi đầu tư test |
| P2 | TDS PC2508C-X3; chuẩn bị lab R1/R2 | Điều kiện cần cho Topic A |
| P2 | Safe check S1–S8 cho A1 | Điều kiện cần cho Topic B P2-1 |
| P3 | Lab screening additive / DOE program A1 | Chỉ sau gate |

---

# 2. TOPIC A – TECHNICAL REVIEW (ADDITIVE SLURRY FP, SiO2, HPG1)

### 2.1 Scientific background
| Hạng mục | Nội dung | Nguồn / mức |
|---|---|---|
| Hệ slurry Ref | SIH-18PH 19% (colloidal silica); citric 0.65% + Na3PO4 0.65%; Na2SO4 10% dùng 0.50%; PC2508C-X3 15 mL/9 kg; pH 2 (H2SO4 5%, refill 5 mL/batch); life 30 batch (9 L); filter inlet 1 µm / outlet 0.1 µm / additive 0.04 µm | D20 [DATA] |
| Ổn định silica ở pH thấp | Silica bền ở vùng pH thấp kể cả khi điện ly cao (non-DLVO, hydration/acid–base); vùng kém bền nhất ~pH 5–6 | Depasse & Watillon 1970 (L5); Iler 1979 (L19) [HYP] |
| Cation đa hóa trị | Ba²⁺/Ca²⁺/Mg²⁺ mất ổn định silica mạnh hơn Na⁺ | Metin et al. 2011 (L7) [HYP] |
| Silica acid + glass chứa kiềm thổ | Elution → pH lệch → coagulation/gel | US 8,349,042 B2 (Asahi Glass; đã xác minh bản gốc; claim chỉ bảo hộ polyamine + acid ở pH ≥ 8) [HYP] |
| Polymer có điện tích ở pH 2 | Polycarboxylate gần như không ion hóa ở pH < 4.5 → hấp phụ bằng H-bond → nguy cơ bridging. −SO3⁻ ion hóa hoàn toàn | L10–L13; L1 [HYP] |

### 2.2 Chemical mechanisms (cho HPG1 cuối slurry life)
| ID | Cơ chế giả thuyết | Chuỗi nhân quả | Bằng chứng | Cách kiểm chứng |
|---|---|---|---|---|
| SH-1 | Pha rắn tích lũy (BaSO4 và/hoặc silica aggregate 0.1–1 µm) bịt pore pad | Ba²⁺ (elution từ glass) + SO4²⁻ (Na2SO4, H2SO4) → BaSO4; hoặc cation đa hóa trị → keo tụ silica → bám pad → bề mặt/độ nén pad đổi → phân bố áp suất mép đổi → ski-jump | W37 (Ba/Ca/Mg); L-a; L7; F7 (circulation 0.1 µm cải thiện) | R1 (cặn, dịch lọc, pad C5) |
| SH-2 | Nguyên nhân nằm trong slurry và **đảo ngược được** | Slurry mới → hồi phục ExDO | Refresh @#15, W37 simulation [DATA, n nhỏ] | **R6** |
| SH-3 | pH / ionic strength trôi theo life → removal không đều theo bán kính | Refill acid cố định 5 mL/batch | Suy luận | R1 (pH, conductivity) [yếu] |
| SH-4 | Màng slurry / ma sát thay đổi | Viscosity Δ (D13/D18) | Suy luận | R1 (viscosity, LPC) [yếu] |

**Điều kiện logic:** additive chỉ có thể sửa Y1 nếu **SH-2 đúng**. Nếu R6 âm tính → hướng pad/dressing/program (Topic B).

### 2.3 Literature review (đã xác minh tồn tại; chi tiết DOI/URL tại `S1_Additive_SiO2_FP_Slurry.md` Part 15)
| # | Tài liệu | Loại | Điểm liên quan HPG1 | Giới hạn |
|---|---|---|---|---|
| L1 | US 9,053,736 B2 – polymer sulfonic acid + colloidal silica, aluminosilicate glass HDD, pH 0.8–5 | Patent | Cùng hệ glass/abrasive/pH; giảm waviness | Patent, cần kiểm tra FTO |
| L2 | US 9,038,417 (HOYA) – H2SO4 + organic acid buffer, pH ≤ 3 | Patent | Vai trò buffer hữu cơ (citric hiện dùng) | — |
| L5 | Depasse & Watillon, JCIS 33 (1970) 430 | Peer-reviewed | Cơ chế bền của silica ở pH thấp | Không phải hệ polishing |
| L7 | Metin et al., J. Nanopart. Res. 13 (2011) 839 | Peer-reviewed | Ba²⁺/Ca²⁺/Mg²⁺ làm mất ổn định silica | Hệ brine |
| L10–L13 | PEO/PMAA hấp phụ trên silica theo pH | Peer-reviewed | Cảnh báo bridging ở pH thấp | — |
| L16 | Amjad, Water Treatment 9 (1994) 47 | Peer-reviewed | Ức chế BaSO4 theo nhóm chức/Mw | Hệ nước công nghiệp |
| L17 | US 4,710,303 – polyvinyl sulfonate, BaSO4, pH < 4 | Patent | Hợp với pH RS-F | Hệ scale |
| L-a | US 8,349,042 B2 | Patent (đọc bản gốc) | Elution kiềm thổ → keo tụ | Giải pháp của patent (pH ≥ 8) không áp dụng được |

**Khoảng trống [DATA]:** không có bài peer-reviewed nào nghiên cứu trực tiếp additive cho colloidal silica pH 2–4 trên glass HDD. Bằng chứng nhóm A chủ yếu là patent → mọi ứng viên đều **[EV]**.

### 2.4 Additive comparison matrix (HPG1)
| Rank | Ứng viên | Cơ chế kỳ vọng | Dispersion pH 2 | Ức chế BaSO4 | Rủi ro RR | Rủi ro filter/bridging | Bằng chứng | Gate |
|---|---|---|---|---|---|---|---|---|
| 1 | **Sulfonated anionic polymer** (NSF, PSS, AA/AMPS, PVS) | Electrosteric (−SO3⁻) + threshold inhibition | Có cơ sở | Có cơ sở (pH < 4) | Có thể giảm RR nếu hấp phụ mạnh lên glass | Overdose → depletion | L1, L3, L17 [HYP] | R1/R6 dương tính; TDS/Mw; FTO; tương thích PC2508C-X3; filterability 0.04 µm |
| 2 | **Citric acid** (tối ưu quanh 0.65%) | Buffer; chelant yếu ở pH 2 | Gián tiếp | Yếu | Trung tính | Thấp | L2; đang dùng [DATA] | Kết quả đánh giá citric mới |
| 3 | **PC2508C-X3** (đang dùng) / PC2506C | Chưa rõ | Chưa rõ | Chưa rõ | Chưa rõ | Chưa rõ | Đang dùng [DATA] | **TDS**; kết quả D20 Test 2 |
| 4 | **SHMP** | Sequester Ca/Mg | Yếu | Có (D) | Chưa rõ | Thủy phân nhanh ở pH thấp → P trong nước thải | L16 [HYP] | R1 xác nhận ion; đo ortho-P |
| 5 | **Nonionic polymer Mw thấp** (PEG/PVP/HEC) | Steric, giảm tái bám | Bridging ở độ phủ thấp | Không | Thường giảm RR | Kết tủa khi dư (L20) | L4, L10–L13, L20 [HYP] | Chỉ khi ưu tiên defect (Y3) |
| — | **SO4 → NO3** (R3) | Loại nguồn SO4 | — | Loại gốc | Chưa rõ | — | L-a (logic muối tan) [HYP] | R1 xác nhận Ba+S; D15–D17; **EHS** |
| Loại | H2O2, ascorbic/erythorbic, KOH, IPA, CEOLUS RC-591, EDTA (pH 2–3), fluorosilicic acid (cấm khi chưa có EHS), polyamine (L-a, cationic ở pH 2 + nằm trong claim) | Không có cơ chế phù hợp / rủi ro | | | | | S1 Part 4 | — |

### 2.5 Lab screening matrix (chỉ chạy sau gate R1 hoặc R6 dương tính)
| Khối | Nội dung | Ghi chú |
|---|---|---|
| Nền | REF = slurry HPG1 đủ thành phần **có PC2508C-X3**. Matrix M1 = slurry tươi; **M2 = slurry HPG1 lấy ở #20–30** | Additive mới luôn test trong nền có PC2508C-X3 |
| Control bắt buộc | REF; REF + nước (pha loãng tương đương); REF-IS (tăng ionic strength bằng muối nền); REF-pH (nếu cần) | Tách hiệu ứng additive khỏi hiệu ứng pha loãng / IS |
| Xác định dose | **Không đặt tùy ý.** (i) Adsorption titration → D_sat (mg/g SiO2); (ii) tỷ lệ mol với Ba/Ca/Mg đo bằng ICP (cho sequestrant); (iii) 0.5×/1×/2× mức đang dùng (citric, PC2508C-X3) | S1 §8.3 |
| Thiết kế | OFAT dose-response từng ứng viên (giai đoạn 1); tối thiểu 3 mức dose theo (i)–(iii) + REF | S1 §8.4 |
| Đo theo thời gian | 0 h, sau aging (thời gian aging = tương đương 30 batch – cần PE xác nhận cách quy đổi) | S1 §8.6 |
| Response | pH, conductivity, D50/PDI (DLS), **LPC > 0.5/1 µm**, zeta, viscosity, % solid, sedimentation, filterability 0.1 & 0.04 µm, ICP dịch tách (Ba/Ca/Mg/Si), IC SO4 | |
| Lặp | ≥ 3 lần pha độc lập/điều kiện | S1 §8.7 |

### 2.6 Evaluation methodology
- **Lab:** so với REF bằng mixed model / ANOVA với điểm thời gian lặp. Hiện tượng phân loại theo S1 §9.4: true dispersion (D50, LPC giảm, filterability giữ) vs viscosity-induced (lắng giảm do viscosity tăng) vs bridging (LPC tăng ở dose thấp).
- **Acceptance lab → máy (S1 §9.5):**
  - LPC và filterability 0.04 µm **không xấu hơn** REF;
  - pH drift trong giới hạn PE chốt;
  - không có kết tủa;
  - EHS đạt.
- **Máy:** `Y ~ Treatment + slurry# + pad_tier + Treatment×slurry# + (1|MC) + (1|Pad_ID)`, nhiệt độ làm covariate. Không dùng PR làm covariate cho chính PR.
- **Biến đầu ra:**

  | # | Biến | Vai trò |
  |---|---|---|
  | Y1 | ExDO #20–30 (mean / Std / NG LSL), theo tier pad | **Chính** (superiority) |
  | Y2 | PR tuyệt đối theo bin; tổng code 50/life | Capacity |
  | Y3 | AOI map risky, OSA, NW/MW, Ra/Rq, HMS/SectorMax OD | Non-inferiority |
  | Y4 | ExDO #1–19 | Non-inferiority |
  | Y5 | LPC, pH drift, filterability, EHS | Điều kiện kèm |

- **Margin Go/No-Go:** do PE Manager chốt **trước** khi test (không đặt trong báo cáo này).

### 2.7 Polishing test plan (Topic A)
| Bước | Thí nghiệm | Thiết kế | Điều kiện máy | Gate vào |
|---|---|---|---|---|
| A-0 | **R1** lấy mẫu slurry aging | Slurry #0/1/5/10/15/20/25/30; ≥ 2 MC × ≥ 2 life mỗi tier (pilot); control C0–C5; lọc offline 0.1 µm thể tích cố định | Ref, không đổi gì | TDS PC2508C-X3; thiết bị lab; MC chỉ định |
| A-1 | **R6** slurry swap @#20 | Cùng MC, cùng pad < 50 h; nhánh A tiếp tục slurry cũ / nhánh B slurry mới theo Ref; crossover giữa MC; code 50 theo bảng Ref | Chỉ thao tác đã chạy (thay slurry như refresh @#15) | Lịch máy; không trùng Phase 3 của S01 trên cùng MC |
| A-2 | **R2** ultrasonic lab | A0 Ref / A1 US + làm mát giữ T_ref / A2 US không làm mát / A3 gia nhiệt theo T(t) của A2 / (A4 không bù nước) | Lab | Spec thiết bị D13 (10 mục); T_ref (17 hay 23.5 °C) do người dùng chốt |
| A-3 | Lab screening (§2.5) | OFAT dose-response | Lab | R1 **hoặc** R6 dương tính |
| A-4 | Machine test additive | Paired MC / crossover, phân tầng tier pad, đủ ≥ 1 slurry life/nhánh; Y1–Y5 | Program **khóa** ở Ref; nếu PR đổi → bảng code 50 bù do S01 tính | Đạt acceptance lab |

### 2.8 Additive recommendation (Topic A)
- **Chưa khuyến nghị đưa additive nào vào production.** Chưa có dữ liệu HOYA nào cho thấy additive mới cải thiện HPG1.
- **Thứ tự đánh giá:**
  1. Gate R1/R6;
  2. Rank 3 (làm rõ PC2508C-X3 bằng TDS – có thể là sulfonate);
  3. Rank 1 (sulfonated polymer);
  4. Rank 2 (citric tối ưu dose);
  5. Rank 4/5 có điều kiện.
- **SO4 → NO3:** chỉ là phép thử giả thuyết BaSO4 trong lab, sau R1 + EHS. Không phải giải pháp production trực tiếp (nitrat là oxidizer và gây vấn đề nước thải).

### 2.9 Addendum 2026-12-18 – cập nhật từ Session 02 v2 (`docs/S1_Additive_SiO2_FP_Slurry_v2.md`, claude/session1-additive ef73dce)
> Theo báo cáo của Session 02 (Master chưa tự đối chiếu bản gốc). Thay thế các điểm tương ứng ở §2.1, §2.4, §2.8.
- **US 9,053,736 B2 (Kao, đọc bản gốc; US hết hiệu lực 2023-07-17):** bảng 11 polymer ở pH 1.5, silica 25 nm 9%, glass aluminosilicate.
  - Waviness tương đối: NSF Mw 14,000 → 84; butyl-NSF co-condensate → 86/88; styrene–styrenesulfonic → 87. PSS 100, PVS 99, AA/AMPS 100, PAA 103, NSF Mw 1,400 → 100.
  - Hấp phụ lên colloidal silica chỉ 0–1.1%. Cơ chế patent nêu: hấp phụ lên site Al2O3 của glass; không hiệu quả trên silicate thuần hay Ni–P.
  - ⇒ **Đính chính:** polysulfonate **không** phải dispersant silica ở pH acid (khác §2.4 Rank 1 "electrosteric cho silica"). Hiệu quả trên HPG1 phụ thuộc HPG1 có Al2O3 hay không [HYP → cần thành phần glass].
- **Tài liệu mới:** Tiraferri, Maroni, Borkovec, PCCP 2015, DOI 10.1039/c5cp00910c – PSS không hấp phụ lên silica với Na⁺ nhưng hấp phụ khi có counterion đa hóa trị (pH 6) → cảnh báo bridging trong slurry cuối life có Ba/Ca/Mg [HYP].
- **Shortlist mới (S02 v2):** (1) NSF; (2) styrene–styrenesulfonic copolymer; (3) PC2508C-X3 (dose, cần TDS trước); (4) citric (dose/combo); (5) PVS – chỉ nhánh BaSO4, gate R1. SHMP dự phòng; PSS homopolymer hạ xuống P3.
- **Dose:** theo isotherm hấp phụ Langmuir lên bột glass HPG1 (phương pháp của patent, đo TOC). Mức 0.01 wt% trong patent chỉ dùng để kiểm tra chéo, không phải đề xuất.
- **Thông tin cần thêm (P1):** thành phần glass HPG1 (Al2O3, Ba, Ca, Mg).

---

# 3. TOPIC B – TECHNICAL REVIEW (FP PROGRAM → EDGE QUALITY, HPG1)

### 3.1 Polishing mechanisms
| Cơ chế | Nội dung | Nguồn |
|---|---|---|
| Preston | Removal cục bộ h(x) = ∫ Kp·p(x,t)·\|v_rel(x,t)\| dt. Kp phụ thuộc slurry, pad, nhiệt độ, slurry/pad life → **không hằng số** | Preston 1927 (R9); Luo & Dornfeld 2001, DOI 10.1109/66.920723 (R11) |
| Contact mechanics mép | Disk lún vào pad → gradient biến dạng → tập trung/biến đổi áp suất tại mép → roll-off/dub-off; quan hệ pressure–roll-off **không đơn điệu** | Chen et al. 2024, DOI 10.3390/ma17194761 (R12, wafer Si); nhóm US patent R13 (cần đọc full text) |
| Kinematics DSP | v_rel = (ω_c − ω_p)·ẑ×R_c + (ω_s − ω_p)·ẑ×ρ; hai platen khác tốc độ → hai mặt không thể cùng đồng đều | R14 (Zhang 2022, DOI 10.1007/s00170-021-08186-w); R15 (Satake 2025) |
| Bổ sung từ dữ liệu HPG1 | Edge cuối slurry life thay đổi **không qua** tổng removal → trạng thái pad/slurry làm đổi **phân bố** p(r) hoặc Kp(r) gần mép | E1, E2 [DATA → HYP] |

**Giới hạn:** pad viscoelastic, glazing, disk tự xoay trong lỗ carrier, incoming shape từ PP (PP–FP chênh ~25 nm) → lý thuyết chỉ định hướng, phải xác định bằng dữ liệu.

### 3.2 Parameter effect analysis (chỉ dữ liệu HOYA)
| Thông số | Mức đã chạy | Ảnh hưởng quan sát | Mức tin cậy |
|---|---|---|---|
| Weight main (slurry #1) | 650 → 600 kg | FPSR −0.034 µm; ExDO không đổi (12 MC); khác 4M (−1.9 nm) | [DATA], trước/sau |
| Thời gian code 50 cuối life | +1.5 min @#20–30 | FPSR ↑, **ExDO ↓, NG LSL ↑** | [DATA], 4 MC |
| Thời gian code 50 slurry #1 | 600 kg −0.5 min | FPSR 0.899 → 0.774; ExDO 23.35 → 19.78 | [DATA], 4 MC, trước/sau |
| Speed theo pad life | 15/11 (< 40 h) / 15/8 (> 40 h) | D09: 15/8 có PR thấp hơn ~8.8–9%; OD rough ở pad > 40 h | [DATA], deck W15 |
| Pad life | < 50 h vs ≥ 50 h | Độ dốc ExDO theo slurry: −0.22 vs +0.02 nm/batch | [DATA], 4 MC |
| Side A/B (Revo 2, 15/8) | — | Không kiểm định được (disk lật ngẫu nhiên) | Đóng |
| End step 8/10 | Ref HPG1 đã có | Lợi ích B của D11 (GD7S) có thể đã nằm sẵn trong Ref | [HYP] |
| Khối sau main (A1: 450/300 kg, Cond 4) | Chỉ chạy trên GD7S/HLAO | **Chưa chạy trên HPG1** | — |

### 3.3 FPSR mechanism
- **Định nghĩa:** FPSR = FP stock removal (µm), target 0.8, LSL 0.3, cửa sổ W37 0.70–0.85. Đo dạng QC, phân giải 0.1 µm. Không tự định nghĩa thêm công thức toán học.
- **P.rate (Sum_HPG1_V7)** = FPSR / thời gian code 50 (đã kiểm tra trên dòng mẫu: 1.1/8.633 = 0.1274). P.rate chứa cả removal của các step cố định → không phải PR thuần của code 50.
- **Logic bù (S01 §6.3):**
  - r = P·t50/(t50 + t_f);
  - **t50_new = SR_target / r_treat − t_f**, với t_f = 2:10 (các step 650 kg). Kiểm tra độ nhạy với t_f = 2:34.
  - Chỉ dùng để **giữ SR**, không dùng để giữ ExDO.
- **Vai trò của FPSR với ExDO:**
  - Ở slurry #1, giảm FPSR đi kèm giảm ExDO (Phase 3).
  - Ở mức disk, không dự báo được ExDO.
  - Ở cuối life, quan hệ đổi dấu.
  - ⇒ FPSR là **điều kiện cần** (cửa sổ SR), **không phải đòn bẩy chính** cho ski-jump cuối life [DATA → HYP].

### 3.4 Historical data analysis – tổng hợp
| Bộ dữ liệu | Nội dung | Kết quả | Giới hạn |
|---|---|---|---|
| Sum_HPG1_V7 (P.rate) | 1 MC 2PL-254, 07–11/2026, Ref 8,542 / Test 6,316 dòng | PR_rel theo tier × bin (E4) | 1 MC; đếm theo slip; SR 0.1 µm |
| W50 "600 kg MP" | 12 MC, 01-06 → 30-11-2026, chỉ slurry #1 | E3; mediation ≈ 0 | Trước/sau; item mix (FE item) |
| W50 Phase 3 (Ref-only) | 4 MC, 01-08 → 14-09-2026 | E1 (độ dốc theo slurry #, theo pad) | ~6 tuần; ExDO lấy mẫu chủ yếu ở #1/10/20/30 |
| W50 Phase 3 (P3 vs Ref) | +1.5 min @#20–30 | E2 | Người dùng: các test biến động nhiều → chỉ tham khảo |
| Tendency ExDO.xlsx | V1 mỗi disk 2 dòng; "ExDO (um)" thực ra là nm | Cảnh báo đơn vị đếm khi so V1/V2 | Cấu trúc dữ liệu |
| W37 / 4M (`02`) | Chỉ số tổng hợp | Ref cũ (slurry 1 = 6.5 min) | Không dùng làm baseline cho Ref hiện hành |

### 3.5 DOE design (Topic B)
| ID | Câu hỏi | Thiết kế | Mức (đều đã chạy) | Response | Điều kiện trước |
|---|---|---|---|---|---|
| B-DOE1 = **R6** (chung với Topic A) | Ski-jump cuối life có đảo ngược bằng slurry mới không? | Swap @#20, crossover, pad < 50 h | Thay slurry theo Ref | ExDO #20–30, NG LSL, FPSR | Lịch MC |
| B-DOE2 = **P2-1 (yếu tố A)** thu hẹp | Khối sau main ảnh hưởng ski-jump cuối life? | A0 (M32 2:00 @650 + M09 0:10 @170) vs A1 (sub step 2:00 @450 + 1:00 @300, theo Cond 4). Chỉ áp ở slurry #20–30, pad < 50 h; Ref và Test **song song cùng kỳ** trên MC khác nhau, hoặc crossover | A0/A1 | ExDO A/B, Dub off, FPSR; constraint: PR, HMS Wq, SectorMax OD, OSA/Z-channel, disk stick, capacity | **Safe check S1–S8**; kết quả R6 (nếu R6 dương tính mạnh → ưu tiên Topic A) |
| B-DOE3 | Bảng code 50 khi treatment đổi PR | Tính t50_new theo tier × bin từ r_treat đo ≥ 2 MC; chạy song song Ref | Chỉ đổi t50 | FPSR theo bin, trong cửa sổ ở **mọi** bin | Có PR_treat |
| (Đóng) P1-3 | L − U = 2·Revo | — | — | — | Cần cách đánh dấu mặt disk mới mở lại |

- **Cỡ mẫu:** tính từ σ_batch, σ_MC của W50 (S01 sẽ tính). Chưa đặt con số ở đây.
- **Safe check S1–S8** (maintenance/maker): số step tối đa / ramp; giới hạn tải joban/carrier (EG 0.4T / SUS 0.45T); speed 10/4 ở 300 kg; quy tắc speed theo pad; disk stick khi kết thúc 4/5; slurry flow/circulator stop 10 s; interlock và vỡ disk; dressing.

### 3.6 Quality evaluation
| Chỉ tiêu | Cách đánh giá | Ghi chú |
|---|---|---|
| ExDO (nm, Microxam), spec −15/40 | Mean, Std, NG LSL/USL, Cpk theo tier × bin slurry; đơn vị = disk (trung bình 2 side) | Side A/B không gắn với platen |
| FPSR | Trong cửa sổ 0.70–0.85 µm ở mọi bin | Phân giải 0.1 µm |
| Dub off, ROR | Theo disk | Cần nguồn dữ liệu (`11. Dub off…`) |
| Defect | OSA rubbing / disk stick (program); AOI map risky, OSA scratch (slurry); OD rough / SectorMax OD (program/pad) | Phân loại theo nguồn |
| HMS Wq | Ràng buộc t50 tối thiểu (3.5 min code 50 → Wq xấu) | Người dùng xác nhận mốc là code 50 |
| MSA | GR&R Microxam #208/#209/#301/#303 | **Chưa có** |

### 3.7 Optimization strategy
1. **Giai đoạn chẩn đoán:** R6 (+R1) xác định nguồn gốc ski-jump cuối life: slurry (đảo ngược được) hay pad/program.
2. **Nhánh "slurry":** Topic A dẫn (additive/refresh/circulation). Topic B giữ program, chỉ tính bù t50 để giữ SR.
3. **Nhánh "pad/program":** Topic B dẫn (B-DOE2, chỉ ở slurry #20–30, pad < 50 h). Topic A giữ slurry Ref.
4. **Tối ưu đa mục tiêu:** Y1 tối đa hóa; Y2 (capacity) thứ hai; Y3/Y4 non-inferior. Quyết định theo ma trận Go/No-Go với margin do PE Manager chốt trước.
5. **Xác nhận:** pilot 2 MC → ≥ 4 MC đủ ≥ 1 vòng pad life → roll-out.

---

# 4. PRACTICAL IMPLEMENTATION PLAN

### 4.1 Topic A – Additive Slurry
| # | Task | Objective | Required input | Method | Expected output | Priority | Dependency |
|---|---|---|---|---|---|---|---|
| A1 | Thu TDS/SDS PC2508C-X3 và PC2506C | Biết có sulfonate/S, Mw, active % | Supplier/purchasing | Yêu cầu tài liệu | Xếp hạng Rank 3; đặc hiệu tín hiệu S trong EDX | P1 | — |
| A2 | Mở rộng P.rate ≥ 2 MC + ExDO theo bin 2PL-254 | Xác nhận E4 (PR −26–29%), ghép PR với ExDO | Sum_HPG1 các MC khác | Template `Batch_PR`, `Ref_PR_bins` | PR_rel theo tier × bin có CI | P1 | Raw data |
| A3 | **R1** lấy mẫu slurry aging | Phân biệt BaSO4 / aggregation / debris | MC chỉ định; ICP, IC, DLS, LPC, SEM-EDX, XRD | Protocol R1; `R1_Sampling`, `R1_Decision` | Verdict SH-1; hồ sơ ion theo life | P1 | A1; thiết bị lab |
| A4 | **R6** slurry swap @#20 (chung với B) | Kiểm chứng SH-2 | Lịch MC; pad < 50 h | Crossover; `R6_Swap`; mixed model | Gate cho screening additive | P1 | Lịch S01 Phase 3 |
| A5 | R2 ultrasonic lab | Tách nhiệt vs dispersion | Spec thiết bị D13; T_ref | Arm A0–A3(A4) | Hiệu ứng dispersion thật | P2 | Spec thiết bị |
| A6 | Lab screening additive | Chọn ứng viên đạt acceptance | Mẫu supplier + TDS; matrix M2 | §2.5 | Shortlist ≤ 2 ứng viên | P2 | A3 hoặc A4 dương tính |
| A7 | R3 SO4 → NO3 (lab) | Kiểm chứng giả thuyết BaSO4 | R1 Ba+S; D15–D17; EHS | Lab | Có/không giảm cặn | P3 | A3, EHS |
| A8 | Machine test additive | Xác nhận Y1/Y2 | Ứng viên đạt lab; bảng t50 bù | Paired MC / crossover | Go/No-Go | P3 | A6; B3 |

### 4.2 Topic B – FP Program
| # | Task | Objective | Required input | Method | Expected output | Priority | Dependency |
|---|---|---|---|---|---|---|---|
| B1 | Mở rộng Ref: ExDO theo **mọi** slurry #, ≥ 4 MC, ≥ 3 tháng | Xác nhận E1 (−0.22 nm/batch) và tương tác pad | Dữ liệu ExDO + slurry # + pad life | MixedLM (1\|MC), spline slurry #, FPSR covariate | Độ dốc và CI theo tier | P1 | Raw data |
| B2 | R6 (chung với A4) | Phân nhánh slurry vs pad/program | — | Như A4 | Nhánh tối ưu | P1 | Lịch MC |
| B3 | Bảng t50 bù theo tier × bin | Giữ SR khi PR đổi | PR_treat ≥ 2 MC; t_f | S01 §6.3 | Bảng t50 đề xuất + Δcapacity | P2 | A2/A8 |
| B4 | Safe check S1–S8 | Đảm bảo an toàn cho A1 | Maintenance/maker | Checklist | Cho phép/không cho phép A1 | P2 | — |
| B5 | Đối chiếu báo cáo 4M (−1.9 nm) với W50 (+0.43 nm) | Giải thích mâu thuẫn | Data 4M (`Data 1 line ExDO giam weight.xlsx`) | Cùng model, cùng phạm vi | Nguyên nhân khác biệt | P2 | Raw data |
| B6 | B-DOE2 (P2-1 yếu tố A, slurry #20–30, pad < 50 h) | Đòn bẩy program cho ski-jump | B4 OK; R6 kết quả | Song song cùng kỳ / crossover | Hiệu ứng A1 vs A0 | P3 | B2, B4 |
| B7 | MSA Microxam | Biết sai số đo so với hiệu ứng | GR&R | Study GR&R | σ_meas | P2 | — |
| B8 | SR ở slurry 1 (có thể thấp hơn 4–15%) | Kiểm tra rủi ro LSL ở slurry 1 | FPSR theo bin ≥ 2 MC | Thống kê | Có/không cần chỉnh t50 slurry 1 | P2 | A2 |

---

# 5. MANAGEMENT REPORT OUTLINE (cho Production Engineering Manager)

| Mục | Nội dung chính | Bằng chứng / slide gợi ý |
|---|---|---|
| **Background** | HPG1 FP (RS-F V1): ExDO giảm (ski-jump) cuối slurry life; PR giảm ~26–29% theo life → code 50 kéo dài 6 → 8 min (capacity) | Bảng Ref 3 tier; biểu đồ PR_rel (E4); biểu đồ ExDO theo slurry # (E1) |
| **Objective** | (1) Giảm ski-jump slurry #20–30 (ExDO mean, NG LSL); (2) giảm tổng thời gian code 50/life; (3) không xấu chất lượng khác | Y1–Y5; cận trên capacity ~30 min/life [HYP] |
| **Technical Hypothesis** | H1: ski-jump cuối life là thành phần shape do trạng thái slurry (đảo ngược được) [SH-2]; H2: cơ chế là tích lũy pha rắn (BaSO4/aggregate) bịt pad [SH-1]; H3: thêm thời gian/giảm tải không phải đòn bẩy (E2, E3) | E1–E6, mức bằng chứng ghi rõ |
| **Test Method** | Phase A: R1 + mở rộng dữ liệu Ref. Phase B: R6 slurry swap @#20 + R2 lab. Phase C: lab screening additive **hoặc** B-DOE2 program (tùy kết quả R6). Phase D: machine test có Ref song song | Sơ đồ gate; template đã chuẩn bị |
| **Evaluation Criteria** | Mixed model (1\|MC), phân tầng tier pad; Y1 superiority, Y3/Y4 non-inferiority; margin do Manager chốt; lab acceptance (LPC, filterability 0.04 µm, pH, EHS) | Bảng Go/No-Go |
| **Expected Outcome** | Kết quả *mong đợi* (chưa phải kết luận): xác định nguồn ski-jump; nếu SH-2 đúng → giải pháp slurry-side; nếu sai → program/pad | Cây quyết định |
| **Next Action** | Danh sách §6 A/B; yêu cầu nguồn lực: MC cho R1/R6, thiết bị lab, TDS, dữ liệu | Bảng owner/ngày (PE điền) |

---

# 6. YÊU CẦU CUỐI CÙNG

### A. TOP 5 IMMEDIATE ACTIONS – TOPIC A (Additive)
| # | Action | Lý do | Output |
|---|---|---|---|
| 1 | Lấy **TDS/SDS PC2508C-X3** (và PC2506C) | Quyết định Rank 1/3 và độ đặc hiệu tín hiệu S trong R1 | Thành phần, Mw, active % |
| 2 | Chỉ định MC và chạy **R1** (lấy mẫu slurry #0–30, control C0–C5) | Không tốn giờ máy; trả lời SH-1 | Verdict BaSO4/aggregation/debris |
| 3 | Lên lịch **R6** slurry swap @#20 cùng S01 | Gate cho mọi screening additive | Có/không đảo ngược |
| 4 | Thu **P.rate ≥ 2 MC** + ExDO theo bin của 2PL-254 | E4 chỉ có 1 MC | PR_rel có CI |
| 5 | Xác nhận **năng lực lab** (ICP, IC, DLS, LPC, SEM-EDX, XRD) + spec ultrasonic D13 + T_ref | Điều kiện để chạy R1/R2 | Kế hoạch lab khả thi |

### B. TOP 5 IMMEDIATE ACTIONS – TOPIC B (FP Program)
| # | Action | Lý do | Output |
|---|---|---|---|
| 1 | Mở rộng dữ liệu Ref: ExDO theo **mọi** slurry # (≥ 4 MC, ≥ 3 tháng) | Xác nhận E1 trước khi đổi gì | Độ dốc + CI theo tier |
| 2 | R6 (chung) – không chạy song song Phase 3 trên cùng MC | Phân nhánh slurry vs pad/program | Nhánh tối ưu |
| 3 | Đối chiếu báo cáo 4M (−1.9 nm) với W50 (+0.43 nm) | Mâu thuẫn ảnh hưởng hướng giảm tải | Giải thích khác biệt |
| 4 | Safe check S1–S8 với maintenance/maker | Điều kiện cho B-DOE2 (A1 chưa chạy trên HPG1) | Phê duyệt/từ chối A1 |
| 5 | GR&R Microxam + kiểm tra SR slurry 1 (có thể thấp 4–15%) | Biết sai số đo; rủi ro LSL ở slurry 1 | σ_meas; quyết định giữ/chỉnh t50 slurry 1 |

### C. DANH SÁCH DỮ LIỆU CẦN BẠN CUNG CẤP
| P | Dữ liệu | Dùng cho |
|---|---|---|
| P1 | TDS/SDS PC2508C-X3, PC2506C | A1, R1, Rank 3 |
| P1 | P.rate (Sum_HPG1) của ≥ 2 MC khác 2PL-254 | E4, B3 |
| P1 | ExDO theo mọi slurry # trong giai đoạn Ref hiện hành (≥ 4 MC, ≥ 3 tháng), kèm pad life, MC, item | E1, B1 |
| P1 | MC chỉ định cho R1/R6 và lịch Phase 3 của S01 | R1, R6 |
| P1 | Danh sách thiết bị lab và SOP lượng mẫu | R1, R2 |
| P2 | `Data 1 line ExDO giam weight.xlsx` (dữ liệu 4M) | B5 |
| P2 | `11. Dub off, ex dub off.xlsx`; program log theo batch (nếu có) | Quality evaluation |
| P2 | Spec ultrasonic D13 (10 mục); item thực tế của D13, D18; T_ref (17 hay 23.5 °C) | R2 |
| P2 | D15–D17 dạng .pptx; D19 gửi lại; kết quả D20 Test 1/2 | R3, Rank 3 |
| P2 | Thành phần glass HPG1 + một item không chứa Ba | Control C3 |
| P2 | GR&R Microxam #208/#209/#301/#303 | MSA |
| P2 | "Circulator stop 10 s" có phải D18 đã áp dụng không; tank 17 °C "VB" có áp dụng V1 không | Baseline |
| P2 | Mapping mã SHIPPING thuộc HPG1 (GO597B-* / DG97O5*) | Lọc dữ liệu |
| P3 | `Data Simulation Test.xlsx`, `Data nhiệt độ.csv` | R_fixed, covariate nhiệt độ |
| P3 | Margin non-inferiority, giới hạn nước thải (P, COD, nitrat) | Go/No-Go, EHS |

### D. TRÌNH TỰ TRIỂN KHAI ĐỀ XUẤT
```
Phase A (không tốn giờ máy, song song)
  A1 TDS ─┐
  A2 P.rate ≥2 MC ─┤
  B1 ExDO Ref mở rộng ─┼─► xác nhận E1/E4
  B5 đối chiếu 4M ─┤
  B7 GR&R ─┘
  A3 R1 lấy mẫu (MC chỉ định, Ref)
        │
Phase B (gate chung)
  R6 slurry swap @#20 (+R1 trong cùng run)   │   R2 ultrasonic lab
        │                                     │   B4 safe check S1–S8
        ├── R6 DƯƠNG (slurry đảo ngược) ──► Phase C-A: lab screening additive (A6, A7)
        │                                     → A8 machine test (program khóa, t50 bù B3)
        └── R6 ÂM ───────────────────────► Phase C-B: B-DOE2 (yếu tố A, #20–30, pad < 50 h)
Phase D: xác nhận ≥ 4 MC, ≥ 1 vòng pad life → báo cáo Manager → roll-out
```

### E. RỦI RO KỸ THUẬT CẦN KIỂM SOÁT
| Rủi ro | Topic | Kiểm soát |
|---|---|---|
| Kết luận từ ít MC / trước–sau theo thời gian | A, B | ≥ 2–4 MC; Ref song song cùng kỳ; mixed model (1\|MC) |
| FPSR phân giải 0.1 µm làm mờ hiệu ứng | B | Dùng thickness chính xác hơn nếu có; báo cáo attenuation |
| Confounding speed ↔ pad life (Ref gán speed theo pad) | B | Phân tầng tier; không kết luận nhân quả về speed |
| Additive tương tác PC2508C-X3; bridging; nghẹt filter 0.1/0.04 µm | A | REF luôn có PC2508C-X3; LPC + filterability; dose theo D_sat |
| Additive giảm RR → FPSR ra khỏi cửa sổ | A, B | Bảng t50 bù theo tier × bin trước machine test |
| SH-2 sai (pad tích lũy không đảo ngược) | A | R6 trước screening |
| A1 chưa chạy trên HPG1 (tải, speed, disk stick, vỡ disk) | B | Safe check S1–S8; pilot 1–2 MC có giám sát |
| R6 và Phase 3 chạy trùng MC | A, B | Lịch tách MC/thời gian |
| Mẫu R1 làm giảm thể tích 9 L | A | Chỉ MC chỉ định, đánh dấu batch |
| EHS: nitrat, phosphate, COD, fluorosilicic acid (cấm) | A | EHS review trước lab với hóa chất mới |
| IP/FTO (US 9,053,736; US 8,349,042) | A | Kiểm tra pháp lý trước khi áp dụng |
| Dữ liệu nội bộ trên repo public | Quản lý | Chỉ commit số liệu tổng hợp; không raw/worker ID/slip |

---

# 7. Truy vết nguồn
| Mục | File / commit |
|---|---|
| Ref HPG1 hiện hành, định nghĩa "Time mài gốc" = code 50 | `docs/kb/HPG1_Ref_Condition.md` §5–§6 (da1139f, b65330e) |
| PR_rel thực đo, logic t50 | `docs/KB_Research_Knowledge_Base.md` §8; S01 Round 2 §6 (62fb71b) |
| W50 (E1–E3, E7) | `docs/S01_P1_Results_W50.md` §0 (9f3376d) |
| Mục tiêu Y1–Y5, SH-1..4, R1/R2/R6, shortlist | `docs/S1_Final_HPG1_Additive_Report.md` (2e46602) |
| Literature L1–L20 | `docs/S1_Additive_SiO2_FP_Slurry.md` Part 2, Part 15 |
| Cơ chế Topic B, R9–R15 | `docs/B_FP_Program_Edge_Quality.md` B1; `docs/00_Executive_Summary_and_Actions.md` |
| Safe check S1–S8, P2-1 | `docs/S01_Round2_HPG1.md` §3 |
