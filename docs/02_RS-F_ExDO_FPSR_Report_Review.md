# 02 — Review báo cáo nội bộ RS-F: FPSR, Dub off, Ex Dub off (ExDO)

> Nguồn: thư mục báo cáo Drive `1XsjE97YuEJde-MnYni7OwQnzvwAdMfss` do user cung cấp.
> Ký hiệu mức bằng chứng: **[D]** = dữ liệu/kết luận trong báo cáo nội bộ HOYA (đã có, nhưng cỡ mẫu và thiết kế test cần đánh giá lại); **[K]** = kiến thức đã thiết lập; **[L]** = bằng chứng tài liệu; **[H]** = giả thuyết; **[E]** = cần thực nghiệm.
> Tài liệu này **không** tạo số liệu mới; mọi số liệu đều trích từ file nguồn ghi bên cạnh.

---

## 1. File đã đọc

| # | File | Nội dung chính |
|---|---|---|
| S1 | W37 - Optimize RS-F condition improve Ex Dub off.pptx | Báo cáo tổng hợp: baseline ExDO, fishbone, simulation test, cửa sổ FPSR, slurry refresh, giảm weight 10MC, cooling flow |
| S2 | 4M - Optimize RS-F condition improve Ex Dub off by reduce weight polishing.pptx | 4M giảm weight slurry #1 (650 → 600 kg), bảng ExDO/ROR Ref vs Test, kế hoạch triển khai |
| S3 | 4M - Optimize RS-F condition to improve edge parameter by reduce weight polishing.pptx | Bản rút gọn của S2, bảng so sánh 3 hướng (weight / time / weight+time) |
| S4 | 260108_Ins_Ex Dub off improvement in polishing process at RS-F.xlsx | Instruction test: QC flow (máy đo, tần suất), data sheet ExDO thô (Microxam), spec |
| S5 | Cond ExDO improvement slurry 1.xlsx | Điều kiện test: Ref 4.5 min/650 kg; Test 1 3.5 min (MC 246, 247); Test 2 5 min/600 kg (MC 248) |
| S6 | 10. #12 HOMT-Presentation-Develop new conditions for WD customers… .pptx | XRC4 (edge parameter khách WD) cho HPG2-0.43t; pad SH0213 |

Các file **chưa đọc** (dữ liệu thô, nên dùng cho phân tích B4): `Sum HPG1.xlsm`, `Tendency ExDO.xlsx`, `Data 1 line ExDO giam weight.xlsx`, `11. Dub off, ex dub off.xlsx`, `ExDO.xlsx`, `Simulation test cond_.xlsx`, `Data Simulation Test.xlsx`, `15. SEM&EDX.xlsx`, `Data nhiệt độ.csv`, các file Minitab `.mpx` (không đọc được qua connector).

---

## 2. Định nghĩa tìm thấy (thay cho các placeholder trước đây)

### 2.1 FPSR = **FP Stock Removal** (µm) — [D], đã xác nhận ngữ nghĩa
- S1 trang 8: "Direction 1: ExDO Improvement at Slurry #1 (FP) & **Finding Optimal FPSR** … 3. Optimal FPSR Study: **Test stock removal range**".
- S2/S3 trang 5: "Finish Phase 1: Improve roll off by **optimize FPSR at slurry 1**" — "So, what amount of **stock removal at FP** is acceptable for quality?".
- S1 trang 16: bảng "**FPSR Range (µm)**" < 0.70 / 0.70–0.85 (Target 0.80) / > 0.85.
- ⇒ **FPSR không phải tỷ số tốc độ** (giả định "nếu FPSR là tỷ số tốc độ" trong B_FP_Program và 01 bị loại bỏ). Chỉ số κ (tỷ số vận tốc) vẫn giữ như **công cụ phân tích speed riêng**, không liên quan FPSR.
- **Còn thiếu:** cách tính SR chính xác (chênh lệch độ dày trước/sau FP? máy đo nào, bao nhiêu điểm, trung bình 1 disk hay batch, cả 2 mặt hay tổng) — S4 chỉ ghi "RS-F: Thickness stock removal — As QC flow".
- Target: **0.8 µm** (S1, S2). File điều kiện (thư mục 1) ghi SR 0.6–1.0 µm, LSL 0.3 µm → cần xác nhận spec nào đang hiệu lực cho HPG1.

### 2.2 ExDO = **Ex (Extra) OD Dub-off** (nm) — [D], định nghĩa hình học **chưa có**
- Data sheet: `FVI/FINAL-CL EX OD DUB OFF DATA SHEET`, đo bằng **MICROXAM #208/#209**, 2 cột `CSCL EX OD Dub-off side A` / `side B` (S4).
- Spec trong data sheet (S4): **UL = 40, ARUL = 38, ARLL = −10, LL = −15** (nm). Báo cáo dùng USL 40 / LSL −15.
- Quy ước dấu theo S2 trang 2: **ExDO cao (+) = roll-off** (nhiều ở đầu đời slurry); **ExDO thấp/âm = ski-jump** (nhiều ở cuối đời slurry).
- QC test (S4): RS-FC Dub off/Ex Dub off: slurry 1 của đời slurry đầu tiên 4 pcs (2 IN / 2 OUT), sau đó theo QC flow; PP: 2 pc/batch.
- **Còn thiếu:** vị trí bán kính các điểm tham chiếu và điểm đo, phương pháp fit (đường thẳng/cung tham chiếu), filter — cần lấy từ QA/recipe Microxam. Không suy diễn.

### 2.3 Dub off (DO) — [D], chỉ có xu hướng
- S2 trang 22: "OD edges – Dub off: Dub off of TEST is lower than REF" — không có bảng số và không có định nghĩa trong file đã đọc.

### 2.4 Các edge parameter khác
- **ROR** (S2): Ref ave 1888.73, Std 1.165, Cpk 1.07; Test 1888.84, Std 1.226, Cpk 1.04 — đơn vị không ghi → cần xác nhận.
- **XRC4** (S6, khách WD, HPG2-0.43t): USL 560 nm; liên quan profile OD (no ski-jump). Ngoài phạm vi HPG1 nhưng cùng cơ chế pad/edge.

---

## 3. Dữ liệu và kết quả chính (trích nguyên văn số liệu)

### 3.1 Baseline HPG1 (S1)
| HPG1 Ex Dub off | V1 | V2 |
|---|---|---|
| Ave | 21.58 | 14.71 |
| Std | 11.658 | 9.088 |
| N | 1006 | 1937 |
| NG > USL | 6.06% | 1.14% |
| NG < LSL | 0.70% | 0.10% |

- Sau FP: ExDO Std 15.55, **Cpk 0.54**, NG 8.37%; **target Cpk 1.33** (S1 trang 3). *Lưu ý không nhất quán:* bảng ghi ExDO 20.85 nm nhưng ghi chú ghi 14.85 nm.
- Trước/sau RS-F: **tất cả điểm ExDO tăng sau RS-F** ⇒ RS-F là công đoạn chi phối ExDO [D].
- HPG1 vs GD7S: Ave 20.28 vs 15.45; Std 12.70 vs 19.02; Cpk 0.557 vs 0.413; NG 8.18% vs 20.52%. HPG1: **SR +4.2%, ExDO +31.4%** so với GD7S (cùng target SR 0.8 µm).

### 3.2 Xu hướng theo slurry life / pad life (S1 trang 6, 17)
- ExDO **tăng theo pad life**, **giảm theo slurry life**; ảnh hưởng slurry life rõ hơn [D].
- Tăng tần suất kiểm tra: ExDO tương đối ổn định đến **slurry #20**, sau đó **giảm nhanh** (N = 496, Ave 21.44, Std 11.636, Cpk 0.53, NG USL 4.03%, NG LSL 1.21%).
- Stock removal cũng giảm theo slurry life ⇒ ExDO giảm theo [D].

### 3.3 Simulation test (đĩa đánh dấu, đo ExDO trước/sau, control 1:1) (S1 trang 7–8; S2 trang 4)
- Test 1 (thay slurry mới, không dressing) vs Test 2 (giữ slurry cũ, clean/dressing): **slurry là factor chính, pad là thứ yếu** (khi incoming được kiểm soát).
- Test 3: **gap stock removal thấp → gap ExDO thấp**; ExDO tăng khi SR tăng.

### 3.4 Các hướng đã test cho slurry #1 (HPG1, 1 pad life/hướng) (S1, S3, S5)
| Hướng | Điều kiện (Ref → Test) | Kết quả ExDO | Chất lượng khác | Kết luận báo cáo |
|---|---|---|---|---|
| 1 | Weight 650 → 600 kg (3MC, rồi 2MC, 10MC) | Thấp hơn Ref, variation tốt hơn | Comparable (10MC: Roughness Ra/Rq cao hơn Ref — xem 3.7) | **Chọn** |
| 2 | Time 4.5 → 3.5 min (2MC) | Tốt | **HMS Wq xấu hơn**, không loại hết defect | Loại |
| 3 | 600 kg + time 4.5 → 5.5 min (1MC; S5 ghi 5 min) | **Tương đương Ref** (SR giữ nguyên) | — | Không chọn |
| — | Speed | — | **OD Rough defect** (S1 trang 28) | Loại |
| — | Cooling 5 → 7.5 L/min (slurry 21–30) | **Không có tương quan** | — | — |

**Ý nghĩa kỹ thuật [D → H]:** hướng 1 và hướng 2 đều giảm ExDO khi giảm SR, còn hướng 3 (giảm pressure nhưng giữ SR) **không** thay đổi ExDO. Như vậy, trong khoảng 600–650 kg, ExDO được quyết định chủ yếu bởi **lượng removal (FPSR)**, không phải bởi pressure như một biến độc lập. Điều này đi ngược giả thuyết ban đầu trong B1 ("DO chi phối bởi pad sinking × pressure"). Bằng chứng còn yếu: hướng 3 chỉ có 1MC × 1 pad life, cần lặp lại (xem mục 5).

### 3.5 Cửa sổ FPSR (S1 trang 16; S3 trang 11)
| FPSR (µm) | ExDO | Surface quality | Đánh giá |
|---|---|---|---|
| < 0.70 | Quá thấp, rủi ro ski-jump (< −15 nm) | HMS, SectorMax, OD rough, defect xấu đi | NG |
| **0.70–0.85 (target 0.80)** | **15–25 nm, variation thấp** | OK | **Optimal** |
| > 0.85 | Tăng mạnh, rủi ro NG USL (> 40 nm) | OK | NG |

- SR ở slurry #1 với điều kiện hiện tại **cao hơn target 14.9%** ⇒ nằm ngoài cửa sổ trên (S1 trang 28; S2 trang 5).
- *Cần làm rõ:* cửa sổ được xác lập từ bao nhiêu batch, phân lớp SR như thế nào và có kiểm soát slurry/pad life không. Đây là cửa sổ thực nghiệm [D], chưa có khoảng tin cậy.

### 3.6 Giảm weight slurry #1 650 → 600 kg — kết quả 10MC (S2 trang 23–24)
| Ex Dub off | Ave | Max | Min | Std | N | Cpk | NG USL | NG LSL |
|---|---|---|---|---|---|---|---|---|
| Ref 650 kg | 24.08 | 70.22 | −22.45 | 10.108 | 1992 | 0.52 | 7.13% | 0.15% |
| Test 600 kg | 22.15 | 55.36 | −13.11 | 9.459 | 608 | 0.63 | 4.93% | 0.00% |

- SR −6.1% (small test, slurry 1), −6.6% (S2) / −7.6% (S1) ở test 10MC; PR −6.7% / −7.6%. *Hai báo cáo cho hai con số khác nhau → cần chốt.*
- Small test: ExDO thấp hơn Ref **2.4 nm**.
- ROR comparable; HMS Wq/SectorMax và NW/MW: variation tốt hơn; AOI, OSA, NRD comparable.
- Kế hoạch roll-out: 2MC (10%) → 5MC (20%) → 1 line (50%) → All (100%), W32–W40.
- **Nhận xét thống kê [K]:** Cpk 0.52 → 0.63 vẫn xa target 1.33. Ave giảm ~1.9 nm, Std giảm ~0.65 nm. Giảm weight **chỉ giải quyết một phần** (roll-off ở slurry đầu), chưa xử lý ski-jump cuối đời slurry (Phase 2).

### 3.7 Không nhất quán / điểm cần kiểm tra trong báo cáo
1. ExDO sau FP: 20.85 (bảng) vs 14.85 (ghi chú) — S1 trang 3.
2. SR giảm 6.6% (S2) vs 7.6% (S1) cho cùng test 10MC.
3. S1 trang 50: "Roughness Ra & Rq of TEST **higher** than REF", nhưng kết luận trang 51 ghi "All parameters are comparable" → cần đánh giá ý nghĩa thống kê và spec của Ra/Rq.
4. Hướng 3: S1/S3 ghi 5.5 min, S5 ghi 5 min.
5. Vị trí MC: so sánh Ref (N 1992) vs Test (N 608) theo các MC khác nhau → có **confounding theo machine** nếu không ghép cặp MC/thời gian.

### 3.8 Slurry refresh (S1 trang 19–26) — Direction 2
- Ref: 9 L cho 30 batch. Test: **4.5 L, refresh slurry mới sau batch #15** (1 MC).
- Kết quả: SR +3.9% / +5.5%, PR +4.1%, NW/MW thấp hơn 2.9%, HMS Wq comparable, **ExDO variation tốt hơn**; báo cáo ghi "Solved ExDO drop at end-of-life".
- Đang làm: phân tích particle size, pH, **tích lũy ion Ba/Ca/Mg** theo slurry life.

### 3.9 Cơ chế được báo cáo đề xuất (S1 trang 10, 18; S6)
- HPG1 (và HPG2) chứa Ba, Ca, Mg → **kết tủa (BaSO4) "stuck pore"** → pad clogging → polishing rate giảm theo slurry life → SR giảm → ExDO giảm (ski-jump cuối đời slurry).
- Phân loại: **[H]** (giả thuyết có cơ sở). Cơ sở: BaSO4 có độ tan rất thấp (Ksp ≈ 1×10⁻¹⁰ ở 25 °C) **[K]**, và slurry RS-F có sẵn nguồn sulfate (Na2SO4, chỉnh pH bằng H2SO4 — xem 01) **[D]**. Bằng chứng trực tiếp (SEM/EDX pad, ICP ion trong slurry theo life) có thể có trong `15. SEM&EDX.xlsx` → cần đọc/đo.
- Mâu thuẫn cần giải thích: trang 10 cho rằng HPG1 có **SR cao hơn** GD7S (+4.2%) do clogging làm tăng "thời gian tiếp xúc", trong khi trang 18 cho rằng clogging làm **giảm** PR. Hai lập luận này cần được tách rõ. Cách tách đề xuất: so sánh PR ở slurry #1 (chưa tích lũy ion) giữa HPG1 và GD7S, sau đó so sánh tốc độ suy giảm PR theo slurry life.

---

## 4. Tác động lên Topic B (cập nhật mô hình)

| Nội dung cũ | Cập nhật |
|---|---|
| FPSR chưa biết, giả định có thể là tỷ số tốc độ | **FPSR = FP stock removal (µm)**, target 0.8, cửa sổ thực nghiệm 0.70–0.85 [D] |
| H-B1: DO/ExDO chi phối bởi pad sinking × pressure | **ExDO chi phối bởi FPSR** (tổng removal); pressure tác động chủ yếu qua FPSR. Khi giữ nguyên SR, giảm 650→600 kg không đổi ExDO [D, n nhỏ] |
| Factor chính: pressure, time, speed, FPSR | Biến điều khiển = **FPSR theo slurry life**; công cụ để đạt FPSR = weight (ưu tiên), time (giới hạn bởi HMS Wq/defect), speed (giới hạn bởi OD rough) |
| Slurry life là covariate | **Slurry life là nguồn biến động chính** (ExDO giảm nhanh sau slurry #20); pad life thứ yếu (ExDO tăng theo pad life) |
| Cooling là covariate | Cooling flow 5→7.5 L/min: **không tương quan** [D] → hạ ưu tiên |

**Mô hình làm việc [H]:**
ExDO ≈ f(FPSR) + g(item: HPG1 vs GD7S) + h(pad life) + ε, trong đó FPSR = PR(slurry life, pad life, weight) × time.
⇒ Muốn ExDO ổn định theo slurry life thì cần **giữ FPSR trong 0.70–0.85 µm ở mọi slurry life**, ví dụ:
- (a) giảm weight ở slurry đầu (đã làm, Phase 1);
- (b) bù time hoặc weight ở slurry cuối. Lưu ý: bảng time theo slurry life ở thư mục 1 đã có bù time, nên cần kiểm tra xem bù hiện tại có đủ giữ FPSR hay không;
- (c) chặn nguyên nhân PR giảm (refresh slurry, loại ion/kết tủa).

Hướng (b) và (c) đều là **[E]**.

---

## 5. Đề xuất phân tích và test tiếp theo (dựa trên điều kiện đã chạy an toàn)

> Các mức đề xuất dưới đây chỉ dùng **những giá trị đã được chạy trong sản xuất/test** (600–650 kg, 3.5–5.5 min, refresh @#15). Không đưa ra mức mới khi chưa có safe limits.

1. **Phân tích dữ liệu sẵn có (P1, không tốn giờ máy):** ghép per-batch SR với ExDO (A/B), slurry life, pad life, MC, item, weight từ `Sum HPG1.xlsm`, `Tendency ExDO.xlsx` và `Data 1 line ExDO giam weight.xlsx`.
   - Fit mixed model `ExDO ~ SR + slurry_life + pad_life + weight + (1|MC)`.
   - Kiểm tra: (i) SR có giải thích phần lớn hiệu ứng slurry life không (mediation); (ii) sau khi điều chỉnh SR, weight còn hiệu ứng riêng không; (iii) điểm gãy ở slurry #20 (piecewise/segmented regression).
2. **Xác nhận "SR là driver, pressure không" (P1):** lặp hướng 3 (600 kg + time bù để SR = Ref) trên ≥ 3 MC × ≥ 1 pad life, ghép cặp MC/thời gian với Ref.
   - Đánh giá bằng **TOST/non-inferiority** cho ExDO.
   - Nếu tương đương: chiến lược tối ưu là **điều khiển FPSR**, không cần tìm pressure tối ưu.
3. **Phase 2 – ski-jump cuối đời slurry (P1):**
   - Mở rộng slurry refresh (đang 1 MC) lên ≥ 3 MC.
   - Đo đồng thời particle size, pH, conductivity, ICP Ba/Ca/Mg, SO4²⁻ theo slurry life.
   - SEM/EDX pad bị clogging.
4. **Chốt định nghĩa đo (P1):** recipe Microxam của ExDO/Dub off (bán kính tham chiếu, fit), phương pháp đo SR. Thực hiện **Gage R&R** cho ExDO, vì Std quá trình là 9–12 nm và cần biết bao nhiêu phần trong đó đến từ đo.
5. **Liên kết Topic A [H]:**
   - Nếu cơ chế BaSO4/ion được xác nhận, additive nên được đánh giá theo vai trò **ức chế kết tủa / sequestrant cho Ba²⁺/Ca²⁺/Mg²⁺** ở pH 2–4, không phải theo vai trò dispersant cho CeO2.
   - Ở pH 2–4, PAA phần lớn ở dạng proton hóa (pKa ≈ 4.5) **[K]**, nên khả năng tạo phức và ức chế sẽ giảm. Điều này cần thực nghiệm **[E]**.
   - Sàng lọc gồm: citric acid (đang được đánh giá — file "Đánh giá axit citric mới cho công đoạn RS-F"), SHMP, Actos, PC2506C. Cần TDS và lab test kết tủa BaSO4 (turbidity) trong dung dịch slurry nền.

---

## 6. Dữ liệu còn thiếu (cập nhật)

| Ưu tiên | Dữ liệu | Dùng cho |
|---|---|---|
| P1 | Recipe Microxam: định nghĩa hình học ExDO, Dub off, ROR (đơn vị) | B0, Gage R&R |
| P1 | Phương pháp đo stock removal (FPSR) | Mô hình ExDO–FPSR |
| P1 | Data per-batch: SR, ExDO A/B, slurry life, pad life, MC, weight, time | Phân tích 5.1 |
| P1 | Số liệu đứng sau cửa sổ 0.70–0.85 (n, phân lớp) | Xác nhận cửa sổ |
| P2 | Kết quả SEM/EDX, ICP ion theo slurry life | Cơ chế clogging |
| P2 | Kết quả đánh giá citric acid mới | Topic A |
| P2 | Spec Roughness Ra/Rq và ý nghĩa mức tăng ở test 600 kg | Rủi ro roll-out |
