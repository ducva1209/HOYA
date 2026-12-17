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

**Hệ quả của D1-a (estimand):**
- Nhánh B chạy code 50 của slurry #1–10 (4.5 → 6.5 min, ngắn hơn), còn nhánh A chạy code 50 của #21–30 (7.5 → 8.5 min).
- ⇒ Hiệu ứng ước lượng là **"thay slurry theo quy trình thường quy"** (slurry mới + bảng thời gian tương ứng), **không phải hiệu ứng thuần của slurry**.
- Bắt buộc ghi **FPSR** và **t code 50 thực** theo batch làm covariate.
- Diễn giải ExDO tách khỏi FPSR dựa trên kết quả Ref-only của S01: độ dốc ExDO theo slurry # không đổi khi đưa FPSR vào model, và ExDO không phụ thuộc FPSR ở mức disk (W50). Đây là [CF – W50] nhưng FPSR chỉ có độ phân giải 0.1 µm, nên độ dốc có thể bị kéo về 0.
- Nếu B > A mà FPSR(B) < FPSR(A), kết luận "slurry" càng mạnh. Nếu B > A chỉ ở các batch có FPSR khác biệt lớn, phải báo cáo thận trọng.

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

### 3.2 Độ biến động (σ) — từ S01 (W50 Ref-only) [CF – S01, qua Master]
- **Phạm vi:** W50 Ref, 01-Aug → 14-Sep-2026, 4 MC, pad < 50 h, ExDO = trung bình side A/B theo disk, slurry #20–30.
- **Thống kê:** n = 87 disk / 77 batch / 4 MC; mean 15.0 nm; **σ_MC = 0.76 nm**; **σ_resid = 9.48 nm**; **ICC_MC = 0.01**.
- **σ_batch chưa tách được** vì phần lớn batch chỉ đo 1 disk ⇒ R6 cần **≥ 2 disk/batch**.
- σ giữa 2 side ≈ 6.1 nm. Đây là lý do dùng trung bình 2 side làm đơn vị đo.
- (Trước khi có số của S01, bản trước dùng σ ≈ 10 nm từ Std toàn quá trình `02`. Số mới nhất quán với cận trên đó.)

### 3.3 Công thức và bảng n theo Δ
- Hai nhóm độc lập, α = 0.05 hai phía, power 80%:
  `n_disk/nhánh = 2 (z₀.₉₇₅ + z₀.₈)² σ² / Δ² = 15.7 σ² / Δ²`, với **σ = 9.48 nm**.

| Δ (nm) | n_disk/nhánh | Số cửa sổ/nhánh với 40 disk/cửa sổ (k = 4 × 10 batch) | Ghi chú |
|---|---|---|---|
| 3 | 157 | 4 | |
| 4.4 | 73 | 2 | Điểm ước lượng từ độ dốc W50 (§3.1) |
| 5 | 57 | 2 | |
| 8 | 22 | 1 | |
| ____ (= M1 do PE Manager chốt) | 15.7 × 9.48² / M1² | ⌈n / 40⌉ | **Δ để trống cho PE Manager** |

- **Hiệu chỉnh cụm:**
  - ICC_MC = 0.01 ⇒ hiệu ứng cụm theo MC không đáng kể. Thiết kế crossover cùng MC/pad loại thêm phần σ_MC.
  - **ICC theo batch chưa biết.** Design effect DE = 1 + (k − 1)·ICC_batch, với k = số disk/batch. Ví dụ k = 4: DE = 1.3 nếu ICC_batch = 0.1, và DE = 2.5 nếu ICC_batch = 0.5. Nhân số cửa sổ ở bảng trên với DE.
  - ICC_batch sẽ ước lượng được ngay từ các batch đầu của R6, vì có ≥ 2 disk/batch.

### 3.4 Đề xuất tối thiểu
- **4 MC** (2 sequence AB + 2 sequence BA) × **2 period** = **8 cửa sổ** (4 A + 4 B), 10 batch/cửa sổ, **k = 4 disk/batch** (2 IN / 2 OUT; tối thiểu 2).
  - Cho **160 disk/nhánh** ⇒ phát hiện được **Δ ≈ 3.0 nm** nếu ICC_batch ≈ 0, hoặc **≈ 4.2 nm** nếu DE = 2. Mức này bao được điểm ước lượng 4.4 nm.
- Nếu PE Manager chốt M1 nhỏ hơn mức phát hiện trên: tăng số MC (ưu tiên) trước khi tăng disk/batch.
- **k = 4 là [ASSUMPTION]** theo tần suất QC hiện có. QC cần xác nhận (§7).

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
- [ ] MC không thuộc lịch Phase 3 của S01 trong cùng thời gian. S01 không có lịch tương lai. Phase 3 **đã chạy** trên 2PL-246/254/255/256 (01-Oct → 19-Nov-2026: 600 kg −0.5 min @#1; +1.5 min code 50 @#20–30).
- [ ] **Xác nhận với người dùng: các MC 2PL-246/254/255/256 hiện chạy Ref hay P3.** Nếu dùng các MC này cho R6, phải đưa về Ref trước run và ghi ngày đổi.
- [ ] Pad hour đủ để 2 period kết thúc < 50 h. Ghi Pad_ID, dresser life, dressing gần nhất.
- [ ] **KHÓA program = Ref** suốt R6 (P1/P2 15/11, P3 15/8 theo tier; step 08 8/10; 650/170 kg; Revo/Rota 2/−3; code 50 theo bảng 3 tier, **không** +1.5 min @#20–30, **không** 600 kg −0.5 min @#1 của Phase 3). Program không được confound với swap.
- [ ] Bảng code 50 Ref 3 tier in sẵn tại máy. Nhánh B: đếm lại slurry #1 sau swap (D1-a).
- [ ] Thông báo QC tăng tần suất đo ExDO: **k disk/batch** (đề xuất 4: 2 IN / 2 OUT; **tối thiểu 2** để tách σ_batch) cho batch #21–30 (A) hoặc B1–B10 (B). Thêm #18–20 làm baseline trước swap.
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
- [ ] Ghi vào `R6_Swap` (một dòng = một disk; danh sách biến theo S01):
  - **Theo disk:** ExDO side A/B (trung bình tự tính), Dub off A/B, NG USL/LSL theo side (tự tính), FPSR (kèm độ phân giải), vị trí IN/OUT.
  - **Theo batch:** ngày/giờ, MC, slurry # (A: 21–30; B: 1–10), Window_batch 1–10, pad life (h liên tục), Pad_ID/lot, program ID, **t code 50 thực**, weight, speed, dressing gần nhất, nhiệt độ plate và slurry trước/sau, Microxam #, SR batch.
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
- **Mô hình chính** (kết hợp đề xuất S01 và S02; định trước):
  `ExDO_disk ~ Branch × Window_batch + pad_hour + Period + (1|MC) + (1|batch)`, chỉ dùng cửa sổ 10 batch (Window_batch = 1–10 sau điểm #20).
  - **Kiểm định chính (Y1):** hiệu ứng Branch trung bình trên cửa sổ (B − A), kèm **CI 95%**.
  - **Kiểm định đồng chính (S01):** tương tác **Branch × Window_batch**, tức độ dốc ExDO theo batch khác nhau giữa hai nhánh. Cho biết hồi phục là **bền** hay chỉ **tạm thời**.
- **Phân tích phụ:**
  - thêm FPSR và t code 50 thực làm covariate (bắt buộc do D1-a);
  - GLMM binomial cho NG LSL theo disk (cùng cấu trúc random);
  - phân tích theo side A/B riêng.
- Báo cáo mọi ước lượng kèm CI. Không chỉ báo p-value.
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
| 2 | ~~σ_MC, ICC~~ — **đã có** (σ_MC 0.76, σ_resid 9.48, ICC_MC 0.01). σ_batch: ước lượng từ R6 (≥ 2 disk/batch) | S01 |
| 3 | S01 không có lịch tương lai; **xác nhận 2PL-246/254/255/256 đang chạy Ref hay P3**; MC và ngày cho R6 | Người dùng |
| 4 | Margin M1, M2, mức dừng NG | PE Manager |
| 5 | Tần suất đo ExDO khả thi (k disk/batch) | QC |
| 6 | Quy trình thay slurry thường quy có bước rửa/dressing không | Production (WS GVW04-I008) |
| 7 | Lab nhận mẫu R1 (ICP, IC, DLS/LPC, SEM-EDX) | Lab |
