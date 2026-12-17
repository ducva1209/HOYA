# R6 Run Sheet — Slurry swap @#20 (HPG1, RS-F V1)

> Owner protocol: Session 02 (Additive). Người dùng duyệt lên lịch qua Master ngày 2026-12-17.
> Mục đích: kiểm chứng **SH-2**, tức ski-jump cuối slurry life có **đảo ngược được bằng slurry mới** hay không. Đây là gate để mở screening additive (Topic A) hay chuyển sang pad/program (Topic B).
> **Không có thông số mới.** Chỉ dùng thao tác đã chạy (thay slurry mới theo công thức Ref, như refresh @#15). Polishing program giữ ở Ref.
> Template ghi dữ liệu: `templates/S1_HPG1_Data_Templates.xlsx`, sheet `R6_Swap` (ExDO/SR/PR theo disk/batch), sheet `R1_Sampling` (mẫu slurry).
> Nhãn: **[CF]** dữ liệu HOYA · **[SH]** giả thuyết có cơ sở · **[EV]** cần thực nghiệm · **[ASSUMPTION]** giả định để tính cỡ mẫu.

---

## 1. Câu hỏi và cơ sở
- **Câu hỏi:** ở HPG1, pad < 50 h, nếu thay slurry mới tại slurry #20, ExDO của 10 batch tiếp theo có cao hơn (ít ski-jump hơn) so với tiếp tục slurry cũ đến #30, ở cùng MC và cùng pad không?
- **Cơ sở [CF]:**
  - Ref pad < 50 h: ExDO 23.35 → 14.18 nm từ slurry #1 → #20–30; độ dốc −0.22 nm/batch [−0.36; −0.08], không đổi khi đưa FPSR vào model. Pad ≥ 50 h: phẳng (+0.02 [−0.18; +0.22]) (W50 Ref-only, 4 MC, ~6 tuần).
  - Thêm 1.5 min code 50 ở #20–30 không chữa được (W50 Phase 3).
  - Refresh @#15 "solved ExDO drop" (W37, 1 MC); simulation W37: slurry là factor chính.
- **Diễn giải kết quả:**
  - B tốt hơn A rõ ràng → nguyên nhân nằm trong slurry và đảo ngược được (SH-2) → **mở gate screening additive** (Report §6, Phase C).
  - B ≈ A → nguyên nhân chủ yếu là trạng thái pad/program → **chuyển sang Topic B** (pad/dressing, B-DOE2).

## 2. Thiết kế
### 2.1 Hai nhánh
| Nhánh | Từ batch #21 đến hết cửa sổ 10 batch | Ghi chú |
|---|---|---|
| **A – Continue** | Tiếp tục slurry cũ đến #30 (vận hành Ref bình thường) | Đối chứng |
| **B – Swap** | Sau batch #20: xả slurry cũ, thay **slurry mới 9 L theo công thức Ref D20** (SIH-18PH 19%, citric 0.65% + Na3PO4 0.65%, Na2SO4 10% dùng 0.50%, **PC2508C-X3 15 mL/9 kg**, chỉnh pH 2 bằng H2SO4 5%), rồi chạy 10 batch | Cửa sổ so sánh = 10 batch ngay sau điểm #20, **cùng pad, cùng khoảng pad hour** với nhánh A |

### 2.2 Thời gian code 50 cho nhánh B — ✅ ĐÃ CHỐT D1-a (người dùng, 2026-12-17)
Bảng code 50 Ref phụ thuộc slurry life #. Sau khi swap, nhánh B có thể dùng một trong hai cách:

| Lựa chọn | Code 50 nhánh B | Ưu điểm | Nhược điểm |
|---|---|---|---|
| **D1-a (đề xuất)** | Đếm lại slurry life từ #1 (slurry mới) và dùng bảng Ref như một slurry mới bình thường (slurry 1 = 4.5 min, 2–6 = …, theo tier pad) | Đúng thao tác production "thay slurry"; FPSR nằm trong vùng đã quen; không tạo điều kiện mới | Nhánh B so với A khác cả slurry lẫn thời gian code 50 → phải so ExDO **cùng pad hour**, và dùng FPSR làm covariate |
| D1-b | Giữ thời gian code 50 của #21–30 (bảng Ref) dù slurry đã mới | Chỉ khác nhau ở slurry | Slurry mới có PR cao hơn ~30% (P.rate 1 MC) mà vẫn chạy thời gian cuối life → FPSR có thể vượt 0.85 µm. Đây là tổ hợp **chưa từng chạy** |

**Người dùng đã chốt D1-a**: nhánh B đếm lại slurry life từ #1 và dùng bảng code 50 Ref như một slurry mới bình thường. D1-b không dùng.

### 2.3 Crossover và đơn vị thí nghiệm
- **Đơn vị thí nghiệm** = một cửa sổ 10 batch sau #20 trên một slurry life (A hoặc B), trên một MC và một pad.
- **Crossover trong cùng pad:** mỗi MC chạy 2 period liên tiếp trên **cùng pad** (pad < 50 h trong cả hai period):
  - sequence **AB** (period 1 = A, period 2 = B);
  - sequence **BA** (period 1 = B, period 2 = A).
  - Số MC chia đều cho hai sequence. Cân bằng sequence giúp tách hiệu ứng nhánh khỏi pad hour tăng dần.
- **Điều kiện vào:** pad đủ trẻ để cả hai period (2 slurry life × 30 batch) kết thúc trước **50 h**. Nếu không đủ, chạy period 2 trên pad kế tiếp cùng MC và ghi Pad_ID (khi đó pad là random effect).
- **Tier pad life:** ghi tier (≤ 20 h / 20–40 h / 40–50 h) theo batch. Code 50 theo đúng tier của bảng Ref.

### 2.4 Lấy mẫu R1 trong cùng run
| Điểm | Nhánh A | Nhánh B |
|---|---|---|
| Trước swap | #20 (cuối batch 20) | #20 của slurry cũ, **trước khi xả** (chung với A nếu cùng period) |
| Giữa cửa sổ | #25 | Slurry mới batch thứ 5 |
| Cuối cửa sổ | #30 | Slurry mới batch thứ 10 |
| Blank | — | **C0**: slurry mới ngay sau khi pha (trước batch 1) |

Protocol aliquot (pH, conductivity, DLS + LPC, % solid, ICP, IC, silica hòa tan, cặn màng 0.1 µm, SEM/EDX): Report §6.1. Ghi vào `R1_Sampling` (Type = SAMPLE; C0 cho blank).

## 3. Cỡ mẫu tối thiểu — cách tính và giả định
### 3.1 Hiệu ứng cần phát hiện (Δ) [ASSUMPTION]
- Nếu SH-2 đúng hoàn toàn, nhánh B ở cửa sổ 10 batch sẽ có ExDO giống đầu life (slurry #1–10), còn nhánh A giống #21–30.
- Với độ dốc tuyến tính W50 −0.22 nm/batch [−0.36; −0.08], chênh lệch giữa tâm cửa sổ (#25.5 so với #5.5, tức 20 batch):
  - **Δ ≈ 0.22 × 20 ≈ 4.4 nm** (điểm ước lượng);
  - dải 1.6–7.2 nm theo CI của độ dốc.
- Theo D1-a, slurry mới có ExDO cao ở slurry #1 (23.35 nm, roll-off). Vì vậy Δ thực tế có thể lớn hơn ở batch đầu cửa sổ.
- **Margin có ý nghĩa thực tế** (M1) do PE Manager chốt (§6). Nếu M1 > Δ ước lượng thì R6 cần nhiều mẫu hơn.

### 3.2 Độ biến động (σ)
- **σ_disk** (ExDO, đơn vị = disk, trung bình 2 side): chưa có giá trị trong điều kiện cố định. Std toàn quá trình HPG1 là **9.5–11.7 nm** (`02` §3.1, §3.6; gồm mọi MC và slurry life) → dùng **σ ≈ 10 nm** làm cận trên **[ASSUMPTION]**.
- **σ_MC, σ_batch (ICC):** **chưa có — cần σ_batch/σ_MC từ S01** (mixed model trên W50 Ref-only).

### 3.3 Công thức
- Bỏ qua cụm (nếu ICC ≈ 0), số disk mỗi nhánh với α = 0.05 hai phía và power 80%:
  `n_disk/nhánh = 2 (z₀.₉₇₅ + z₀.₈)² σ² / Δ² = 15.7 σ² / Δ²`

| Δ (nm) | n_disk/nhánh (σ = 10 nm) | Với k = 4 disk/batch × 10 batch/cửa sổ = 40 disk/cửa sổ → số cửa sổ/nhánh |
|---|---|---|
| 7.2 (cận trên) | 31 | 1 |
| **4.4 (điểm)** | **81** | **3** (làm tròn lên) |
| 1.6 (cận dưới) | 613 | 16 |

- **Hiệu chỉnh cụm:** disk trong cùng batch, cùng MC không độc lập. Design effect DE = 1 + (m − 1)·ICC, với m = số disk/cửa sổ. Số cửa sổ thực tế = số trên × DE. **ICC cần từ S01.**
- Thiết kế crossover trong cùng MC/pad loại phần lớn σ_MC khỏi so sánh A–B. Vì vậy ICC liên quan chủ yếu là **giữa các batch trong cùng cửa sổ**.

### 3.4 Đề xuất tối thiểu (tạm, chờ σ từ S01)
- **4 MC** (2 sequence AB + 2 sequence BA) × **2 period** = **8 cửa sổ** (4 A + 4 B), mỗi cửa sổ 10 batch, k = 4 disk/batch (2 IN / 2 OUT theo QC flow `02` §3.3/S4).
  - Cho 160 disk/nhánh. Đủ phát hiện Δ ≈ 4.4 nm nếu DE ≤ ~2 (ICC giữa batch thấp).
- Nếu σ/ICC từ S01 lớn hơn: tăng số MC (ưu tiên) trước khi tăng disk/batch.
- **k = 4 disk/batch là [ASSUMPTION]** dựa trên tần suất QC hiện có (4 pcs). Nếu đo nhiều hơn được thì ghi đủ.

## 4. Khung lịch (người dùng/PE điền MC và ngày)
> Ràng buộc: **không chạy trên MC đang chạy Phase 3 của S01 trong cùng thời gian** (Master chuyển lịch Phase 3). Pad < 50 h trong cả 2 period. Không trùng MC đang chạy test khác (R1-only có thể chung).

| Run | MC | Pad_ID | Pad hour lúc bắt đầu | Sequence | Period | Nhánh | Slurry life (cửa sổ) | Tuần bắt đầu | Ngày swap (#20) | Lấy mẫu R1 | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R6-01 | | | | AB | 1 | A | #21–30 | | — | #20, #25, #30 | |
| R6-02 | (cùng MC) | (cùng pad) | | AB | 2 | B | B1–B10 | | | #20 (cũ), C0, B5, B10 | |
| R6-03 | | | | AB | 1 | A | #21–30 | | — | #20, #25, #30 | |
| R6-04 | (cùng MC) | (cùng pad) | | AB | 2 | B | B1–B10 | | | #20 (cũ), C0, B5, B10 | |
| R6-05 | | | | BA | 1 | B | B1–B10 | | | #20 (cũ), C0, B5, B10 | |
| R6-06 | (cùng MC) | (cùng pad) | | BA | 2 | A | #21–30 | | — | #20, #25, #30 | |
| R6-07 | | | | BA | 1 | B | B1–B10 | | | #20 (cũ), C0, B5, B10 | |
| R6-08 | (cùng MC) | (cùng pad) | | BA | 2 | A | #21–30 | | — | #20, #25, #30 | |

- **Thứ tự MC:** gán MC vào sequence AB/BA ngẫu nhiên (bốc thăm), ghi lại.
- **Song song:** chạy các MC **cùng kỳ** nếu có thể, để A và B chịu cùng điều kiện môi trường (nhiệt độ RO, lô slurry).
- **Lô vật tư:** ghi lot SIH-18PH, PC2508C-X3 cho mỗi lần pha. Ưu tiên cùng lot cho cả hai nhánh của một MC.

## 5. Checklist vận hành
### 5.1 Trước run
- [ ] MC không thuộc lịch Phase 3 của S01 trong cùng thời gian (Master xác nhận).
- [ ] Pad hour đủ để 2 period kết thúc < 50 h. Ghi Pad_ID, dresser life, dressing gần nhất.
- [ ] Program = Ref (P1/P2 15/11, P3 15/8 theo tier; step 08 8/10; 650/170 kg; Revo/Rota 2/−3). **Không đổi program trong run.**
- [ ] Bảng code 50 Ref 3 tier in sẵn tại máy. Nhánh B: đếm lại slurry #1 sau swap (D1-a).
- [ ] Thông báo QC tăng tần suất đo ExDO: **k disk/batch** (đề xuất 4: 2 IN / 2 OUT) cho batch #21–30 (A) hoặc B1–B10 (B). Thêm #18–20 làm baseline trước swap.
- [ ] Chuẩn bị dụng cụ lấy mẫu R1 (chai sạch, nhãn Sample_ID, màng 0.1 µm, sổ ghi thời gian).
- [ ] Template `R6_Swap` và `R1_Sampling` sẵn sàng (bản làm việc, không đưa raw lên repo public).

### 5.2 Tại điểm swap (chỉ nhánh B) — theo thao tác thay slurry thường quy (WS GVW04-I008)
- [ ] Kết thúc batch #20; **lấy mẫu R1 "#20 cũ"** trước khi xả.
- [ ] Xả slurry cũ theo quy trình thay slurry thường quy. Ghi thể tích xả nếu đo được.
- [ ] **Không** dressing hay clean pad thêm ngoài quy trình thay slurry thường quy. Nếu quy trình có bước rửa thì ghi rõ, và áp dụng y hệt cho lần thay slurry cuối life của nhánh A.
- [ ] Pha slurry mới 9 L đúng công thức Ref (D20), đúng thứ tự pha và lọc theo WS; ghi lot, pH sau chỉnh, nhiệt độ.
- [ ] **Lấy mẫu C0** (slurry mới trước batch 1).
- [ ] Chạy batch B1 với code 50 của slurry 1 theo tier pad (D1-a). Từ B1, refill H2SO4 5 mL/batch như Ref.

### 5.3 Trong cửa sổ 10 batch (cả hai nhánh)
- [ ] Ghi theo batch vào `R6_Swap`: MC, Pad_ID, pad hour, Branch, Period, slurry life # (A: 21–30; B: B1–B10), code 50, SR, ExDO từng disk (side A/B, IN/OUT), nhiệt độ slurry và plate.
- [ ] Lấy mẫu R1 tại #25 / B5 và #30 / B10.
- [ ] Ghi mọi bất thường (dừng máy, đổi pad, lỗi đo, refill khác thường). **Không loại dữ liệu khi chưa có quy tắc loại trừ đã định trước** (§5.5).

### 5.4 Sau cửa sổ
- [ ] Nhánh B: tiếp tục slurry mới như slurry life bình thường (đếm tiếp). Các batch sau B10 không thuộc cửa sổ, nhưng vẫn ghi ExDO nếu QC có.
- [ ] Nhánh A: thay slurry sau #30 như Ref.
- [ ] Bàn giao mẫu R1 cho lab trong khung thời gian của SOP (aliquot B tách rắn ngay).

### 5.5 Quy tắc loại trừ (định trước)
- Batch có dừng máy bất thường hoặc thay pad giữa chừng → loại, ghi lý do.
- Phép đo Microxam lỗi hoặc không có → để trống, không điền 0.
- Không loại outlier dựa trên giá trị ExDO.

### 5.6 Điều kiện dừng sớm (an toàn chất lượng)
- NG USL hoặc NG LSL trong cửa sổ vượt **mức dừng do PE Manager đặt** (để trống: ____ %).
- OSA, AOI, disk dính joban bất thường theo QC flow.
- Bất thường slurry: nghẹt filter, kết tủa nhìn thấy, pH ngoài spec.

## 6. Phân tích và Go/No-Go mở gate screening
### 6.1 Mô hình
- `ExDO_disk ~ Branch + Period + pad_hour + (1|MC) + (1|MC:Period:Batch)`, chỉ dùng cửa sổ 10 batch. Thêm FPSR làm covariate trong phân tích phụ (vì D1-a khác thời gian code 50).
- NG LSL: GLMM logistic cùng cấu trúc; hoặc so tỷ lệ theo cặp MC.
- PR theo batch: cùng mô hình, chỉ để mô tả (B được kỳ vọng cao hơn).
- R1: marker (LPC, Ba/S trong cặn, SI, silica hòa tan) theo nhánh và batch; kiểm tra marker có đổi cùng chiều với ExDO hay không.

### 6.2 Go/No-Go (margin do PE Manager chốt trước khi chạy)
| Kết luận | Điều kiện |
|---|---|
| **GO – SH-2 được ủng hộ → mở gate screening additive (Topic A)** | ΔExDO (B − A) > **M1 = ____ nm**, và CI 95% không chứa 0; NG LSL(B) ≤ NG LSL(A); NG USL(B) không tăng quá **M2 = ____ %**; Y3 (OSA/AOI) không xấu hơn |
| **NO-GO – SH-2 không được ủng hộ → ưu tiên Topic B (pad/dressing, B-DOE2)** | CI 95% của ΔExDO nằm hoàn toàn dưới M1 (tương đương thực tế) |
| **INCONCLUSIVE** | CI chứa cả 0 và M1 → thêm MC (theo §3) hoặc kết hợp R1 để quyết định |
| **Ghi chú** | Nếu GO nhưng ΔExDO chỉ có ở 1–3 batch đầu sau swap (hiệu ứng slurry #1 roll-off theo D1-a), báo cáo tách riêng: "hồi phục tạm thời" khác với "hồi phục bền" |

## 7. Dữ liệu cần trước khi chạy
| # | Dữ liệu | Từ ai |
|---|---|---|
| 1 | ~~Chốt D1~~ — **đã chốt D1-a** (2026-12-17) | Người dùng |
| 2 | σ_batch, σ_MC, ICC của ExDO (W50 Ref-only) | S01 (qua Master) |
| 3 | Lịch Phase 3 của S01 (MC × tuần) | Master |
| 4 | Margin M1, M2, mức dừng NG | PE Manager |
| 5 | Tần suất đo ExDO khả thi (k disk/batch) | QC |
| 6 | Quy trình thay slurry thường quy có bước rửa/dressing không | Production (WS GVW04-I008) |
| 7 | Lab nhận mẫu R1 (ICP, IC, DLS/LPC, SEM-EDX) | Lab |
