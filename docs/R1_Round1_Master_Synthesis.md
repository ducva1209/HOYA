# Round 1 – Tổng hợp của Master (FP Program × Additive Slurry FP)

> Ngày: 2026-12-17. **Item mục tiêu: HPG1** (người dùng chốt). Ref = D20 (`docs/kb/HPG1_Ref_Condition.md`): RS-F V1 Hamai, 650 kg main / 170 kg sub, Revo/Rota 2/−3, speed pad < 40 h 15/11 và > 40 h 15/8, slurry SIH-18PH 19% + PC2508C-X3, pH 2.
>
> Nguồn:
> - `docs/S01_Round1_FP_Program.md` (claude/session2-fp-program, fa8078d)
> - `docs/S02_Round1_Additive.md` (claude/session1-additive, 3444d2c)
> - `docs/kb/*`
>
> Nhãn: **[Fact]** = số liệu có trong tài liệu HOYA (chép nguyên); **[Hypothesis]**; **[New idea]**; **[External]** = tài liệu ngoài. Không có số liệu mới. Không có thông số test mới. Mọi ưu tiên dưới đây là **đề xuất của Master**, chưa phải quyết định.

---

## 1. Executive Summary
1. **Phần lớn bằng chứng không phải trên HPG1 FP.**
   - 7/13 tài liệu program là PP (D01–D07).
   - Phần lớn dữ liệu FP là H10-GD7S (D08–D12, deck v20).
   - Dữ liệu FP **trên HPG1** chỉ có ở D20 (điều kiện, không có kết quả) và các báo cáo W37 trước đó (`02`).
   - ⇒ Round 2 phải ưu tiên **dữ liệu HPG1**.
2. **Program Cond 4 trong deck v20 là của GD7S HLAO** và chưa từng chạy trên HPG1. Áp lên HPG1 sẽ là thay đổi lớn: main 650 → 450 kg, bỏ bước 170 kg, speed 15/9. [Fact: không có tài liệu nào]
3. **Mọi đòn bẩy program cải thiện edge trong dữ liệu HOYA đều đi kèm giảm Prate hoặc tăng P-time.** [Fact, mức tin cậy chủ yếu L/M] Hai đòn bẩy tăng Prate mà DO/ExDO Δ đều nằm **ngoài program**: circulation (D18) và cooling (D07a, PP). [Fact]
4. **Thay đổi trạng thái hạt slurry làm Prate tăng ~5–11% và AOI/OSA tốt hơn.**
   - Bằng chứng: ultrasonic (D13), circulation 0.1 µm (D18), refresh @#15 (`02`).
   - Tin cậy thấp: 1–2 MC; D13 bị trộn lẫn với nhiệt độ và bay hơi.
   - Cơ chế (silica aggregation hay BaSO4) **chưa phân biệt được**.
5. **Điểm nối giữa hai chủ đề:** nếu slurry treatment tăng PR, phải bù bằng **P-time code 50 theo bin slurry life** để giữ FPSR. Đây vừa là cơ hội capacity, vừa là rủi ro ExDO nếu không bù.

## 2. Key Technical Findings (chỉ Fact có nguồn)
| # | Finding | Nguồn | Item / process | Tin cậy |
|---|---|---|---|---|
| F1 | Có sub step tốt hơn không có sub step cho ski-jump/variation (4/4 nguồn cùng chiều). Thời lượng tối ưu chưa xác định | D01, D05, D06, DK6 | **PP**; HPG1 (D01, D05), GD7S (D06) | L |
| F2 | Revo/Rota 4/4 cho kết quả không lặp lại (O rồi Δ); hiệu ứng chưa xác định | D03, D04 | PP HPG1 | L |
| F3 | Upper speed 15/11 → 15/8 làm Prate −8~9%, SectorMax OD −27%, OD rough NG 5.4 → 0%, DO/ExDO Δ. Đây là cơ sở của D20 split theo pad life | D08, D09 | FP H10 V1 | M |
| F4 | 2-step speed: capacity +1.9 B; SectorMax OD +11% vs Ref (nhiều khả năng Ref = 15/8 khi pad > 40 h – Hypothesis của S01) | D10 | FP H10 | M |
| F5 | Bỏ bước giảm tốc đột ngột (170 kg 4/8 → 8/10) làm OSA pad > 40 h giảm 55–80%, disk dính joban 24 → 14%, DO/ExDO Δ. Một số sub-type tăng | D11 | FP GD7S FPVB, 3 line, n lớn | H (n) / M (thiết kế) |
| F6 | D12 có kết quả trùng hệt D11 → không phải bằng chứng độc lập. Bước 100 kg = 8/10 của D20 trùng bảng "Current" của D12 | D11, D12, D20 | — | — |
| F7 | Weight 650 → 600 kg (HPG1 FP, 10 MC): ExDO Cpk 0.52 → 0.63; SR −6.6~7.6% | `02` §3.6 | **FP HPG1** | M |
| F8 | Circulation 0.1 µm: Prate +8.6% (1 MC) → +5.1% (2 MC); AOI/OSA O; DO/ExDO Δ | D18 | FP | L/M |
| F9 | Ultrasonic mức 6: Prate +8.75%, AOI map risky O; mức 9: slurry dry, AOI X; nhiệt độ 25 → 31 °C | D13 | FP | L |
| F10 | Ref HPG1 đã có outlet filter 0.1 µm và "circulator stop 10 s"; đã có PC2508C-X3; pH 2; refill H2SO4 5 mL/batch | D20 | FP HPG1 | (tài liệu điều kiện) |
| F11 | Patent US 8,349,042 B2: claim chỉ bảo hộ polyamine + acid ở pH ≥ 8; NaNO3/Na2SO4 chỉ có trong ví dụ (pH 9–10, glass không có Ba, n = 1). Đã xác minh bản gốc | D14 | [External] | — |

## 3. Unexplained issues / Research gaps
- **G1 – Thiếu dữ liệu kết quả FP HPG1:**
  - Bảng Test 1/2 trong D20 không có kết quả.
  - Chưa có raw data W49 Minitab, W19/W20, D18 SR tuyệt đối.
- **G2 – Nguồn gốc số liệu DK6** (ExDO NG 43.82 → 10.49%): không có trong D06. Đây là FP hay PP?
- **G3 – Hướng slurry life ngược nhau:** PP ski-jump ở đầu slurry life (D06); FP HPG1 ski-jump ở cuối (`02`, sau slurry #20). Cơ chế PP không giải thích được FP. [Hypothesis]
- **G4 – Quy tắc "Lower − Upper = 2 × Revo":**
  - Chính Ref D20 khi pad > 40 h (15/8, Revo 2) không thỏa.
  - Ý nghĩa kinematics (cân bằng vận tốc tương đối trên/dưới) chưa xác nhận. [Hypothesis]
- **G5 – Cơ chế suy giảm slurry theo life chưa phân biệt:** silica aggregation hay ion leach → BaSO4 → pad clogging. [Hypothesis]
- **G6 – Thiếu dữ liệu nhiệt độ ↔ edge:** chưa có dữ liệu HOYA trực tiếp. File `Data nhiệt độ.csv` chưa đọc.
- **G7 – Tài liệu chưa đọc được:** D15–D17 (.ppt), D19 (không có text), PDF gốc patent.
- **G8 – D18 có đã là Ref chưa?** Ref D20 đã có outlet filter 0.1 µm và "circulator stop 10 s". Nếu D18 đã được áp dụng thì hiệu ứng của nó đã nằm trong baseline.

## 4. Research Ideas & Opportunities (tập trung HPG1)
Chi tiết đầy đủ (Background / Mechanism / Hypothesis / Design / IV-DV / Expected / Benefit / Risk) nằm trong báo cáo của từng session. Cột "Áp dụng cho HPG1" là đánh giá của Master.

| Mã | Idea | Nhãn | Tốn giờ máy? | Áp dụng cho HPG1 | Ưu tiên Master đề xuất |
|---|---|---|---|---|---|
| S01-P1-1 | Mediation: hiệu ứng condition lên ExDO đi qua SR hay có hiệu ứng "shape" riêng | Data-backed | Không | Dữ liệu Cond 4 là GD7S → **làm lại trên dữ liệu HPG1** (`02` §3.4/3.6) | **P1** |
| S01-P1-2 | SectorMax OD / OD rough của Cond 4 theo pad life | Data-backed | Không | Cond 4 chưa chạy HPG1 → chỉ là tham khảo rủi ro | P2 (hạ) |
| S01-P1-3 | Quy tắc L−U=2·Revo: Δ side A/B, pad < 40 h vs > 40 h | Hypothesis | Không | **Trực tiếp HPG1** (thí nghiệm tự nhiên trong Ref D20; bị trộn lẫn với pad life) | **P1** |
| S01-P2-1 | Tách A (sub step) × B (end step) 2×2 bằng khối step đã chạy | Data-backed (thiết kế) | Có | Với HPG1: A0/B0 lấy từ D20; A1/B1 chưa chạy trên HPG1 → cần safe check | P2 (sau P1, safe limits) |
| S01-P2-2 | End step upper speed đơn điệu (offline: Z-channel/OSA theo side) | New idea | Bước 1 không | Tham khảo D11 (GD7S); cần dữ liệu HPG1 | Bước 1 P2 |
| S01-P2-3 / P3-x | 2-step + Cond 4; sub step theo slurry life; Revo/Rota FP; multi-step | Hypothesis / New idea | Có | Chưa có cơ sở HPG1 | P3 |
| S02-R1 | Phân biệt aggregation vs BaSO4: SEM/EDX filter cake + ICP/PSD/silica hòa tan theo slurry life | Data-backed | Không (chỉ lấy mẫu) | **HPG1 trực tiếp** (glass chứa Ba, pH 2) | **P1** |
| S02-R2 | Ultrasonic mức 6 có kiểm soát nhiệt độ và solid % (lab trước) | Data-backed | Lab trước | Áp dụng; cần spec thiết bị | **P1 (lab)** |
| S02-R3 | SO4 → NO3 (cả muối lẫn acid chỉnh pH) | Hypothesis | Lab | Gate: R1 cho thấy Ba/S + đọc D15–D17 | P2 |
| S02-R4 | Si(OH)4 theo pH item | Hypothesis | Không | HPG1 chạy pH 2 → ý nghĩa thấp cho HPG1 | P3 cho HPG1 |
| S02-R5 | Circulation × additive | New idea | Có | Sau R1–R2 | P3 |

## 5. Proposed Experimental Plan (khung, không có thông số mới)
| Giai đoạn | Nội dung | Gate để đi tiếp |
|---|---|---|
| **Phase A – Offline / lấy mẫu (không tốn giờ máy)** | S01-P1-1 trên dữ liệu HPG1; S01-P1-3 (side A/B theo pad life, Ref D20); S02-R1 (lấy mẫu HPG1 theo slurry life #1/5/10/15/20/25/30, filter cake); S02-R4 gộp vào R1 | Raw data HPG1 sẵn có; quy ước side A/B; lab có ICP/SEM-EDX/PSD |
| **Phase B – Lab** | S02-R2 (ultrasonic có kiểm soát nhiệt độ); S02-R3 lab nếu R1 cho thấy Ba/S | Kết quả Phase A; spec ultrasonic; EHS cho NaNO3/HNO3 |
| **Phase C – Máy (HPG1)** | Chỉ khi Phase A/B có tín hiệu: S01-P2-1 (2×2) hoặc slurry treatment, có **bù P-time code 50 theo bin slurry life** | Safe limits thiết bị; cỡ mẫu tính từ σ Phase A; block theo MC và pad life (< 40 / > 40 h) |

Mô hình phân tích chung (thỏa thuận liên session):

`Y ~ Treatment + aging (slurry #, removal tích lũy) + pad_stratum + Treatment×aging + (1|MC)`

Ghi nhiệt độ slurry và plate làm covariate trong mọi test.

## 6. Cross-topic Opportunities
1. **PR ↑ (slurry) ↔ FPSR (program):**
   - S02 cung cấp PR theo slurry life.
   - S01 tính lại P-time code 50 để giữ SR trong cửa sổ 0.70–0.85 µm ở **mọi** bin.
   - Đây là cách biến PR ↑ thành capacity mà không làm xấu ExDO. [Hypothesis]
2. **Slurry life là covariate chung:** FP HPG1 ski-jump ở cuối slurry life; cơ chế suy giảm slurry (R1) có thể giải thích một phần ExDO theo slurry life. [Hypothesis]
3. **Taxonomy defect thống nhất** (KB §7):
   - OSA rubbing → program;
   - AOI map risky / OSA scratch theo slurry life → slurry;
   - OD rough → program và pad.
4. **Nhiệt độ:** ultrasonic làm tăng nhiệt độ slurry; nhiệt độ plate ảnh hưởng profile pad. Cần dữ liệu chung.

## 7. Next Actions
**Session 01 – FP Program (Round 2):**
1. Chuyển trọng tâm sang HPG1. Lập danh sách dữ liệu HPG1 cần cho P1-1 và P1-3 (trường, đơn vị, độ phân giải batch/disk/side). Rà dữ liệu HPG1 đã có trong repo (`01`, `02`).
2. Viết protocol phân tích offline P1-3 trên Ref D20 (pad < 40 vs > 40 h), xử lý việc speed bị trộn lẫn với pad life.
3. Phác thảo P2-1 riêng cho HPG1 (A0/B0 = D20), kèm danh sách safe check cần maintenance xác nhận. Không đưa mức mới.

**Session 02 – Additive (Round 2):**
1. Viết protocol lấy mẫu R1 cho HPG1 (baseline D20: pH 2, PC2508C-X3, filter 0.1 µm hiện có): điểm lấy mẫu, phép đo, lượng mẫu, cách bảo quản, tiêu chí phân biệt aggregation và BaSO4.
2. Viết protocol lab R2 (control gia nhiệt, cách bù nước), liệt kê thông tin thiết bị cần.
3. Chuẩn bị bảng PR theo slurry life (từ dữ liệu sẵn có) làm đầu vào cho S01.

**Master:**
- Duy trì Knowledge Base.
- Chuyển các câu hỏi cho người dùng (mục 8).

## 8. Cần người dùng
1. Convert **D15–D17** (.ppt) sang .pptx; gửi lại **D19** dạng có text/ảnh; ~~PDF patent~~ (đã xác minh).
2. Raw data **HPG1**:
   - ExDO/DO theo batch/disk/side, kèm pad life, slurry #, MC, SR;
   - kết quả Test 1/2 trong D20;
   - file `Data nhiệt độ.csv`.
3. PC2508C-X3 và PC2506C: có phải 2 chất khác nhau? (kèm TDS nếu có)
4. D18 circulation đã nằm trong Ref D20 chưa ("circulator stop 10 s")? Tank 17 °C "VB" có áp dụng cho V1 không?
5. Spec thiết bị ultrasonic D13 (W, kHz, thể tích).
6. Nguồn gốc số liệu DK6 (43.82 → 10.49%): test FP hay PP?
7. Ranh giới đúng 40 h thuộc nhóm nào?
