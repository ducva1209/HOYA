# Session 1 — Báo cáo tổng hợp: Additive / slurry cho FP SiO2, item HPG1

> HOGV – PE Polishing · RS-F (FP) · Phiên bản cuối Session 1 · 2026-12-17
> Gộp và thay thế phần kết luận của `S1_Additive_SiO2_FP_Slurry.md` (nền khoa học), `S02_Round1_Additive.md` và `S02_Round2_HPG1.md` (chi tiết, giữ để truy vết).
> Template dữ liệu đi kèm: [`templates/S1_HPG1_Data_Templates.xlsx`](../templates/S1_HPG1_Data_Templates.xlsx).
>
> **Phạm vi:** chỉ hệ SiO2 (không dùng kết quả CeO2). Item **HPG1**. Polishing program **khóa** ở Ref hiện hành trong mọi test của Session 1.
> Không tạo số liệu; không đặt nồng độ, năng lượng hay thông số máy mới.
> Nhãn: **[CF]** CONFIRMED FINDING · **[SH]** SCIENTIFICALLY SUPPORTED HYPOTHESIS · **[EV]** EXPERIMENTAL VALIDATION REQUIRED.

---

## 1. Executive summary
1. **Vấn đề thật của slurry HPG1 là suy giảm theo slurry life, không phải "dispersion" chung chung.**
   - PR đo trên 1 MC giảm **~26–29%** từ slurry 2–6 đến 25–30, ở cả 3 tier pad life **[CF – 1 MC]**.
   - Bảng code 50 bù gần đủ phần giảm này bằng cách kéo dài thời gian ~33% (6 → 8 min).
   - Dù vậy, ExDO vẫn giảm (ski-jump) sau slurry #20. Thêm 1.5 min code 50 làm FPSR tăng nhưng ExDO **vẫn giảm** (S01 W50, 4 MC) **[SH theo S01]**.
   - ⇒ Ski-jump cuối life có thành phần **shape** không đi qua FPSR.
2. **Mục tiêu additive cho HPG1** (§4):
   - (Y1) ExDO / NG LSL ở slurry #20–30;
   - (Y2) phục hồi PR cuối life để giảm thời gian code 50 (capacity);
   - các chỉ tiêu chất lượng khác không được xấu đi.
3. **Cơ chế chưa phân biệt được:** silica aggregation hay ion Ba/Ca/Mg → BaSO4 → pad clogging.
   - Patent D14 (Asahi Glass, đã xác minh bản gốc) mô tả đúng nguy cơ "slurry silica acid + glass chứa kiềm thổ → elution → coagulation/gel" **[SH (A, patent, không có data)]**.
   - Refresh slurry @#15 và simulation W37 cho thấy **slurry là yếu tố chính** **[CF – báo cáo HOYA, n nhỏ]**.
4. **Thứ tự làm việc (gate):**
   - **R1** (lấy mẫu, không tốn giờ máy) và **R6** (slurry swap @#20) trước;
   - sau đó **R2** (ultrasonic lab);
   - **chỉ khi** R1/R6 cho thấy thành phần slurry-side đảo ngược được, mới screening additive. Additive mới được test **trong nền PC2508C-X3**.
5. **Shortlist additive cho HPG1** (§7):
   - Rank 1: sulfonated anionic polymer;
   - Rank 2: citric (tối ưu);
   - Rank 3: PC2508C-X3 (đang dùng; cần TDS);
   - Rank 4: SHMP;
   - Rank 5: nonionic polymer.
   - Hướng SO4 → NO3 là phép thử giả thuyết BaSO4 (P2, có gate).
   - Không có nồng độ nào được đề xuất.

---

## 2. Baseline HPG1 (Ref) [CF]
| Hạng mục | Giá trị | Nguồn |
|---|---|---|
| Máy / site | Hamai, RS-F V1 | D20 |
| Slurry | SIH-18PH (40%) pha 19.00%; citric 0.65% + Na3PO4 0.65%; Na2SO4 10% dùng 0.50% | D20 |
| Additive đang dùng | **PC2508C-X3**, 15 mL/tank 9 kg | D20; người dùng xác nhận |
| pH | Chỉnh về **pH 2** bằng H2SO4 5%; refill **5 mL/batch** | D20 |
| Slurry life / flow | 30 batch (9 L); 1.6 ± 0.3 L/min | D20 |
| Filter | Máy: inlet 1 µm (1000 B), **outlet 0.1 µm (4000 B)**; additive 0.04 µm; mother tank 1.0/0.2 → 0.1 → 0.2 + 0.1 µm | D20 |
| Program | 650 kg main / 170 kg; Revo/Rota 2/−3; speed P1/P2 15/11, P3 15/8; step 08 8/10 | D20; người dùng |
| **Code 50 (min)** ≤ 20 h / 20–40 h / > 40 h | slurry 1: 4.5 / 4.5 / 4.5 · 2–6: 6 / 5.5 / 6.5 · 7–11: 6.5 / 6 / 7 · 12–19: 7 / 6.5 / 7.5 · 20–24: 7.5 / 7 / 8 · 25–30: 8 / 7.5 / 8.5 | Ref hiện hành (người dùng) |
| ExDO spec | LL −15 / UL 40 nm (Microxam) | `02` §2.2 |

Ghi chú: "Time mài gốc" = **chỉ thời gian code 50**. Các mốc 3.5 / 4.5 / 5.5 min của Phase 1 (`02` §3.4) cũng là thời gian code 50 (người dùng xác nhận).

---

## 3. Phát hiện chính
### 3.1 Dữ liệu HOYA
| # | Phát hiện | Nguồn | Mức |
|---|---|---|---|
| F1 | PR chuẩn hóa về bin 2–6, ở slurry 7–11 / 12–19 / 20–24 / 25–30: ≤ 20 h 0.88 / 0.83 / 0.78 / 0.74; 20–40 h 0.90 / 0.82 / 0.80 / 0.71; > 40 h 0.93 / 0.87 / 0.83 / 0.74 | Sum_HPG1_V7 (P.rate, 1 MC 2PL-254, 07–11/2026; raw không có trong repo) | [CF – 1 MC; SR độ phân giải 0.1 µm] |
| F2 | Bảng code 50 bù gần đủ phần PR giảm: thực tế / cần = 0.95–1.02 ở slurry 7–30 | Phép chia F1 và bảng code 50 (template sheet `Ref_PR_bins`) | [SH] |
| F3 | Thêm 1.5 min code 50 ở slurry #20–30: FPSR 0.861 → 1.005 µm nhưng ExDO 14.18 → 10.43 nm, NG LSL 1.34 → 3.66% | S01 W50 Phase 3 (4 MC, pad < 50 h) | [SH – theo S01] |
| F4 | 650 → 600 kg (12 MC): FPSR −0.034 µm; ExDO không đổi có ý nghĩa; ExDO gần như không phụ thuộc FPSR ở mức disk | S01 W50 | [SH – theo S01] |
| F5 | Simulation: slurry mới (không dressing) so với slurry cũ (có clean/dressing) → "slurry là factor chính, pad thứ yếu" | W37 (`02` §3.3) | [CF – báo cáo HOYA, n nhỏ] |
| F6 | Refresh slurry @#15: SR +3.9 / 5.5%, PR +4.1%, ExDO variation tốt hơn, "solved ExDO drop at end-of-life" | W37 (`02` §3.8), 1 MC | [CF – n nhỏ] |
| F7 | Circulation qua 0.1 µm: Prate +8.6% (1 MC) → +5.1% (2 MC); AOI, OSA, NW tốt hơn; DO/ExDO Δ | D18; item chưa xác nhận | [CF – n nhỏ] |
| F8 | Ultrasonic mức 6: Prate +8.75%, AOI tốt hơn. Mức 9: AOI xấu hơn, "slurry dry". Nhiệt độ slurry 25 → 31 °C; đơn vị mV/V không nhất quán | D13, 1 MC; item chưa xác nhận | [CF] về số; dispersion: [EV] (bị trộn lẫn với nhiệt và bốc hơi) |
| F9 | HPG1 chứa Ba, Ca, Mg; slurry có SO4 từ Na2SO4 và H2SO4 refill liên tục | W37; D20 | [CF] |

### 3.2 Tài liệu ngoài
| # | Phát hiện | Nguồn | Mức |
|---|---|---|---|
| L-a | US 8,349,042 B2 (Asahi Glass, 2013): slurry silica phía acid + glass chứa oxide kiềm/kiềm thổ ≥ 1 mol% → elution → pH lệch → coagulation/gel. Giải pháp của patent: pH ≥ 8. **Claim được cấp chỉ bảo hộ polyamine + acid**; NaNO3/Na2SO4 chỉ có trong mô tả và ví dụ (pH 9–10, glass không có Ba, n = 1) | Bản gốc Google Patents (Round 1 §3) | Hiện tượng: [SH (A)]; số rate: không chuyển được sang pH 2 [CF] |
| L-b | Polymer sulfonic acid + colloidal silica + aluminosilicate glass ở pH acid (giảm waviness) | US 9,053,736 B2 (S1 L1) | [SH (A, patent)] |
| L-c | Polyvinyl sulfonate ức chế BaSO4 ở pH < 4 | US 4,710,303 (S1 L17) | [SH (D)] |
| L-d | Cation đa hóa trị (Ba²⁺, Ca²⁺, Mg²⁺) mất ổn định silica mạnh hơn Na⁺ | Metin et al. 2011 (S1 L7) | [SH (B)] |
| L-e | Silica bền ở pH thấp nhờ cơ chế non-DLVO; polycarboxylate gần như không ion hóa ở pH < 4.5 → nguy cơ bridging | Depasse & Watillon 1970; L10–L13 (S1) | [SH (B)] |

---

## 4. Mục tiêu additive / slurry treatment cho HPG1
| # | Biến đầu ra | Vai trò | Ghi chú |
|---|---|---|---|
| **Y1** | ExDO ở slurry #20–30 (mean, Std, **NG LSL**), phân tầng 3 tier pad life | **Chính** (superiority) | Đầu ra program không sửa được (F3) |
| **Y2** | PR tuyệt đối theo bin; **tổng thời gian code 50 trên một slurry life** | Chính thứ hai (capacity) | Tổng code 50/life theo Ref: 208.5 / 194 / 223 min (3 tier) |
| Y3 | AOI map risky, OSA, NW/MW, Ra/Rq, HMS/SectorMax OD | Non-inferiority | |
| Y4 | ExDO ở slurry #1–19 | Non-inferiority | Không phá Phase 1 |
| Y5 | LPC, pH drift, filterability 0.1 / 0.04 µm, EHS/nước thải | Điều kiện kèm | |

**Mức trần lợi ích capacity (ước lượng, [SH]):**
- Nếu PR được giữ ở mức bin 2–6 suốt life, mọi bin sau slurry 1 dùng thời gian code 50 của bin 2–6. Tổng code 50/life khi đó là 178.5 / 164 / 193 min.
- Như vậy tiết kiệm tối đa **~30 min code 50 mỗi slurry life** (~13–15%) ở cả 3 tier.
- Đây là cận trên lý thuyết, dựa trên F1 (1 MC), và giả định SR/ExDO giữ nguyên.

Margin Go/No-Go do PE manager chốt trước khi test (S1 §10.5).

---

## 5. Cơ chế khả dĩ (giả thuyết, có nguồn)
| ID | Giả thuyết | Nguồn | Mức | Kiểm chứng bằng |
|---|---|---|---|---|
| SH-1 | Pha rắn tích lũy (BaSO4 và/hoặc silica aggregate 0.1–1 µm) bịt pore pad → bề mặt/độ nén pad đổi theo life → phân bố áp lực gần mép đổi (phần pad → edge thuộc S01) | W37; L-a; F7; L-d | [SH] | R1 (cặn, dịch lọc, pad C5) |
| SH-2 | Nguyên nhân nằm trong slurry và **đảo ngược được** bằng slurry mới | F5, F6 | Hiện tượng [CF – n nhỏ]; cơ chế [SH] | **R6** |
| SH-3 | Hóa học dung dịch (pH, ionic strength) đổi theo life, removal không đồng đều theo bán kính | Suy luận; refill cố định 5 mL/batch | [SH yếu] | R1 (pH, conductivity) |
| SH-4 | Màng slurry / ma sát thay đổi | D11 (GD7S); D13/D18 viscosity Δ | [SH yếu] | R1 (viscosity, LPC) |

**SH-2 là điều kiện cần** để additive có thể sửa Y1. Nếu R6 âm tính (slurry mới không hồi phục ExDO), hướng xử lý chuyển sang pad/dressing (Session 01).

---

## 6. Kế hoạch thực nghiệm
| Phase | Thí nghiệm | Giờ máy | Gate để đi tiếp | Template |
|---|---|---|---|---|
| A | **R1** – lấy mẫu slurry aging HPG1 | Không (chỉ lấy mẫu) | TDS PC2508C-X3; thiết bị lab; MC chỉ định | `R1_Sampling`, `R1_Decision` |
| A | Thu P.rate ≥ 2 MC khác + ExDO theo bin (cùng MC) | Không | Raw data | `Batch_PR`, `Ref_PR_bins` |
| B | **R6** – slurry swap @#20 | Có (phối hợp S01) | Lịch máy; không chạy song song Phase 3 S01 | `R6_Swap` |
| B | **R2** – ultrasonic lab | Lab | Spec thiết bị (§6.2); T_ref | `R2_Lab` |
| C | Lab screening additive (S1 Part 8) trong nền REF có PC2508C-X3, matrix M2 = slurry HPG1 #20–30 | Lab | R1 hoặc R6 dương tính; TDS ứng viên | (S1 §8.8) |
| C | R3 – SO4 → NO3 (lab) | Lab | R1 xác nhận Ba+S; đọc D15–D17; EHS | — |
| D | Machine test (paired MC / crossover, phân tầng pad life, S1 Part 10) | Có | Đạt lab acceptance (S1 §9.5 + filterability 0.04 µm) | `Batch_PR`, `R6_Swap` |

### 6.1 R1 – Slurry aging HPG1 (tóm tắt protocol; chi tiết Round 2 §1)
- **Điểm lấy mẫu:**
  - slurry #0 (tươi), #1, 5, 10, 15, 20, 25, 30;
  - lấy ngay sau batch, trước refill acid, vị trí cố định (ưu tiên trước filter outlet);
  - ≥ 2 MC × ≥ 2 slurry life mỗi tầng pad life (pilot).
- **Filter outlet 0.1 µm của máy không dùng được để tách theo life** (thay mỗi 4000 batch, hơn 100 life). Cặn trên đó chỉ là mẫu tích phân (C4, dùng cho XRD). Mẫu theo life phải lọc offline một thể tích cố định qua màng 0.1 µm.
- **Đối chứng:**
  - C0: slurry tươi đủ thành phần, gồm PC2508C-X3;
  - C1: dung dịch nền không có silica;
  - C2: màng trắng;
  - C3: item không chứa Ba (khi có thành phần glass);
  - C4: cặn filter máy;
  - C5: pad mới và pad hết life.
- **Aliquot:**
  - A nguyên mẫu: pH, conductivity, DLS + **LPC**, % solid; không đông lạnh;
  - B dịch tách rắn ngay: ICP Ba/Ca/Mg/Al/Na/K/Si, IC SO4, silica hòa tan;
  - C cặn rửa DI: SEM + EDX mapping.
- **Tiêu chí:**
  - **BaSO4** khi ≥ 3/4: Ba+S cùng vị trí sau rửa; hình thái tinh thể; Ba trong cặn tăng theo life; SI = log(IAP/Ksp) ≥ 0 (speciation từ ICP + IC). Hoặc XRD barite dương tính.
  - **Aggregation:** cặn Si/O dạng cầu dính kết, LPC tăng, không có Ba+S.
  - **Glass debris:** có Ba/Ca/Mg/Al nhưng không có S.
  - Sheet `R1_Decision` tự đưa ra verdict từ các cờ Y/N.
- **Bẫy cần tránh:** nếu PC2508C-X3 chứa sulfonate thì tín hiệu S không đặc hiệu ⇒ C0/C1 bắt buộc.
- Thể tích lấy mẫu làm giảm 9 L slurry tuần hoàn ⇒ chỉ làm trên MC chỉ định và đánh dấu batch.

### 6.2 R2 – Ultrasonic lab (chi tiết Round 2 §2)
- **Arm:**
  - A0 Ref;
  - A1 US mức 6 + làm mát giữ T_ref;
  - A2 US không làm mát;
  - A3 gia nhiệt không US theo đường T(t) của A2;
  - (A4 US không bù nước).
- Bù nước theo khối lượng, xác nhận bằng % solid. Matrix M2 (HPG1 #20–30) và M1.
- **Hiệu ứng:** dispersion = A1 − A0; nhiệt = A3 − A0. Đo thêm kim loại đầu dò (Fe/Ni/Cr/Ti).
- **Cần trước khi chạy:**
  - model thiết bị; ý nghĩa "3/6/9"; công suất W; tần số kHz;
  - kiểu bath/probe/inline; vị trí lắp; thể tích xử lý; chế độ bật;
  - vật liệu đầu dò; vị trí đo nhiệt độ;
  - n batch của D13; item thực tế của D13.
  - **T_ref không tự đặt.**

### 6.3 R6 – Slurry swap @#20 (chi tiết Round 2 §9.4)
- Cùng MC, cùng pad (pad < 50 h, khớp Phase 3 của S01). Khi đến slurry #20:
  - nhánh A: tiếp tục slurry cũ;
  - nhánh B: thay slurry mới theo công thức Ref.
- Code 50 theo bảng Ref. Crossover giữa MC. Đo Y1, Y2 và lấy mẫu R1.
- Chỉ dùng thao tác đã chạy (thay slurry mới, như refresh @#15). Không có thông số mới.
- Phân tích: `ExDO ~ Branch + slurry_life + pad_tier + (1|MC) + (1|Pad_ID)`, so NG LSL theo Branch.

### 6.4 Mô hình phân tích chung (thống nhất với Session 01)
`Y ~ Treatment + aging (slurry #, removal tích lũy) + pad_tier + Treatment×aging + (1|MC)`
- Ghi nhiệt độ slurry/plate làm covariate.
- Không dùng PR làm covariate cho chính PR.

---

## 7. Shortlist additive cho HPG1 (cập nhật)
| Rank | Ứng viên | Vai trò với Y1/Y2 | Bằng chứng | Gate |
|---|---|---|---|---|
| 1 | **Sulfonated anionic polymer** (NSF, PSS, AA/AMPS, PVS) | Duy nhất có cơ sở cho **cả** dispersion (−SO3⁻ ion hóa ở pH 2) **và** ức chế BaSO4 ở pH < 4 → phù hợp SH-1 cả hai nhánh | L-b, L-c [SH] | R1/R6 dương tính; mẫu supplier + TDS/Mw; FTO US 9,053,736; tương thích PC2508C-X3; filterability 0.04 µm |
| 2 | **Citric acid** (tối ưu dose quanh 0.65% hiện hành) | Buffer pH + chelant yếu (rất yếu ở pH 2) | L2 (HOYA patent) [SH] | Kết quả "đánh giá citric acid mới" |
| 3 | **PC2508C-X3** (đang dùng) / PC2506C (N105Z) | Chưa rõ | Đang dùng [CF]; cơ chế chưa biết | **TDS cả hai**; kết quả D20 Test 2 "GD7S + PC2508C-X3"; nếu là sulfonate thì nhập vào Rank 1 (tối ưu dose) |
| 4 | **SHMP** | Sequestrant Ca/Mg; thủy phân nhanh ở pH thấp | [SH] | R1 xác nhận ion; đo ortho-P |
| 5 | **Nonionic polymer Mw thấp** (PEG/PVP/HEC) | Defect/roughness; nguy cơ bridging ở pH thấp | L4, L10–L13, L20 [SH] | Chỉ khi Y3 được ưu tiên |
| — | SO4 → NO3 (R3) | Loại nguồn SO4 cho BaSO4. Tiêu chí "muối với ion eluted dễ tan" của patent L-a chỉ thỏa với nitrate khi glass có Ba | [SH] | R1 Ba+S; D15–D17; EHS (NaNO3 oxidizer, HNO3, nitrat trong nước thải). H2SO4 chỉnh pH và refill cũng phải thay |

- **Loại:** H2O2, ascorbic/erythorbic acid, KOH, IPA, CEOLUS RC-591, fluorosilicic acid (cấm khi chưa có EHS), EDTA (pH 2–3), hệ polyamine của patent L-a (cationic ở pH 2, và thuộc phạm vi claim).
- **Không đề xuất nồng độ.** Dose được xác định bằng adsorption titration (D_sat, mg/g SiO2), hoặc tỷ lệ mol với ion đo bằng ICP, hoặc 0.5×/1×/2× mức đang dùng (S1 §8.3).

---

## 8. Rủi ro
| Rủi ro | Kiểm soát |
|---|---|
| Kết luận dựa trên 1 MC (F1) hoặc 1–2 MC (F6–F8) | Thu ≥ 2 MC; mixed model; không roll-out từ pilot |
| Additive mới tương tác với PC2508C-X3 | REF luôn có PC2508C-X3; tương thích là biến cần test |
| RR giảm do polymer hấp phụ lên glass | Dose thấp nhất đạt yêu cầu; Y2 theo dõi |
| Bridging / nghẹt filter 0.1 và 0.04 µm | LPC theo dose; filterability |
| Slurry treatment tăng PR → FPSR ra khỏi cửa sổ 0.70–0.85 µm | Session 01 tính bù code 50 theo bin trước machine test |
| SH-2 sai (pad tích lũy không đảo ngược được) | R6 trước khi screening |
| IP/FTO | Kiểm tra US 9,053,736 (sulfonate) và phạm vi claim US 8,349,042 (polyamine) |
| EHS, nước thải (P, COD, nitrat) | EHS review trước lab với hóa chất mới |

---

## 9. Thông tin cần (ưu tiên)
| P | Thông tin | Dùng cho |
|---|---|---|
| P1 | TDS/SDS **PC2508C-X3** (có S/sulfonate không, Mw, active %) và PC2506C | R1 (đặc hiệu S), Rank 3 |
| P1 | Thiết bị lab: ICP, IC, DLS, LPC, SEM-EDX, XRD, ly tâm, ultrafiltration; SOP lượng mẫu | R1, R2 |
| P1 | MC chỉ định cho R1/R6, lịch phối hợp với Phase 3 của S01 | R1, R6 |
| P1 | P.rate ≥ 2 MC khác; ExDO theo bin slurry life của 2PL-254 | F1, Y1 |
| P2 | Spec ultrasonic D13 (10 mục §6.2); item thực tế của D13 và D18 | R2 |
| P2 | D15–D17 (.ppt → .pptx); kết quả D20 Test 2 | R3, Rank 3 |
| P2 | Thành phần glass HPG1 và một item không chứa Ba | C3, dự đoán ion |
| P2 | "Circulator stop 10 s" có phải là D18 đã áp dụng không; T_ref (tank 17 °C "VB" có áp dụng cho V1 không) | Baseline, R2 |
| P2 | Margin non-inferiority, giới hạn nước thải | Go/No-Go |

---

## 10. Bản đồ tài liệu
| File | Nội dung |
|---|---|
| `docs/S1_Final_HPG1_Additive_Report.md` | **Báo cáo này** (sản phẩm cuối Session 1) |
| `templates/S1_HPG1_Data_Templates.xlsx` | Template dữ liệu: README, Ref_PR_bins, R1_Sampling, R1_Decision, R2_Lab, R6_Swap, Batch_PR |
| `templates/make_S1_HPG1_templates.py` | Script tạo lại template |
| `docs/S1_Additive_SiO2_FP_Slurry.md` | Nền khoa học: cơ chế pH 2–4, ma trận đánh giá, lab screening (Part 8–9), machine test (Part 10), references đã xác minh (Part 15) |
| `docs/S02_Round1_Additive.md` | D13/D14/D18; patent đã xác minh; baseline D20; cross-topic X1–X4 |
| `docs/S02_Round2_HPG1.md` | Protocol R1/R2 chi tiết; PR theo slurry life; mục tiêu Y1–Y5; R6 |
| `docs/S1_Status.md` | Trạng thái ngắn |
